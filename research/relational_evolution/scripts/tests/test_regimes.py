"""Checks behind the claims in regimes.md.

Run from the repository root:
    python -m pytest research/relational_evolution/scripts/tests
"""
from dataclasses import replace

from ..lib.model import SystemState, canonicalize, successors, validate
from ..lib import regimes


INHABITANTS = [
    ("(Q_ks, S_ks)", regimes.ks_inhabitant(), regimes.Q_KS),
    ("(Q_ss, S_ss)", regimes.ss_inhabitant(), regimes.Q_SS),
    ("(Q_ks, witness)", regimes.ks_witness(), regimes.Q_KS),
    ("(Q_ss, witness)", regimes.ss_witness(), regimes.Q_SS),
]


# ---- engine-level facts used by the note -----------------------------------

def test_forward_invariance():
    """Composability is a theorem of the engine at these bounds (section 3.1)."""
    for name, state, env in INHABITANTS:
        for next_state, *_ in successors(state, env):
            assert validate(next_state, env), name


def test_explorations_not_truncated():
    """The behavior graphs compare full reachability closures, not cutoffs."""
    for name, state, env in INHABITANTS:
        result = regimes.explore(state, env)
        assert not result.truncated, name


def test_rnf_is_relabeling_invariant():
    """Justifies enumerating node maps as bijections onto the same ids."""
    for name, state, env in INHABITANTS:
        ids = [node.id for node in state.nodes]
        shifted = SystemState.create(
            [replace(node, id=node.id + "*") for node in state.nodes],
            [replace(e, source=e.source + "*", target=e.target + "*")
             for e in state.relations],
            state.rules, state.meta_rules,
        )
        assert canonicalize(state) == canonicalize(shifted), (name, ids)


# ---- meta-invariants (regimes.md, section 5) -------------------------------

def test_meta_invariants_hold():
    for name, state, env in INHABITANTS:
        invariants = regimes.meta_invariants(state, env)
        assert all(invariants.values()), (name, invariants)


def test_individuation_distinguishes_roles():
    """The predicate is not vacuous: a symmetric configuration fails it."""
    symmetric = SystemState.create(
        nodes=[regimes.Node("u", "a"), regimes.Node("v", "a"), regimes.Node("x", "e")],
        relations=[regimes.Relation("u", "t", "x"), regimes.Relation("v", "t", "x")],
    )
    assert regimes.automorphisms(symmetric) == 2
    assert not regimes.individuation(symmetric)


# ---- the bounded MEB instance (regimes.md, section 6.3) --------------------

def test_meb_pair_mutually_inaccessible():
    """Every admissible translation between the pair fails faithfulness."""
    for source, source_env, target_env in [
        (regimes.ks_inhabitant(), regimes.Q_KS, regimes.Q_SS),
        (regimes.ss_inhabitant(), regimes.Q_SS, regimes.Q_KS),
    ]:
        result = regimes.search_faithful(source, source_env, target_env)
        assert result["admissible"] > 0, "translations exist but none is faithful"
        assert result["faithful"] == []


def test_witness_translations_exist():
    """The checker is not vacuous: stripped inhabitants are faithfully
    translatable in both directions, by the same enumeration."""
    ks_result = regimes.search_faithful(regimes.ks_witness(), regimes.Q_KS, regimes.Q_SS)
    ss_result = regimes.search_faithful(regimes.ss_witness(), regimes.Q_SS, regimes.Q_KS)
    assert len(ks_result["faithful"]) > 0
    assert len(ss_result["faithful"]) > 0


def test_ks_behavior_shape():
    """Anchor for the reading in section 6.3: the initial configuration of
    S_ks has two one-step successors, not the four the merged rules give."""
    classes, edges = regimes.behavior(regimes.ks_inhabitant(), regimes.Q_KS)
    assert len(classes) == 4
    assert len(edges) == 6
