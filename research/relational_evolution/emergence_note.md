# Reachability and compression are not evidence of emergence: a worked example in relational rewriting

Oleksandr A. Shvets · technical note, draft of 13 December 2026. Experiments and draft text were prepared with the help of Claude (Anthropic).

## Summary

A relational rewrite system can simulate Turing machines and can reach its own interpreter through rules that add rules. It is tempting to read this, or a short seed that generates the interpreter, as a sign of emergence. This note shows on one small system why neither reading is justified. The constructions are not claimed to be new. The contribution is a reproducible example with its controls, including a result against our own compression construction.

## Setting

A state is a finite graph of typed nodes and labelled relations together with a set of rewrite rules. A Turing machine is stored as data: its transition table, a controller, and each tape as a chain of cells between two boundary nodes. A rule matches a pattern and atomically rewires relations or creates a cell. The code is in `research/relational_evolution` of the [repository](https://github.com/oleksandr-shvets/acherontinium).

## Three interpreters

| Construction | Tapes | Rules | Rewrites per machine step |
| --- | --- | --- | --- |
| Atomic, one tape | 1 | 5 | 1 |
| Atomic, k tapes | k | 5^k | 1 |
| Sequential, table stored as a trie | any k | 10 | 3k+1 |
| Quantified over tapes | any k | 6 | 1 |

The proofs ([turing_encoding.md](turing_encoding.md)) are written by hand. The implementations are compared with a reference semantics on random runs: the atomic rules for k up to 3, the sequential rules for k = 1, 2, 3, 4 and 6, the quantified rules for k = 1, 2, 3, 4, 6 and 10. The last construction needs universal quantification over tapes, which our rule engine lacks and which `scripts/lib/nested.py` adds on top of it. At k = 3, 123 of the 125 atomic rules were exercised. This is testing, not machine verification.

## Reachability says little

A seed with no object-level rules and five meta-rules reaches the five-rule interpreter in five steps, in any order. The meta-rules carry the bodies of the rules they add. The path exists because it was written into the seed, so reachability alone measures nothing about what the system contributes.

## Compression and its failure

A constructor generates the k-tape atomic rules from a seed of three move offsets and the number k. Sizes in bytes after compression:

| Object | lzma | zlib |
| --- | --- | --- |
| Constructor source (Python) | 1228 | 1153 |
| Atomic rule set, k = 1 (JSON) | 624 | 560 |
| Atomic rule set, k = 2 | 1188 | 1250 |
| Atomic rule set, k = 3 | 3140 | 4762 |
| Atomic rule set, k = 4 | 12264 | 24241 |
| Sequential rule set, any k | 944 | 888 |
| Quantified rule set, any k | 652 | 586 |
| Quantified rule set plus quantifier source | 1272 | 1199 |

From k = 3 the constructor is clearly shorter than the rules it generates, and the seed adds only a few bytes. The advantage does not survive a comparison with other rule sets for the same task. The sequential interpreter is shorter than the constructor and serves every k, at the price of 3k+1 rewrites per machine step.

That price is not necessary. Six rules with a "for every tape" quantifier perform an atomic step for any k. So the constructor was compensating for something the rule language could not express, not for the demand for atomic steps. Its output is redundant once the language quantifies over tapes. If the quantifier's implementation is counted, that route is about as long as the constructor.

A compression criterion for a bootstrap should therefore count the constructor, and should compare with the shortest known rule sets for the same task, including slower ones. The figures compare JSON with Python and depend on the compressor. They are a baseline, not a measure of algorithmic information.

## Random seeds

How often does a uniform random seed decode to working rules? Every level below already fixes the table-lookup pattern and five rule roles. Probabilities are exact, from enumeration of each role; some genotypes are invalid and count as failures (`scripts/meta_search.py`).

| What the decoder also fixes | bits | About 1 seed in |
| --- | --- | --- |
| Nothing more, boundary wiring free | 43.9 | 1.7e13 |
| Splice as one primitive | 25.9 | 6.3e7 |
| + one shared control and symbol kernel | 11.6 | 3072 |
| + left as the mirror of right | 7.6 | 192 |
| + boundary rule follows the interior rule | 5.6 | 48 |
| Constructor with three offsets | 4.75 | 27 |

Every gain comes from putting more of the answer into the decoder. For a computable decoder G, the coding theorem gives -log2 P_G(x) ≥ K(x) - K(G) - O(1).

Testing and keeping each rule on its own changes the scaling: the expected number of samples becomes 49 260 instead of about 1.7e13. That number is calculated, not run, and it assumes a known split into rules and a test for each.

## Selection on whole runs

Here the search gets no roles and no per-rule tests (`scripts/curriculum.py`). It holds at most 8 of the 153 valid rules built with the splice primitive, changes one rule at a time and keeps the change if the number of passed runs does not drop. Each condition has 20 independent runs, 100 tests and at most 40 000 evaluations. In the `m` suites every test needs exactly m distinct correct rules.

| Test suite | Runs that found all five rules |
| --- | --- |
| Plain random runs, no knowledge of roles | 17/20 |
| m = 1 | 19/20 |
| m = 2 | 13/20 |
| m = 3 | 13/20 |
| m = 4 | 16/20 |
| m = 5 | 1/20 |
| Mixed m = 1 to 5 | 16/20 |
| m = 3, credit per correct step | 11/20 |
| Control without selection, m = 1 and m = 3 | 0/20 |

Selection on whole runs does find the rules in this space. We expected success to fall smoothly with m, and it did not: with 20 runs the differences among m = 1 to 4 should not be read as an order. Only m = 5 clearly fails. A random 8-rule set passes some test with probability 0.56 at m = 1, 0.0001 at m = 4, and in none of 20 000 samples at m = 5. Our untested explanation is that selection can start only if the budget contains a first chance success.

The split into rules is not discovered from nothing. One rule is one unit of mutation, the match pattern and the splice primitive are given, and a reference machine supplies the tests. The `m` suites are also balanced using knowledge of the correct rules; the plain random runs are not.

## Two cautions about testing

- An early boundary test used a one-cell tape and no negative cases. It accepted a wrong rule that becomes nondeterministic on longer tapes. A test must also check where a rule must not fire.
- The engine's validator rejects a rule that removes and adds the same relation, and then rejects the whole state containing it. The interpreter rules are not affected, but a rule generator has to filter such rules out.

## Related work

Computational completeness of graph transformation is known [1], as are very small universal rewrite systems [2]. Rules that rewrite rules appear in second-order graph grammars [3] and in reflective rewriting logic [4]. Our quantified rule set is a direct instance of known constructions, not a new one. In nested rules [6] it is a rule schema under the condition "there is a row such that every tape has one of five cases", which GROOVE's restricted syntax covers. In multi-amalgamation [5] it is an interaction scheme of one kernel rule and five multi-rules; the condition that every tape is covered has to be an application condition on the kernel, and the matching has to allow tapes to share preserved nodes. The same idea describes Petri net firing for any net with one kernel rule and two multi-rules [5]. We have not run our scheme in an existing tool. Bias of input-output maps towards simple outputs is studied in [7]. That complex functions evolve by building on simpler rewarded ones was shown with digital organisms [8].

This survey is preliminary. Reference [6] and the article behind [5] were read; the others rest on abstracts and search excerpts (see [related_work.md](related_work.md)).

## Conclusion

In this system, reachability was written into the seed, compression depended on which rules it was compared with, and higher success from random seeds came from information placed in the decoder, the decomposition or the tests. None of these is evidence of emergence. A claim of emergence would need to state in advance what was supplied, count it, and beat the controls above.

## References

1. A. Habel, D. Plump. [Computational completeness of programming languages based on graph transformation](https://pure.york.ac.uk/portal/en/publications/computational-completeness-of-programming-languages-based-on-grap/). FOSSACS 2001.
2. Y. Lafont. [Interaction combinators](https://doi.org/10.1006/inco.1997.2643). Information and Computation, 1997.
3. R. Machado, L. Ribeiro, R. Heckel. [Rule-based transformation of graph rewriting rules](https://doi.org/10.1016/j.tcs.2015.01.034). Theoretical Computer Science, 2015.
4. M. Clavel, J. Meseguer. [Reflection in rewriting logic, Maude manual](https://maude.cs.illinois.edu/maude1/manual/maude-manual-html/maude-manual_20.html).
5. H. Ehrig, C. Ermel, U. Golas, F. Hermann. [Multi-amalgamated transformations](https://doi.org/10.1007/978-3-662-47980-3_6). In Graph and Model Transformation, Springer, 2015. Based on U. Golas, A. Habel, H. Ehrig, [Multi-amalgamation of rules with application conditions in M-adhesive categories](https://doi.org/10.1017/S0960129512000345), Mathematical Structures in Computer Science 24(4), 2014.
6. A. Rensink, J.-H. Kuperus. [Repotting the geraniums: on nested graph transformation rules](https://journal.ub.tu-berlin.de/eceasst/article/view/260).
7. K. Dingle, C. Camargo, A. Louis. [Input-output maps are strongly biased towards simple outputs](https://doi.org/10.1038/s41467-018-03101-6). Nature Communications, 2018.
8. R. Lenski, C. Ofria, R. Pennock, C. Adami. [The evolutionary origin of complex features](https://doi.org/10.1038/nature01568). Nature, 2003.
