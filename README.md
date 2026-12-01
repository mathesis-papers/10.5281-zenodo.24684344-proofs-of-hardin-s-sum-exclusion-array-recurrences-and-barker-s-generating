# Proofs of Hardin's sum-exclusion array recurrences and Barker's generating functions

**Authors:** Haobo Ma, Wenlin Zhang

We prove Hardin's empirical five-column recurrence in OEIS A233152, FORMULA 1 (entry revision 8; original entry December 5, 2013), for every height n >= 3 by a three-class quotient of the legal rows. The resulting quotient gives a(n) = 15*a(n-1) - 18*a(n-2), a(1) = 48, a(2) = 648, and proves Barker's empirical generating function in FORMULA 2 (October 8, 2018). The same transfer argument proves all seven column recurrences and all seven row-order claims in OEIS A233155, including orders 7, 9, and 27 for heights five, six, and seven. The corresponding rational generating functions give their minimal eventual orders.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24684345](https://doi.org/10.5281/zenodo.24684345)
- Concept DOI: [https://doi.org/10.5281/zenodo.24684344](https://doi.org/10.5281/zenodo.24684344)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hardin233152-five-column-sum-exclusion](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hardin233152-five-column-sum-exclusion?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Proofs of Hardin's sum-exclusion array recurrences and Barker's generating functions. Mathesis, version 2. https://doi.org/10.5281/zenodo.24684345

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c756180f856821b32ddcd5bd4ece12abe20eb600/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA233152Column.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c756180f856821b32ddcd5bd4ece12abe20eb600/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA233152Column.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c756180f856821b32ddcd5bd4ece12abe20eb600/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA233152Column.lean) | No public receipt |
| Lemma (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c756180f856821b32ddcd5bd4ece12abe20eb600/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA233152Column.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c756180f856821b32ddcd5bd4ece12abe20eb600/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA233152Column.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c756180f856821b32ddcd5bd4ece12abe20eb600/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA233152Column.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
