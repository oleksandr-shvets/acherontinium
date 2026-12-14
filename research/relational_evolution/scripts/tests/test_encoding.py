"""Checks behind regimes.md, section 7 (encoding invariance).

Run from the repository root:
    python -m pytest research/relational_evolution/scripts/tests
"""
from ..lib.encoding import describe, search_structural
from ..lib.regimes import Q_KS, Q_SS, ks_inhabitant, ss_inhabitant


def test_structural_encodings_connect_ks_to_ss():
    """The MEB branch collapses in the kind-merge direction: some gadget
    encoding (auxiliary marker nodes) is faithful."""
    result = search_structural(ks_inhabitant(), Q_KS, Q_SS)
    print(f"ks->ss: {result['admissible']} admissible, "
          f"{len(result['faithful'])} faithful")
    for translation in result["faithful"][:3]:
        print("  faithful:", describe(translation))
    assert result["admissible"] > 0
    assert len(result["faithful"]) > 0


def test_reverse_direction_with_structural_encodings():
    """Report whether the state-merge direction stays blocked even when
    structural encodings are allowed; the note quotes these numbers."""
    result = search_structural(ss_inhabitant(), Q_SS, Q_KS)
    print(f"ss->ks: {result['admissible']} admissible, "
          f"{len(result['faithful'])} faithful")
    for translation in result["faithful"][:3]:
        print("  faithful:", describe(translation))
    # Whatever the enumeration decides, it must be decisive:
    # the counts are of the full search space, so this assertion only
    # guards against a silent truncation of the enumeration.
    assert result["admissible"] > 0


def test_witness_pair_still_translatable():
    """Sanity: the stripped witnesses of regimes.md remain translatable
    under depth-0 gadgets (they are a subset of the old class)."""
    from ..lib.regimes import ks_witness, ss_witness
    ks = search_structural(ks_witness(), Q_KS, Q_SS)
    ss = search_structural(ss_witness(), Q_SS, Q_KS)
    assert len(ks["faithful"]) > 0
    assert len(ss["faithful"]) > 0
