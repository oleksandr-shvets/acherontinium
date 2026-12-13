# Related work and the random-seed experiment

**Status:** preliminary survey, December 2026. Based on abstracts and search
excerpts, not on a full reading of the papers. "Not found" does not mean "does
not exist".

## 1. Prior work

| Claim in this project | Closest prior work | What differs here |
|---|---|---|
| Graph rewriting simulates Turing machines (Theorems 1, 2) | Habel and Plump, *Computational completeness of programming languages based on graph transformation*, FOSSACS 2001 [1] | A specific encoding with one rewrite per machine step |
| A fixed, small rule set is universal (Theorem 3) | Lafont, *Interaction combinators*, 1997: three symbols, six rules [2] | Ten rules interpreting a k-tape table stored as data; no minimality claim |
| Rules that create or change rules (bootstrap) | Machado, Ribeiro, Heckel, second-order graph grammars, 2015 [3]; reflection in rewriting logic (Clavel, Meseguer; Maude) [4] | A reachability example whose seed carries the rule bodies |
| A constructor generates the k-tape rule family | Amalgamated transformation [5]; nested rules (Rensink, Kuperus) [6] | No clear difference. Whether nested rules express an atomic k-tape step independently of k is a conjecture to check |
| Random inputs to a map favour some outputs | Dingle, Camargo, Louis, *Input-output maps are strongly biased towards simple outputs*, 2018 [7] | Section 2 measures one hand-made family of maps |

The requirement that a description length include the decoder is standard in
algorithmic information theory. Section 8 of `turing_encoding.md` is best read
as a methodological note.

1. https://pure.york.ac.uk/portal/en/publications/computational-completeness-of-programming-languages-based-on-grap/
2. https://doi.org/10.1006/inco.1997.2643
3. https://doi.org/10.1016/j.tcs.2015.01.034
4. https://maude.cs.illinois.edu/maude1/manual/maude-manual-html/maude-manual_20.html
5. https://doi.org/10.1007/978-3-662-47980-3_6
6. https://journal.ub.tu-berlin.de/eceasst/article/view/260
7. https://doi.org/10.1038/s41467-018-03101-6

## 2. Which meta-rules make a random seed yield the interpreter?

`meta_search.py` compares decoders from random seeds to rule sets. All levels
share a skeleton (the table-lookup pattern and five rule roles), so even the
first level is far from blind search. A rule set counts as working by
behaviour, not by equality of text. `bits` is -log2 of the probability that a
uniform seed works.

| Level: what the decoder fixes | bits | about 1 seed in |
|---|---|---|
| L0: skeleton only, boundary wiring free | 43.9 | 1.7e13 |
| L1: + splice as one primitive | 25.9 | 6.3e7 |
| L2: + one shared control/symbol kernel | 11.6 | 3072 |
| L3: + left is the mirror of right | 7.6 | 192 |
| L4: + boundary rule follows the interior rule | 5.6 | 48 |
| L5: `constructor.py` (three offsets) | 4.75 | 27 |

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
