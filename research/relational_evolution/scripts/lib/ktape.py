"""k-tape extension of the constructor grammar (needs constructor.py).

    K(seed, k) = Compose(t_0, ..., t_{k-1}),  each t_i in Fragments(seed, i)

A fragment is (label, Stay | Step(o) | Extend(o)); Retarget and Splice are the
same as for one tape, only variables and relation kinds carry the tape index.
|K(seed, k)| = |Fragments(seed)|**k  (5**k for the canonical seed).

Run from the repository root:
    python -m research.relational_evolution.lib.ktape
"""
import inspect
import lzma
import random
import zlib
from itertools import product

from .constructor import CANONICAL, LABELS, adj, description, retarget
from .model import (CreateNodeEffect, Environment, Node, NodePattern, Relation,
                    RelationEffect, RelationPattern, RewriteRule, SystemState, successors)
from .turing import LEFT_END, NEXT, RIGHT_END
from .universal_interpreter import (CONTROLLER, TAPE_CELL, TM_ROW, TM_STATE, TM_SYMBOL,
                                    interpreter_rules)


def fragments(seed):
    out = []
    for label, offset in zip(LABELS, seed):
        out.append((label, offset, False))
        if offset != ".":
            out.append((label, offset, True))
    return out


def compose(parts):
    """Build one atomic rule from one fragment per tape."""
    k = len(parts)
    tag = (lambda i: "") if k == 1 else str
    v = lambda name, i: name + (f"_{i}" if k > 1 else "")

    nodes = [NodePattern("q", TM_STATE)]
    relations = [RelationPattern("$self", "pc", "q")]
    nodes_row = [NodePattern("row", TM_ROW), NodePattern("q_next", TM_STATE)]
    heads, rows = [], [RelationPattern("row", "from", "q")]
    for i, (label, _, _) in enumerate(parts):
        nodes.append(NodePattern(v("a", i), TM_SYMBOL))
        heads.append(RelationPattern("$self", "head" + tag(i), v("cell", i)))
    nodes += nodes_row
    nodes += [NodePattern(v("b", i), TM_SYMBOL) for i in range(k)]
    nodes.append(NodePattern("blank_symbol", TM_SYMBOL))
    for i, (label, _, _) in enumerate(parts):
        nodes += [NodePattern(v("direction", i), f"move:{label}"),
                  NodePattern(v("cell", i), TAPE_CELL)]

    relations += heads + [RelationPattern("$self", "blank", "blank_symbol")]
    relations += [RelationPattern(v("cell", i), "symbol", v("a", i)) for i in range(k)]
    relations += rows
    relations += [RelationPattern("row", "reads" + tag(i), v("a", i)) for i in range(k)]
    relations.append(RelationPattern("row", "to", "q_next"))
    relations += [RelationPattern("row", "writes" + tag(i), v("b", i)) for i in range(k)]
    relations += [RelationPattern("row", "moves" + tag(i), v("direction", i)) for i in range(k)]

    effects = list(retarget("$self", "pc", "q", "q_next"))
    for i, (_, offset, extend) in enumerate(parts):
        cell, head = v("cell", i), "head" + tag(i)
        effects += retarget(cell, "symbol", v("a", i), v("b", i))
        if offset == ".":
            continue
        if not extend:
            target = v("neighbor", i)
            nodes.append(NodePattern(target, TAPE_CELL))
            relations.append(RelationPattern(*adj(offset, cell, target)))
            effects += retarget("$self", head, cell, target)
        else:
            side = "right" if offset == ">" else "left"
            end, fresh = v(f"{side}_boundary", i), v("fresh_cell", i)
            nodes.append(NodePattern(end, f"boundary:{side}"))
            relations.append(RelationPattern(*adj(offset, cell, end)))
            adds = [adj(offset, cell, fresh), adj(offset, fresh, end)]
            if offset == "<":
                adds.reverse()
            effects += [*retarget("$self", head, cell, fresh),
                        CreateNodeEffect(fresh, TAPE_CELL),
                        RelationEffect("add", fresh, "symbol", "blank_symbol"),
                        RelationEffect("remove", *adj(offset, cell, end)),
                        *(RelationEffect("add", *edge) for edge in adds)]

    name = "interpret-" + ".".join(label for label, _, _ in parts)
    extended = [i for i, p in enumerate(parts) if p[2]]
    if extended:
        name += "-extend" + "".join(tag(i) for i in extended)
    return RewriteRule(name=name, source_state=CONTROLLER, action="apply_effects",
                       context_nodes=tuple(nodes), context_relations=tuple(relations),
                       effects=tuple(effects))


def construct_k(seed, k):
    return tuple(compose(parts) for parts in product(fragments(seed), repeat=k))


# ---- encoding, independent reference, checks -------------------------------

STATES, SYMBOLS, MOVES = ("s", "t", "u", "halt"), ("0", "1", "_"), ("R", "L", "S")
MOVE_LABEL = dict(zip(MOVES, LABELS))


def random_run(rng, seed, k, steps):
    """Run the reference semantics, inventing table rows only when needed."""
    table, state = {}, "s"
    tapes, heads = [{0: "_"} for _ in range(k)], [0] * k
    lo, hi, done = [0] * k, [0] * k, 0
    for _ in range(steps):
        if state == "halt":
            break
        read = tuple(tapes[i].get(heads[i], "_") for i in range(k))
        if (state, read) not in table:
            table[state, read] = (
                rng.choice(STATES[:-1] * 3 + STATES[-1:]),
                tuple(rng.choice(SYMBOLS) for _ in range(k)),
                tuple(rng.choice(MOVES) for _ in range(k)))
        state, write, move = table[state, read]
        for i in range(k):
            tapes[i][heads[i]] = write[i]
            heads[i] += {">": 1, "<": -1, ".": 0}[seed[MOVES.index(move[i])]]
            lo[i], hi[i] = min(lo[i], heads[i]), max(hi[i], heads[i])
        done += 1
    result = (state, [(tuple(tapes[i].get(p, "_") for p in range(lo[i], hi[i] + 1)),
                       heads[i] - lo[i]) for i in range(k)])
    return table, result, done


def encode(table, k):
    tag = (lambda i: "") if k == 1 else str
    nodes = [Node("controller", CONTROLLER)]
    nodes += [Node(f"q:{q}", TM_STATE) for q in STATES]
    nodes += [Node(f"s:{a}", TM_SYMBOL) for a in SYMBOLS]
    nodes += [Node(f"d:{m}", f"move:{m}") for m in LABELS]
    edges = [Relation("controller", "pc", "q:s"), Relation("controller", "blank", "s:_")]
    for n, ((q, read), (q2, write, move)) in enumerate(table.items()):
        row = f"row:{n}"
        nodes.append(Node(row, TM_ROW))
        edges += [Relation(row, "from", f"q:{q}"), Relation(row, "to", f"q:{q2}")]
        for i in range(k):
            edges += [Relation(row, "reads" + tag(i), f"s:{read[i]}"),
                      Relation(row, "writes" + tag(i), f"s:{write[i]}"),
                      Relation(row, "moves" + tag(i), f"d:{MOVE_LABEL[move[i]]}")]
    for i in range(k):
        left, cell, right = f"left{i}", f"c{i}", f"right{i}"
        nodes += [Node(left, LEFT_END), Node(cell, TAPE_CELL), Node(right, RIGHT_END)]
        edges += [Relation("controller", "head" + tag(i), cell),
                  Relation(cell, "symbol", "s:_"),
                  Relation(left, NEXT, cell), Relation(cell, NEXT, right)]
    kinds = {e.kind for e in edges} | {NEXT}
    kinds |= {name + tag(i) for name in ("reads", "writes", "moves") for i in range(k)}
    env = Environment(
        allowed_states=frozenset({n.state for n in nodes} | {TM_ROW, TAPE_CELL}),
        allowed_relation_kinds=frozenset(kinds), max_nodes=512, max_relations=2048,
        max_depth=1, max_expansions=100, max_rnf_nodes=8)
    return nodes, edges, env


def decode(current, k):
    tag = (lambda i: "") if k == 1 else str
    edge = {(e.source, e.kind): e.target for e in current.relations}
    tapes = []
    for i in range(k):
        cursor, symbols, head = edge[f"left{i}", NEXT], [], None
        while cursor != f"right{i}":
            if edge["controller", "head" + tag(i)] == cursor:
                head = len(symbols)
            symbols.append(edge[cursor, "symbol"].removeprefix("s:"))
            cursor = edge[cursor, NEXT]
        tapes.append((tuple(symbols), head))
    return edge["controller", "pc"].removeprefix("q:"), tapes


def check(rng, rules, seed, k, fired, steps=6):
    table, expected, count = random_run(rng, seed, k, steps)
    nodes, edges, env = encode(table, k)
    current = SystemState.create(nodes, edges, rules)
    for _ in range(count):
        options = [(c, n) for c, n, meta, _, _ in successors(current, env) if not meta]
        assert len(options) == 1, f"expected one successor, got {len(options)}"
        current, name = options[0]
        fired.add(name)
    if expected[0] == "halt":
        assert not [1 for x in successors(current, env) if not x[2]]
    assert decode(current, k) == expected, (seed, k, table)


def main():
    assert set(construct_k(CANONICAL, 1)) == set(interpreter_rules())
    print("k=1 equals interpreter_rules(): True")
    rng = random.Random(1)
    for k, runs in ((1, 100), (2, 100), (3, 300)):
        rules, fired = construct_k(CANONICAL, k), set()
        for _ in range(runs):
            check(rng, rules, CANONICAL, k, fired)
        print(f"k={k}: {len(rules)} rules; {runs} random runs passed; "
              f"rules exercised {len(fired)}/{len(rules)}")

    source = "".join(inspect.getsource(f) for f in
                     (retarget, adj, fragments, compose, construct_k)).encode()
    packers = {"lzma": lambda b: len(lzma.compress(b, preset=9 | lzma.PRESET_EXTREME)),
               "zlib": lambda b: len(zlib.compress(b, 9))}
    print(f"Constructor source: {len(source)} raw, "
          + ", ".join(f"{n} {f(source)}" for n, f in packers.items()))
    for k in range(1, 5):
        target = description(construct_k(CANONICAL, k))
        print(f"k={k}: target raw {len(target):8d}, "
              + ", ".join(f"{n} {f(target)}" for n, f in packers.items()))


if __name__ == "__main__":
    main()
