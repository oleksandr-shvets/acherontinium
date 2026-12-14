# Related work and the random-seed experiment

**Status:** preliminary survey, December 2026. Sources [6] and the article
behind [5] were read (see section 4); the rest rests on abstracts and search
excerpts. "Not found" does not mean "does
not exist".

## 1. Prior work

| Claim in this project | Closest prior work | What differs here |
|---|---|---|
| Graph rewriting simulates Turing machines (Theorems 1, 2) | Habel and Plump, *Computational completeness of programming languages based on graph transformation*, FOSSACS 2001 [1] | A specific encoding with one rewrite per machine step |
| A fixed, small rule set is universal (Theorem 3) | Lafont, *Interaction combinators*, 1997: three symbols, six rules [2] | Ten rules interpreting a k-tape table stored as data; no minimality claim |
| Rules that create or change rules (bootstrap) | Machado, Ribeiro, Heckel, second-order graph grammars, 2015 [3]; reflection in rewriting logic (Clavel, Meseguer; Maude) [4] | A reachability example whose seed carries the rule bodies |
| A constructor generates the k-tape rule family | Amalgamated transformation [5]; nested rules (Rensink, Kuperus) [6] | None: `scripts/lib/nested.py` is a direct instance of both, see section 4 |
| Random inputs to a map favour some outputs | Dingle, Camargo, Louis, *Input-output maps are strongly biased towards simple outputs*, 2018 [7] | Section 2 measures one hand-made family of maps |
| Replicator analogues: pattern, rule, invariant replication | von Neumann's universal constructor [8]; Tomita and Murata, self-description on graph-rewriting automata [9] | `replicators.md` separates the three analogue roles as predicates in one exhaustively checked rewrite model, read atemporally |
| Transformation category and regime-change translations | Adhesive categories and DPO rewriting [10, 11]; multi-amalgamation and nested rules [5, 6] | `regimes.md` instantiates the category on a finite engine with `validate` as the axiom predicate, and regime change as state/kind maps; faithfulness is checked by enumeration, not axiomatized |

The requirement that a description length include the decoder is standard in
algorithmic information theory. Section 8 of `turing_encoding.md` is best read
as a methodological note.

1. https://pure.york.ac.uk/portal/en/publications/computational-completeness-of-programming-languages-based-on-grap/
2. https://doi.org/10.1006/inco.1997.2643
3. https://doi.org/10.1016/j.tcs.2015.01.034
4. https://maude.cs.illinois.edu/maude1/manual/maude-manual-html/maude-manual_20.html
5. Ehrig, Ermel, Golas, Hermann, *Multi-amalgamated transformations*, 2015,
   https://doi.org/10.1007/978-3-662-47980-3_6
6. https://journal.ub.tu-berlin.de/eceasst/article/view/260
7. https://doi.org/10.1038/s41467-018-03101-6
8. J. von Neumann, *Theory of Self-Reproducing Automata*, University of Illinois Press, 1966 (edited posthumously by A. W. Burks); the constructor/description split, known to us from secondary sources.
9. https://doi.org/10.1007/11553090_71 (abstract level only)
10. https://doi.org/10.1051/ita:2005028 (abstract level only)
11. Ehrig, Ehrig, Prange, Taentzig, *Fundamentals of Algebraic Graph Transformation*, Springer, 2006 (title and publisher known; not read here)

## 2. Which meta-rules make a random seed yield the interpreter?

`scripts/meta_search.py` compares decoders from random seeds to rule sets. All levels
share a skeleton (the table-lookup pattern and five rule roles), so even the
first level is far from blind search. A rule set counts as working by
behaviour, not by equality of text. `bits` is -log2 of the probability that a
uniform seed works. Some genotypes are rejected by the engine's validator and
count as failures.

| Level: what the decoder fixes | bits | about 1 seed in |
|---|---|---|
| L0: skeleton only, boundary wiring free | 43.9 | 1.7e13 |
| L1: + splice as one primitive | 25.9 | 6.3e7 |
| L2: + one shared control/symbol kernel | 11.6 | 3072 |
| L3: + left is the mirror of right | 7.6 | 192 |
| L4: + boundary rule follows the interior rule | 5.6 | 48 |
| L5: `scripts/lib/constructor.py` (three offsets) | 4.75 | 27 |

**Modular feedback.** If each rule is tested and kept on its own, the expected
number of samples is the sum of 1/p over the rules, not the product: 49 260
instead of about 1.7e13 at L0, and 204 instead of 6.3e7 at L1.

**Reading.**

- L1 to L5 gain probability because the decoder already contains more of the
  answer. For a computable decoder G, the coding theorem gives
  -log2 P_G(x) >= K(x) - K(G) - O(1): a seed cannot save more information than
  the decoder carries.
- Modular feedback changes the scaling without fixing more of the rules, but it
  takes information from elsewhere: a known decomposition into modules and a
  test for each.
- Tests must constrain behaviour both ways. An earlier version used a
  one-cell tape for boundary rules and no negative cases; it accepted a second,
  wrong boundary rule that becomes nondeterministic on longer tapes.

None of these results is evidence of emergence. The numbers depend on how the
genotype space is parameterized and hold only for these spaces.

## 3. Can selection on whole-machine tests find the rules?

`scripts/curriculum.py` removes role labels and per-rule tests. The search holds at most
8 of the 153 valid splice-level rules, changes one rule at a time and keeps the
change if the number of passed whole runs does not drop. 20 independent runs per
condition, 100 tests, at most 40 000 evaluations. In the `m` suites each test
needs exactly m distinct correct rules.

| Suite | solved | P(random 8-rule set passes a test) |
|---|---|---|
| plain random runs, no knowledge of roles | 17/20 | not measured |
| m = 1 | 19/20 | 0.56 |
| m = 2 | 13/20 | 0.051 |
| m = 3 | 13/20 | 0.0024 |
| m = 4 | 16/20 | 0.0001 |
| m = 5 | 1/20 | below the resolution of 20 000 samples |
| mixed m = 1..5 | 16/20 | not measured |
| m = 3, credit per correct step | 11/20 | not measured |

A control without selection (40 000 independent random 8-rule sets per run)
solved 0/20 for m = 1 and m = 3.

**Reading.**

- Whole-run selection finds the five rules without roles or per-rule tests.
- The expectation that success falls smoothly with m was wrong. With 20 runs the
  differences among m = 1..4 should not be read as an order. Only m = 5 clearly
  fails. A likely explanation, not tested directly: what matters is whether the
  budget contains a first chance pass, after which selection can build on it.
- The decomposition is not discovered from nothing: one rule is one unit of
  mutation, the match pattern and the splice primitive are given, and the tests
  come from a reference machine.
- The `m` suites are balanced using knowledge of the correct rules. Only the
  plain-random-runs condition is free of this.
- Related: Lenski, Ofria, Pennock and Adami, *The evolutionary origin of complex
  features*, 2003, https://doi.org/10.1038/nature01568, found that complex
  functions evolved by building on simpler rewarded ones. This experiment does
  not contradict that and adds no general principle.

## 4. Is the quantified interpreter already covered by prior work?

Yes. Read for this: Rensink and Kuperus [6], in full; and Golas, Habel and
Ehrig, *Multi-amalgamation of rules with application conditions in M-adhesive
categories*, 2014, https://doi.org/10.1017/S0960129512000345, main text without
checking the appendix proofs. The book chapter [5] states that its theory is
based on a 2014 article by these authors; the chapter itself was not read.

| `scripts/lib/nested.py` | Nested rules [6] | Multi-amalgamation |
|---|---|---|
| Kernel rule | existential root of the rule schema | kernel rule |
| Five cases | disjunction of existential sub-rules under "for all tapes" | five multi-rules of one interaction scheme |
| All effects in one update | amalgamated rule (Definition 6) | amalgamated rule (Definition 5.1) |
| Every tape must be covered | the universal condition itself | not implied by maximal matching; needs a nested application condition on the kernel |

Two points to respect in a formal translation:

- Tapes share symbol, state and direction nodes. Multi-amalgamation therefore
  needs maximal weakly *independent* matching; weakly *disjoint* matching would
  reject tapes that share a preserved node.
- With maximal matching alone, a row that fits only some tapes would update only
  those. `scripts/lib/nested.py` rejects it.

The article's motivating example replaces infinitely many Petri net firing rules
by one kernel rule and two multi-rules. That is the same step this project took
from 5^k rules to six. Neither construction was run in GROOVE, AGG or Henshin.

