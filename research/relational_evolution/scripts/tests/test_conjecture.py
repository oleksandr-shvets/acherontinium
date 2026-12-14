"""Checks behind regimes.md, section 7.4 (the state-cardinality conjecture).

The matrix computations are cached at module scope so the whole file shares
one exhaustive run. Runtime is dominated by the state matrix (nine pairs,
about 30k translations in total).

Run from the repository root:
    python -m pytest research/relational_evolution/scripts/tests
"""
import pytest

from ..lib import state_conjecture


@pytest.fixture(scope="module")
def state_matrix():
    return state_conjecture.run_state_matrix()


@pytest.fixture(scope="module")
def kind_matrix():
    return state_conjecture.run_kind_matrix()


@pytest.fixture(scope="module")
def combined():
    return state_conjecture.run_combined()


def key(row):
    return (row["m_src"], row["n_src"], row["m_tgt"], row["n_tgt"])


def test_state_dimension_follows_the_refined_conjecture(state_matrix, capsys):
    """Refined conjecture: faithful encodings exist exactly when
    n_src <= n_tgt + 1 -- the target's total state budget, its inert
    anchor state included, is what can be conscripted into behavior.
    (The naive n_src <= n_tgt prediction fails: the (m=1, n=3) -> (n=2)
    pair has 72 faithful encodings that run the cycle through the anchor
    state.)"""
    for row in state_matrix:
        print(f"m{row['m_src']}n{row['n_src']} -> m{row['m_tgt']}n{row['n_tgt']}: "
              f"{row['admissible']:5d} admissible, {row['faithful']:4d} faithful")
        expected = row["n_src"] <= row["n_tgt"] + 1
        assert (row["faithful"] > 0) == expected, row


def test_kind_dimension_never_blocks(kind_matrix):
    """With n_src = n_tgt, kinds never obstruct the structural class."""
    for row in kind_matrix:
        assert row["faithful"] > 0, row


def test_state_pressure_dominates_kind_pressure(combined):
    """Combined pairs: state overfullness blocks even with richer or
    gadget-absorbable kind structure; state fit succeeds despite kind
    merging."""
    rows = {key(r): r for r in combined}
    assert rows[(2, 4, 1, 2)]["faithful"] == 0
    assert rows[(1, 4, 2, 2)]["faithful"] == 0
    assert rows[(2, 2, 1, 4)]["faithful"] > 0
