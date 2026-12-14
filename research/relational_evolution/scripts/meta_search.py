"""How often does a random seed decode to a working interpreter?

Every level fixes the same skeleton: the table-lookup match pattern and five
rule roles (right and left, interior and boundary; stay). Levels differ in what
the decoder (the meta-rules) fixes and what the random seed still has to choose.
Probabilities are exact: each role's genotypes are enumerated and judged by
behaviour with the repository's `successors`.

Run from the repository root (takes a few minutes):
    python -m research.relational_evolution.scripts.meta_search
"""
import random
from itertools import combinations, product
from math import log2

from .lib.constructor import adj, construct, match, retarget
from .lib.ktape import check, encode
from .lib.model import (CreateNodeEffect, NodePattern, RelationEffect, RelationPattern,
                    RewriteRule, SystemState, successors)
from .lib.turing import NEXT
from .lib.universal_interpreter import CONTROLLER, TAPE_CELL

ROLES = (("right", "int"), ("right", "bnd"), ("left", "int"), ("left", "bnd"),
         ("stay", "stay"))
PC = ("keep", "q", "q_next")
SYM = ("keep", "a", "b", "blank_symbol")
KERNEL = tuple(product(PC, SYM))
MOVE = {"right": ("R", 1), "left": ("L", -1), "stay": ("S", 0)}
PAIRS = tuple((x, y) for x in ("cell", "fresh", "end") for y in ("cell", "fresh", "end")
              if x != y)
EDGE_SETS = tuple(s for n in range(len(PAIRS) + 1) for s in combinations(PAIRS, n))


# ---- decoder -----------------------------------------------------------------

def make_rule(role, pc, sym, offset=None, moves_head=False, wiring=None):
    """wiring = (fresh symbol or None, remove old edge, edges to add); None = splice."""
    label, context = role
    nodes, relations = match(label)
    effects = []
    if pc != "keep":
        effects += retarget("$self", "pc", "q", pc)
    if sym != "keep":
        effects += retarget("cell", "symbol", "a", sym)
    if context == "int":
        nodes += (NodePattern("neighbor", TAPE_CELL),)
        relations += (RelationPattern(*adj(offset, "cell", "neighbor")),)
        if moves_head:
            effects += retarget("$self", "head", "cell", "neighbor")
    elif context == "bnd":
        side = "right" if offset == ">" else "left"
        nodes += (NodePattern("end", f"boundary:{side}"),)
        relations += (RelationPattern(*adj(offset, "cell", "end")),)
        if moves_head:
            effects += retarget("$self", "head", "cell", "fresh")
        if wiring is None:                                   # splice primitive
            adds = [adj(offset, "cell", "fresh"), adj(offset, "fresh", "end")]
            wiring = ("blank_symbol", True, None)
        else:
            adds = [adj(offset, x, y) for x, y in wiring[2]]
        fresh_symbol, remove_old, _ = wiring
        effects.append(CreateNodeEffect("fresh", TAPE_CELL))
        if fresh_symbol:
            effects.append(RelationEffect("add", "fresh", "symbol", fresh_symbol))
        if remove_old:
            effects.append(RelationEffect("remove", *adj(offset, "cell", "end")))
        effects += [RelationEffect("add", *edge) for edge in adds]
    name = f"{label}-{context}"
    return RewriteRule(name=name, source_state=CONTROLLER, action="apply_effects",
                       context_nodes=nodes, context_relations=relations,
                       effects=tuple(effects))


# ---- behaviour tests ---------------------------------------------------------

CASES = (("0", "1", "t"), ("_", "0", "t"), ("1", "_", "s"), ("0", "0", "t"))


def situation(role, cells, head, write, q_next):
    """One table row for the role's move, applied to the given tape."""
    move, step = MOVE[role[0]]
    read = cells[head]
    nodes, edges, env = encode({("s", (read,)): (q_next, (write,), (move,))}, 1)
    edges = [e for e in edges if not (e.kind == NEXT or e.source == "c0"
                                      or e.kind == "head")]
    nodes = [n for n in nodes if n.id != "c0"]
    names = [f"c{i}" for i in range(len(cells))]
    template = next(n for n in encode({}, 1)[0] if n.id == "c0")
    nodes += [type(template)(name, TAPE_CELL) for name in names]
    edge = type(edges[0])
    edges += [edge(name, "symbol", f"s:{x}") for name, x in zip(names, cells)]
    chain = ["left0", *names, "right0"]
    edges += [edge(x, NEXT, y) for x, y in zip(chain, chain[1:])]
    edges.append(edge("controller", "head", names[head]))
    after = list(cells)
    after[head], position = write, head + step
    if position == len(after):
        after.append("_")
    elif position < 0:
        after.insert(0, "_")
        position = 0
    return nodes, edges, env, (q_next, after, position)


def situations(role):
    """(positive, negative) tapes: where the rule must act and must stay silent."""
    label, context = role
    step = MOVE[label][1]
    positive, negative = [], []
    for read, write, q_next in CASES:
        if context == "stay":
            positive += [situation(role, ["1", read, "0"], 1, write, q_next),
                         situation(role, [read], 0, write, q_next)]
            continue
        other = "1" if read != "1" else "0"
        near = [other, read] if step == 1 else [read, other]     # at the move-side end
        far = [read, other] if step == 1 else [other, read]      # at the opposite end
        near_head, far_head = (1, 0) if step == 1 else (0, 1)
        interior = situation(role, ["1", read, "0"], 1, write, q_next)
        ends = [situation(role, [read], 0, write, q_next),
                situation(role, near, near_head, write, q_next)]
        if context == "int":
            positive += [interior, situation(role, far, far_head, write, q_next)]
            negative += ends
        else:
            positive += ends
            negative += [interior, situation(role, far, far_head, write, q_next)]
    return positive, negative


SITUATIONS = {role: situations(role) for role in ROLES}


def read_back(state):
    """Return (q, tape, head), or None if any tape invariant is broken."""
    out = {}
    for r in state.relations:
        out.setdefault((r.source, r.kind), []).append(r.target)
    if any(len(v) != 1 for v in out.values()):
        return None
    cells = [n.id for n in state.nodes if n.state == TAPE_CELL]
    chain, cursor = [], out.get(("left0", NEXT), [None])[0]
    while cursor not in (None, "right0") and cursor not in chain:
        chain.append(cursor)
        cursor = out.get((cursor, NEXT), [None])[0]
    nexts = sum(1 for r in state.relations if r.kind == NEXT)
    if cursor != "right0" or sorted(chain) != sorted(cells) or nexts != len(chain) + 1:
        return None
    head = out.get(("controller", "head"), [None])[0]
    if head not in chain or any((c, "symbol") not in out for c in chain):
        return None
    tape = [out[c, "symbol"][0].removeprefix("s:") for c in chain]
    return out["controller", "pc"][0].removeprefix("q:"), tape, chain.index(head)


def works(rules, role):
    positive, negative = SITUATIONS[role]
    for wanted, group in ((True, positive), (False, negative)):
        for nodes, edges, env, expected in group:
            try:
                state = SystemState.create(nodes, edges, rules)
                children = [c for c, _, meta, _, _ in successors(state, env) if not meta]
            except (ValueError, KeyError):
                return False
            if wanted:
                if len(children) != 1 or read_back(children[0]) != expected:
                    return False
            elif children:
                return False
    return True


# ---- exact counting ------------------------------------------------------------

def genotypes(role, free_wiring):
    """All choices besides the (pc, sym) kernel."""
    if role[1] == "stay":
        return [{}]
    base = [{"offset": o, "moves_head": h} for o in "><" for h in (False, True)]
    if role[1] == "int" or not free_wiring:
        return base
    return [dict(g, wiring=w) for g in base
            for w in product((None, "a", "b", "blank_symbol"), (False, True), EDGE_SETS)]


def correct_set(role, free_wiring):
    return [(kernel, g) for kernel in KERNEL for g in genotypes(role, free_wiring)
            if works((make_rule(role, *kernel, **g),), role)]


def bits(p):
    return -log2(p)


def main():
    levels = {}
    for name, free in (("free wiring", True), ("splice", False)):
        found = {role: correct_set(role, free) for role in ROLES}
        p = {role: len(found[role]) / (len(KERNEL) * len(genotypes(role, free)))
             for role in ROLES}
        levels[name] = found, p
        print(f"[{name}]")
        for role in ROLES:
            space = len(KERNEL) * len(genotypes(role, free))
            print(f"  {role[0]:5s} {role[1]:4s}: {len(found[role])} of {space} genotypes work")

    for name, label in (("free wiring", "L0 independent rules, free wiring"),
                        ("splice", "L1 + splice primitive")):
        p = levels[name][1]
        total = sum(bits(x) for x in p.values())
        expected = sum(1 / x for x in p.values())
        print(f"{label}: whole-set feedback {total:.2f} bits; "
              f"per-rule feedback {expected:.0f} samples ({log2(expected):.2f} bits)")

    for name in levels:
        rng, count = random.Random(1), 0
        for combo in product(*(levels[name][0][role] for role in ROLES)):
            rules = [make_rule(role, *k, **g) for role, (k, g) in zip(ROLES, combo)]
            for _ in range(100):
                check(rng, rules, "><.", 1, set())
            count += 1
        print(f"[{name}] interpreters assembled from modules and verified: {count}")

    found = levels["splice"][0]
    shared = sum(
        _product(sum(1 for k, _ in found[role] if k == kernel) / len(genotypes(role, False))
                 for role in ROLES)
        for kernel in KERNEL) / len(KERNEL)
    print(f"L2 + one shared (pc, sym) kernel: {bits(shared):.2f} bits")

    flip = {">": "<", "<": ">"}
    stay = ROLES[4]

    def mirrored(kernel, right_int, right_bnd):
        return [make_rule(("right", "int"), *kernel, **right_int),
                make_rule(("right", "bnd"), *kernel, **right_bnd),
                make_rule(("left", "int"), *kernel,
                          **dict(right_int, offset=flip[right_int["offset"]])),
                make_rule(("left", "bnd"), *kernel,
                          **dict(right_bnd, offset=flip[right_bnd["offset"]])),
                make_rule(stay, *kernel)]

    ORDER = (ROLES[0], ROLES[1], ROLES[2], ROLES[3], stay)

    def whole(rules):
        return all(works((rule,), role) for rule, role in zip(rules, ORDER))

    side = genotypes(("right", "int"), False)
    l3 = [mirrored(k, i, b) for k in KERNEL for i in side for b in side]
    l4 = [mirrored(k, g, g) for k in KERNEL for g in side]
    for label, space in (("L3 + mirror symmetry", l3), ("L4 + boundary closure", l4)):
        good = [rules for rules in space if whole(rules)]
        rng = random.Random(1)
        for rules in good:                       # end-to-end check on random machines
            for _ in range(40):
                check(rng, rules, "><.", 1, set())
        print(f"{label}: {len(good)} of {len(space)} work: {bits(len(good) / len(space)):.2f} bits")

    seeds = ["".join(s) for s in product("><.", repeat=3)]
    good = []
    for seed in seeds:
        rules = construct(seed)
        rng = random.Random(1)
        try:
            for _ in range(40):
                check(rng, rules, "><.", 1, set())
            good.append(seed)
        except (AssertionError, KeyError):
            pass
    print(f"L5 constructor.py: seeds that work {good} of {len(seeds)}: "
          f"{bits(len(good) / len(seeds)):.2f} bits")


def _product(values):
    result = 1.0
    for value in values:
        result *= value
    return result


if __name__ == "__main__":
    main()
