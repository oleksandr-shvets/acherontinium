"""Checks behind the claims in turing_encoding.md and emergence_note.md.

Run from the repository root:
    python -m pytest research/relational_evolution/scripts/tests
"""
import lzma
import random
import zlib
from itertools import product

import pytest

from ..lib import ktape, nested, sequential
from .. import autonomous_bootstrap, curriculum, meta_search
from ..lib.constructor import CANONICAL, construct, description
from ..lib.model import MetaRule, SystemState, successors
from ..lib.turing import NEXT
from ..lib.universal_interpreter import TAPE_CELL, interpreter_rules

STEP = {"R": 1, "L": -1, "S": 0}
PACKERS = {"lzma": lambda b: len(lzma.compress(b, preset=9 | lzma.PRESET_EXTREME)),
           "zlib": lambda b: len(zlib.compress(b, 9))}


# ---- helpers ---------------------------------------------------------------

def graph(table, tapes):
    """Atomic encoding with the given (cells, head) on every tape."""
    k = len(tapes)
    tag = (lambda i: "") if k == 1 else str
    nodes, edges, env = ktape.encode(table, k)
    cell_node, edge = type(nodes[0]), type(edges[0])
    old = {f"c{i}" for i in range(k)}
    nodes = [n for n in nodes if n.id not in old]
    edges = [e for e in edges if e.kind != NEXT and e.source not in old
             and not e.kind.startswith("head")]
    for i, (cells, head) in enumerate(tapes):
        names = [f"c{i}_{j}" for j in range(len(cells))]
        nodes += [cell_node(n, TAPE_CELL) for n in names]
        edges += [edge(n, "symbol", f"s:{x}") for n, x in zip(names, cells)]
        chain = [f"left{i}", *names, f"right{i}"]
        edges += [edge(a, NEXT, b) for a, b in zip(chain, chain[1:])]
        edges.append(edge("controller", "head" + tag(i), names[head]))
    return nodes, edges, env


def successors_of(nodes, edges, env, rules):
    return sequential.successor_list(SystemState.create(nodes, edges, rules), env)


def positions():
    """Every head position on tapes of length 1 to 3."""
    return [(length, head) for length in (1, 2, 3) for head in range(length)]


# ---- Theorems 1 and 2 ------------------------------------------------------

def test_one_tape_rules_equal_the_interpreter():
    assert set(construct(CANONICAL)) == set(interpreter_rules())
    assert set(ktape.construct_k(CANONICAL, 1)) == set(interpreter_rules())


@pytest.mark.parametrize("role", meta_search.ROLES)
def test_each_interpreter_rule_acts_only_in_its_context(role):
    name = f"interpret-{role[0]}" + ("-extend" if role[1] == "bnd" else "")
    rule, = [r for r in interpreter_rules() if r.name == name]
    assert meta_search.works((rule,), role)


@pytest.mark.parametrize("k, runs", [(1, 40), (2, 40), (3, 10)])
def test_atomic_random_runs(k, runs):
    rng, rules = random.Random(k), ktape.construct_k(CANONICAL, k)
    for _ in range(runs):
        ktape.check(rng, rules, CANONICAL, k, set())


def test_atomic_two_tapes_every_context():
    """Exactly one of the 25 rules applies for every move pair and head position."""
    rules = ktape.construct_k(CANONICAL, 2)
    for moves, places in product(product("RLS", repeat=2),
                                 product(positions(), repeat=2)):
        table = {("s", ("0", "0")): ("t", ("1", "1"), moves)}
        tapes = [(["0"] * length, head) for length, head in places]
        assert len(successors_of(*graph(table, tapes), rules)) == 1, (moves, places)


@pytest.mark.parametrize("table", [{}, {("s", ("1",)): ("t", ("1",), ("R",))}])
def test_atomic_undefined_transition_has_no_successor(table):
    assert not successors_of(*graph(table, [(["0"], 0)]), interpreter_rules())


def test_self_loop_has_a_successor():
    table = {("s", ("_",)): ("s", ("_",), ("S",))}
    assert len(successors_of(*graph(table, [(["_"], 0)]), interpreter_rules())) == 1


# ---- Theorem 3 ---------------------------------------------------------------

@pytest.mark.parametrize("k, runs", [(1, 40), (2, 40), (3, 20), (4, 10)])
def test_sequential_random_runs(k, runs):
    rng, rules = random.Random(k), sequential.sequential_rules()
    for _ in range(runs):
        sequential.check(rng, rules, k, set())


@pytest.mark.parametrize("k, missing_tape", [(1, 0), (2, 0), (2, 1), (3, 2)])
def test_sequential_missing_row_changes_no_machine_data(k, missing_tape):
    read = tuple("1" if i == missing_tape else "_" for i in range(k))
    table = {("s", read): ("t", ("0",) * k, ("R",) * k)}
    nodes, edges, env = sequential.encode(table, k)
    current = SystemState.create(nodes, edges, sequential.sequential_rules())
    for _ in range(3 * k + 2):
        options = sequential.successor_list(current, env)
        if not options:
            break
        assert len(options) == 1
        current = options[0][0]
    assert not sequential.successor_list(current, env)
    before = {(e.source, e.kind, e.target) for e in edges}
    after = {(e.source, e.kind, e.target) for e in current.relations}
    assert {kind for _, kind, _ in before ^ after} <= {"idle", "reading", "at"}


# ---- Theorem 4: quantified rule ----------------------------------------------

def quantified(table, k):
    nodes, edges, env = nested.encode(table, k)
    return nested.successors_of(SystemState.create(nodes, edges), env)


@pytest.mark.parametrize("k, runs", [(1, 40), (2, 40), (3, 20), (6, 5)])
def test_quantified_random_runs(k, runs):
    rng = random.Random(k)
    for _ in range(runs):
        nested.check(rng, k)


def test_quantified_scheme_does_not_depend_on_k():
    assert len(nested.CASES) == 5


@pytest.mark.parametrize("k, mismatched", [(1, 0), (2, 0), (2, 1), (3, 2)])
def test_quantified_step_needs_every_tape(k, mismatched):
    read = tuple("1" if i == mismatched else "_" for i in range(k))
    table = {("s", read): ("t", ("0",) * k, ("R",) * k)}
    assert not quantified(table, k)


def test_quantified_partial_row_is_ignored():
    """A row matching only one tape must not add a second, partial update."""
    table = {("s", ("_", "_")): ("t", ("0", "0"), ("R", "R")),
             ("s", ("_", "1")): ("u", ("1", "1"), ("L", "L"))}
    assert len(quantified(table, 2)) == 1


# ---- bootstrap ---------------------------------------------------------------

def test_bootstrap_demo():
    initial, booted, _, certificate, trace, halted = autonomous_bootstrap.demo()
    assert not initial.rules
    assert set(booted.rules) == set(interpreter_rules())
    assert len(certificate.meta_steps) == 5 and certificate.data_preserved
    assert len(trace) == 2 and halted


def test_bootstrap_installs_in_any_order():
    # one table row, so that the environment allows every state and relation kind
    nodes, edges, env = graph({("s", ("_",)): ("t", ("1",), ("R",))}, [(["_"], 0)])
    boot = type(nodes[0])("bootstrap", "boot")
    env = type(env)(**{**env.__dict__, "allowed_states": env.allowed_states | {"boot"}})
    metas = tuple(MetaRule(name=f"install:{r.name}", trigger_state="boot",
                           action="add_rule", rule=r) for r in interpreter_rules())
    seed = SystemState.create((*nodes, boot), edges, rules=(), meta_rules=metas)
    for order in range(10):
        rng, current = random.Random(order), seed
        for remaining in range(5, 0, -1):
            options = [c for c, _, meta, _, _ in successors(current, env) if meta]
            assert len(options) == remaining
            current = rng.choice(options)
        assert set(current.rules) == set(interpreter_rules())
        assert not [1 for x in successors(current, env) if x[2]]


# ---- emergence_note.md -------------------------------------------------------

def test_constructor_seeds_give_the_expected_rule_counts():
    for seed in product("><.", repeat=3):
        assert len(construct("".join(seed))) == sum(1 if o == "." else 2 for o in seed)


@pytest.mark.parametrize("packer", PACKERS)
def test_compression_comparisons(packer):
    size = PACKERS[packer]
    import inspect
    source = "".join(inspect.getsource(f) for f in (
        ktape.retarget, ktape.adj, ktape.fragments, ktape.compose,
        ktape.construct_k)).encode()
    atomic = {k: size(description(ktape.construct_k(CANONICAL, k))) for k in (1, 3)}
    shortest = size(description(sequential.sequential_rules()))
    assert atomic[1] < size(source) < atomic[3]
    assert shortest < size(source)
    nested_sizes = {name: packed[packer] for name, (_, packed) in nested.sizes().items()}
    assert nested_sizes["nested scheme (6 rules)"] < shortest
    assert nested_sizes["scheme + quantifier code"] > size(source)


def test_random_seed_counts():
    """Correct genotypes per role at the two enumerated levels."""
    for role in meta_search.ROLES:
        assert len(meta_search.correct_set(role, False)) == 1
    assert len(meta_search.correct_set(("right", "int"), True)) == 1


def test_tape_model_matches_the_engine():
    curriculum.validate_model(trials=300)


def test_selection_regression():
    """One seeded run that finds the five rules from single-role tests."""
    solved, _, correct = curriculum.search(((1,), False, 0, 10_000))
    assert solved and correct == 5
