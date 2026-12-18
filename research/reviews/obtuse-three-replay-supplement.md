# Clean replay supplement for three-length palettes

18 December 2026. **Verdict valid for reproducibility.** All three producers and the separate arithmetic checker completed successfully. Every row below matched its retained record, including the superseded prefixes. This supplements the [continuation review](obtuse-three-completion-hostile.md) and [terminal audit](obtuse_three_final_audit.md). The earlier reports retain their original replay boundaries. The test here is whether the stored continuation records, including budget-limited prefixes, are reproduced from their indexed inputs by fresh producer runs.

## Method

The [continuation](../lemmas/obtuse-three-completion.md#computation-and-restart) gives the finite domains, encodings and budgets. I ran the following commands in the locked environment with CPython 3.12.16 and assertions enabled. There was no wall-time cap, additional memory limit, randomization or write mode. Each producer used a fresh process. For the two batches, every job starts at its root, using the earlier records for word pairs. The printed rows follow equality assertions on whole decoded records, including pending paths, counts and ordered codes. The stored batches have four and seven distinct indices respectively with no duplicate lines by index. The supplemental producer reads the earlier paths and recomputes its sets of codes before comparing them to the stored JSON.

    mise exec -- conda run --no-capture-output -n arisearch python -u research/searches/obtuse_three_rings.py
    mise exec -- conda run --no-capture-output -n arisearch python -u research/searches/obtuse_three_extended.py
    mise exec -- conda run --no-capture-output -n arisearch python -u research/searches/obtuse_three_twelve.py
    mise exec -- conda run --no-capture-output -n arisearch python research/reviews/verify_obtuse_three_completion.py

## Retained batch records

| Batch | Index | Status | Visits | Pending paths | Quotient codes |
|---|---:|---|---:|---:|---:|
| [Rings](../certificates/obtuse-three-rings.jsonl) | 191 | crown cap | 14 | 0 | 0 |
| Rings | 212 | finished | 21,017 | 0 | 22 |
| Rings | 263 | crown cap | 58,823 | 0 | 30 |
| Rings | 270 | visit cap | 750,000 | 0 | 74 |
| [Extended](../certificates/obtuse-three-extended.jsonl) | 191 | finished | 46,273 | 0 | 19 |
| Extended | 261 | finished | 494,123 | 0 | 20 |
| Extended | 263 | finished | 231,712 | 0 | 54 |
| Extended | 264 | finished | 380,046 | 0 | 45 |
| Extended | 271 | visit cap | 1,000,000 | 0 | 65 |
| Extended | 272 | visit cap | 1,000,000 | 347 | 85 |
| Extended | 273 | finished | 988,464 | 0 | 24 |

The [additional codes](../certificates/obtuse-three-additional.json) matched exactly. At 197, 266, 267 and 272 the producer reported 2, 13, 9 and 6 reduced spaces and 1, 3, 3 and 3 distinct codes respectively. At 267 six unmatched groups had multiplicities 156, 20, 7, 7, 80 and 15. The separate arithmetic checker completed and accounted for their total of 285 paths by 271 direction contradictions and 14 capacity contradictions. It verified all 167 paths at 197, 686 at 266, 1,389 other paths at 267 and 347 in the old 272 prefix by gluings. Its historical aggregate still includes the superseded order row at 217. Only the [separately reviewed replacement](obtuse_three_final_audit.md#compulsory-stars-and-angle-pruning) counts for that index. The equilateral extended rows 261, 264, 271 and 273 have k+h equal to 5, 5, 8 and 8 respectively, so none uses the disputed 114 test.

## Scope

The stored totals are 829,854 and 4,140,618 visits. Rings contributes the completed row 212. Extended contributes the completed rows 191, 261, 263, 264 and 273. A crown or visit limit leaves an incomplete search even when no pending paths were seen. The [terminal continuation](../lemmas/obtuse-three-final.md) is required at 270, 271 and 272. A producer replay tests reproducibility and does not independently establish correctness of all pruning rules or exhaustive coverage beyond the recorded limits.
