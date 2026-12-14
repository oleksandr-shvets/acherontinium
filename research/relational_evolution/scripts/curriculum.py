"""Can selection on whole-machine tests find the five interpreter rules?

The search knows no roles and tests no rule on its own. It holds a set of at
most 8 rules 153 valid rules built with the splice primitive, mutates
one rule at a time and keeps the change if the fitness does not drop. Fitness
is computed on whole runs. Suites differ in m, the number of distinct correct
rules that each test needs.

A fast tape-level model of the rules is used; `validate_model` compares it
with the repository's `successors`.

Run from the repository root:
    python -m research.relational_evolution.scripts.curriculum [random m1 m2 m3 m4 m5 mixed credit]
"""
import random
import sys
from dataclasses import replace
from itertools import combinations, product
from multiprocessing import Pool

from .lib.ktape import MOVE_LABEL, encode
from .meta_search import make_rule, read_back
from .lib.model import SystemState, successors
from .lib.turing import NEXT
from .lib.universal_interpreter import TAPE_CELL

LABEL_MOVE = {"right": "R", "left": "L", "stay": "S"}
STEP = {">": 1, "<": -1}
# Retargeting to the same variable (pc="q", sym="a") is rejected by the engine's
# validator, and a rule without effects is never valid, so both are left out.
GENOTYPES = tuple(
    g for g in
    [(label, kind, pc, sym, off, head)
     for label, kind, pc, sym, off, head in product(
         LABEL_MOVE, ("int", "bnd"), ("keep", "q_next"), ("keep", "b", "blank_symbol"),
         "><", (False, True))]
    + [(label, "stay", pc, sym, None, False)
       for label, pc, sym in product(LABEL_MOVE, ("keep", "q_next"),
                                     ("keep", "b", "blank_symbol"))]
    if g[1] == "bnd" or g[2] != "keep" or g[3] != "keep" or g[5])
CORRECT = (("right", "int", "q_next", "b", ">", True),
           ("right", "bnd", "q_next", "b", ">", True),
           ("left", "int", "q_next", "b", "<", True),
           ("left", "bnd", "q_next", "b", "<", True),
           ("stay", "stay", "q_next", "b", None, False))
MAX_RULES = 8


# ---- tape-level model -----------------------------------------------------------

def applies(rule, move, tape, head):
    label, kind, _, _, off, _ = rule
    if LABEL_MOVE[label] != move:
        return False
    if kind == "stay":
        return True
    inside = 0 <= head + STEP[off] < len(tape)
    return inside if kind == "int" else not inside


def fire(rule, row, config):
    state, tape, head = config
    _, kind, pc, sym, off, moves = rule
    q_next, write, _ = row
    read = tape[head]
    tape = list(tape)
    tape[head] = {"keep": read, "a": read, "b": write, "blank_symbol": "_"}[sym]
    if kind == "int" and moves:
        head += STEP[off]
    elif kind == "bnd":
        if off == ">":
            tape.insert(head + 1, "_")
            head += 1 if moves else 0
        else:
            tape.insert(head, "_")
            head += 0 if moves else 1
    return (q_next if pc == "q_next" else state), tuple(tape), head


def step(rules, table, config):
    """Return the unique successor, or None if zero or several rules apply."""
    row = table.get((config[0], config[1][config[2]]))
    if row is None:
        return None
    found = [r for r in rules if applies(r, row[2], config[1], config[2])]
    return fire(found[0], row, config) if len(found) == 1 else None


# ---- tests ------------------------------------------------------------------------

def reference_run(rng, steps):
    tape = tuple(rng.choice("01_") for _ in range(rng.randint(1, 3)))
    config = ("s", tape, rng.randrange(len(tape)))
    table, trace, used = {}, [config], set()
    for _ in range(steps):
        state, tape, head = config
        if state == "halt":
            break
        key = (state, tape[head])
        if key not in table:
            table[key] = (rng.choice(("s", "t", "u") * 3 + ("halt",)),
                          rng.choice("01_"), rng.choice("RLS"))
        row = table[key]
        rule, = [r for r in CORRECT if applies(r, row[2], tape, head)]
        used.add(CORRECT.index(rule))
        config = fire(rule, row, config)
        trace.append(config)
    return table, trace, frozenset(used)


def suite(rng, sizes, count=100):
    """Tests split evenly over every subset of roles with the given sizes.

    With sizes=None the tests are plain random runs of 1 to 7 steps, so the
    suite is built without knowing which rules are used.
    """
    if sizes is None:
        return [reference_run(rng, rng.randint(1, 7))[:2] for _ in range(count)]
    # A run cannot hit both boundary roles (1, 3) without an interior step
    # (0, 2) to cross the tape, so those role sets are impossible.
    subsets = [frozenset(c) for m in sizes for c in combinations(range(5), m)
               if not ({1, 3} <= set(c) and not {0, 2} & set(c))]
    wanted = {s: max(1, count // len(subsets)) for s in subsets}
    tests = []
    while any(wanted.values()):
        m = rng.choice([len(s) for s, n in wanted.items() if n])
        table, trace, used = reference_run(rng, rng.randint(m, m + 2))
        if wanted.get(used):
            wanted[used] -= 1
            tests.append((table, trace))
    return tests


def fitness(rules, tests, per_step):
    total = 0.0
    for table, trace in tests:
        config, good = trace[0], 0
        for expected in trace[1:]:
            config = step(rules, table, config)
            if config != expected:
                break
            good += 1
        if per_step:
            total += good / (len(trace) - 1)
        else:
            total += good == len(trace) - 1
    return total


# ---- search ------------------------------------------------------------------------

def search(job):
    sizes, per_step, seed, budget = job
    rng = random.Random(seed)
    tests = suite(rng, sizes)
    held_out = suite(random.Random(10_000 + seed), (1, 2, 3, 4, 5), 310)
    rules, best = [], fitness([], tests, per_step)
    for evaluation in range(1, budget + 1):
        child = list(rules)
        op = rng.random()
        if child and op < 0.2:
            child.pop(rng.randrange(len(child)))
        else:
            new = rng.choice(GENOTYPES)
            if new in child:
                continue
            if len(child) < MAX_RULES and (op < 0.6 or not child):
                child.append(new)
            else:
                child[rng.randrange(len(child))] = new
        score = fitness(child, tests, per_step)
        if score >= best:
            rules, best = child, score
            if best == len(tests) and fitness(rules, held_out, False) == len(held_out):
                return True, evaluation, 5
    return False, budget, sum(r in rules for r in CORRECT)


# ---- model check against the relational engine ----------------------------------

def to_relational(rule):
    label, kind, pc, sym, off, moves = rule
    extra = {} if kind == "stay" else {"offset": off, "moves_head": moves}
    built = make_rule((label, kind), pc, sym, **extra)
    return replace(built, name="-".join(map(str, rule)))     # names must be unique


def validate_model(trials=1500):
    """Compare `step` with `successors` for every genotype and random rule sets."""
    rng = random.Random(0)
    template_cell = next(n for n in encode({}, 1)[0] if n.id == "c0")
    singles = [[g] for g in GENOTYPES for _ in range(8)]
    pairs = [rng.sample(GENOTYPES, 3) for _ in range(trials)]
    applied = 0
    for rules in singles + pairs:
        label = rng.choice(rules)[0]
        move = LABEL_MOVE[label]
        tape = [rng.choice("01_") for _ in range(rng.randint(1, 3))]
        head = rng.randrange(len(tape))
        row = (rng.choice("stu"), rng.choice("01_"), move)
        table = {("s", tape[head]): row}
        nodes, edges, env = encode(
            {("s", (tape[head],)): (row[0], (row[1],), (move,))}, 1)
        edge = type(edges[0])
        edges = [e for e in edges
                 if e.kind not in (NEXT, "head") and e.source != "c0"]
        names = [f"c{i}" for i in range(len(tape))]
        nodes = [n for n in nodes if n.id != "c0"]
        nodes += [type(template_cell)(n, TAPE_CELL) for n in names]
        edges += [edge(n, "symbol", f"s:{x}") for n, x in zip(names, tape)]
        chain = ["left0", *names, "right0"]
        edges += [edge(x, NEXT, y) for x, y in zip(chain, chain[1:])]
        edges.append(edge("controller", "head", names[head]))
        state = SystemState.create(nodes, edges, tuple(map(to_relational, rules)))
        real = [read_back(c) for c, _, meta, _, _ in successors(state, env) if not meta]
        config = ("s", tuple(tape), head)
        matching = [r for r in rules if applies(r, move, config[1], head)]
        model = [fire(r, row, config) for r in matching]
        real = sorted((q, tuple(t), h) for q, t, h in real)
        # the engine may merge identical successors
        assert set(real) == set(model), f"model mismatch: {rules} {config} {row}"
        applied += bool(model)
    return len(singles) + len(pairs), applied


CONDITIONS = {"random": ("plain random runs", None, False),
              "m1": ("m=1", (1,), False), "m2": ("m=2", (2,), False),
              "m3": ("m=3", (3,), False), "m4": ("m=4", (4,), False), "m5": ("m=5", (5,), False),
              "mixed": ("mixed m=1..5", (1, 2, 3, 4, 5), False),
              "credit": ("m=3, per-step credit", (3,), True)}


def main(names=tuple(CONDITIONS), runs=20, budget=40_000):
    assert len(GENOTYPES) == 153 and all(r in GENOTYPES for r in CORRECT)
    total, applied = validate_model()
    print(f"Tape model matches successors on {total} cases ({applied} with a match)")
    with Pool() as pool:
        for key in names:
            name, sizes, per_step = CONDITIONS[key]
            out = pool.map(search, [(sizes, per_step, s, budget) for s in range(runs)])
            solved = sorted(e for ok, e, _ in out if ok)
            median = solved[len(solved) // 2] if solved else "-"
            print(f"{name:22s} solved {len(solved):2d}/{runs}; median evaluations "
                  f"of the solved runs {median}; correct rules at end "
                  f"{sum(c for _, _, c in out) / runs:.1f}/5", flush=True)


if __name__ == "__main__":
    main(tuple(sys.argv[1:]) or tuple(CONDITIONS))
