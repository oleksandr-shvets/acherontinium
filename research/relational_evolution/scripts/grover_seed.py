"""Grover search for a 6-bit interpreter seed (toy experiment).

Run from the repository root (needs qiskit and qiskit-aer):
    python -m research.relational_evolution.scripts.grover_seed

Seed: for each table direction R, L, S, two bits (shift right, shift left).
The oracle runs a reversible interpreter under the seed, marks the reference
final configuration, then uncomputes. The reference comes from the repo's own
fixed relational interpreter.
"""
from math import asin, floor, pi, sqrt

from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister, transpile
from qiskit.circuit.library import RC3XGate, ZGate
from qiskit_aer import AerSimulator

from research.relational_evolution.scripts.lib.turing import TMTransition, TuringMachine
from research.relational_evolution.scripts.lib.universal_interpreter import decode_tape, run_program

STATES = ["start", "a", "b", "halt"]
SYMBOLS = ["blank", "0", "1"]
MOVES = ["R", "L", "S"]
CELLS = 3
ROWS = (TMTransition("start", "blank", "a", "1", "R"),
        TMTransition("a", "blank", "b", "0", "S"),
        TMTransition("b", "0", "halt", "1", "L"))
STEPS = len(ROWS)
MACHINE = TuringMachine(frozenset(STATES), frozenset(SYMBOLS), "blank", "start",
                        frozenset({"halt"}), ROWS)


def reference():
    final, _, halted = run_program(MACHINE, "")
    assert halted
    state, tape, head = decode_tape(final)
    return state, head, list(tape) + ["blank"] * (CELLS - len(tape))


seed = QuantumRegister(2 * len(MOVES), "seed")
s = QuantumRegister(len(STATES), "s")
h = QuantumRegister(CELLS, "h")
t = QuantumRegister(CELLS * len(SYMBOLS), "t")
f = QuantumRegister(STEPS * len(ROWS), "f")
g = QuantumRegister(1, "g")
REGS = (seed, s, h, t, f, g)


def cell(i, symbol):
    return t[i * len(SYMBOLS) + SYMBOLS.index(symbol)]


def interpreter():
    qc = QuantumCircuit(*REGS)
    qc.x(s[STATES.index("start")])
    qc.x(h[0])
    for i in range(CELLS):
        qc.x(cell(i, "blank"))
    for step in range(STEPS):
        flags = f[step * len(ROWS):(step + 1) * len(ROWS)]
        for flag, row in zip(flags, ROWS):           # match all rows first
            for i in range(CELLS):
                qc.append(RC3XGate(), [s[STATES.index(row.state)], h[i],
                                       cell(i, row.read), flag])
        for flag, row in zip(flags, ROWS):
            for i in range(CELLS):                   # write
                if row.read != row.write:
                    qc.ccx(flag, h[i], cell(i, row.read))
                    qc.ccx(flag, h[i], cell(i, row.write))
            qc.cx(flag, s[STATES.index(row.state)])  # control state
            qc.cx(flag, s[STATES.index(row.next_state)])
        for flag, row in zip(flags, ROWS):           # seed decides head motion
            m = MOVES.index(row.move)
            for bit, pairs in ((2 * m, [(1, 2), (0, 1)]),       # right
                               (2 * m + 1, [(0, 1), (1, 2)])):  # left
                qc.ccx(flag, seed[bit], g[0])
                for x, y in pairs:
                    qc.cswap(g[0], h[x], h[y])
                qc.ccx(flag, seed[bit], g[0])
    return qc


def mark(qc, expected):
    state, head, tape = expected
    qubits = [s[STATES.index(state)], h[head]] + [cell(i, x) for i, x in enumerate(tape)]
    qc.append(ZGate().control(len(qubits) - 1), qubits)


def oracle(expected):
    u = interpreter()
    qc = QuantumCircuit(*REGS)
    qc.compose(u, inplace=True)
    mark(qc, expected)
    qc.compose(u.inverse(), inplace=True)
    return qc


def diffuser():
    qc = QuantumCircuit(*REGS)
    qc.h(seed)
    qc.x(seed)
    qc.append(ZGate().control(len(seed) - 1), list(seed))
    qc.x(seed)
    qc.h(seed)
    return qc


def classical_passes(bits, expected):
    """Classical brute force over one seed, used only to check the circuit."""
    state, head, tape = "start", 0, ["blank"] * CELLS
    for _ in range(STEPS):
        for row in ROWS:
            if (row.state, row.read) == (state, tape[head]):
                m = MOVES.index(row.move)
                tape[head], state = row.write, row.next_state
                head = (head + bits[2 * m] - bits[2 * m + 1]) % CELLS
                break
    return (state, head, tape) == expected


def main(shots=2048):
    expected = reference()
    total = 2 ** len(seed)
    solutions = [n for n in range(total)
                 if classical_passes([(n >> i) & 1 for i in range(len(seed))], expected)]
    print("Reference from repo:", expected)
    print(f"Classical brute force: {len(solutions)} of {total} seeds pass: "
          f"{[format(n, '06b') for n in solutions]}")

    iterations = floor(pi / (4 * asin(sqrt(len(solutions) / total))))
    qc = QuantumCircuit(*REGS)
    qc.h(seed)
    for _ in range(iterations):
        qc.compose(oracle(expected), inplace=True)
        qc.compose(diffuser(), inplace=True)
    out = ClassicalRegister(len(seed), "c")
    qc.add_register(out)
    qc.measure(seed, out)

    sim = AerSimulator(method="matrix_product_state", seed_simulator=1)
    isa = transpile(qc, basis_gates=["cx", "rz", "sx", "x"], optimization_level=1)
    counts = sim.run(isa, shots=shots).result().get_counts()
    hit = sum(v for k, v in counts.items() if int(k, 2) in solutions)
    print(f"Qubits: {qc.num_qubits}; Grover iterations: {iterations}; "
          f"CX gates (no routing): {isa.count_ops()['cx']}")
    print(f"P(measured seed passes) = {hit / shots:.3f} "
          f"(random guess {len(solutions) / total:.3f})")
    print("Top seeds:", sorted(counts.items(), key=lambda x: -x[1])[:4])


if __name__ == "__main__":
    main()
