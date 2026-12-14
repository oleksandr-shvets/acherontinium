"""Checks behind the claims in replicators.md.

Run from the repository root:
    python -m pytest research/relational_evolution/scripts/tests
"""
from ..lib import replicators


# ---- pattern replication (H1): the copier ----------------------------------

def test_pattern_multiplicity_increases():
    """The template k-chain occurs once in the seed and twice after copying."""
    report = replicators.pattern_replication_report()
    assert report["initial"] == 1
    assert report["maximum"] == 2
    assert not report["truncated"]


def test_copier_needs_the_copy_rules():
    """Control: without rules the multiplicity never changes."""
    report = replicators.inert_report()
    assert report["successor_count"] == 0
    assert report["multiplicity"] == 1


# ---- rule replication: the self-growing program ----------------------------

def test_program_grows_along_a_derivation():
    """Reachable program sizes include 1, 2 and 3 rules: meta-rules add
    rules whose firing triggers further meta-rules."""
    report = replicators.rule_replication_report()
    assert report["program_sizes"] == [1, 2, 3]
    assert not report["truncated"]


# ---- invariant replication (H2): growth without a template -----------------

def test_chain_invariant_is_forward_invariant_under_growth():
    """Phi holds in every reachable configuration while the domain grows."""
    report = replicators.invariant_replication_report()
    assert report["invariant_holds_everywhere"]
    low, high = report["node_count_range"]
    assert low == 1
    assert high > low
    assert not report["truncated"]


def test_chain_invariant_rejects_branched_shapes():
    """The predicate is not vacuous: a branched k-graph violates it."""
    state = replicators.SystemState.create(
        nodes=[replicators.Node("a", "cell"), replicators.Node("b", "cell"),
               replicators.Node("c", "cell")],
        relations=[replicators.Relation("a", "k", "b"), replicators.Relation("a", "k", "c")],
    )
    assert not replicators.chain_invariant(state)


# ---- embedding counting -----------------------------------------------------

def test_multiplicity_counts_state_sharpened_templates():
    """A state-constrained template is sharper than the structure-only one:
    the mirror chain matches the structure but not the template states."""
    state = replicators.COPIER_SEED
    assert replicators.multiplicity(replicators.K_CHAIN, state) == 1
    sharpened = replicators.Pattern(
        states=("t1", "t2", "t3"), edges=((0, "k", 1), (1, "k", 2))
    )
    assert replicators.multiplicity(sharpened, state) == 1
    mirror = replicators.Pattern(
        states=("u1", "u2", "u3"), edges=((0, "k", 1), (1, "k", 2))
    )
    assert replicators.multiplicity(mirror, state) == 0
