# Hardin's sum-exclusion array recurrences and Barker's generating functions

The note proves the empirical five-column recurrence in OEIS A233152,
FORMULA 1 (revision 8), and Colin Barker's empirical generating function in
FORMULA 2. Its appendix proves the explicit companion recurrences in OEIS
A233155 for columns 1–7 and rows 1–7, using the explicit coefficients in
A233158–A233160 for the last three heights. All fourteen recurrence orders
are minimal, including orders 7, 9 and 27 for heights 5, 6 and 7.
The note also proves Barker's companion generating functions in A233153,
A233154, A233156 and A233157, the six listed power-sequence identities, and
the same five-column recurrence with any prescribed legal first row.

## Read and rebuild

- `note.pdf`: readable statement, complete transfer proof, and coverage table.
- `note.tex`: the only main LaTeX source; its bibliography is self-contained.
- `verify.py`: exact integer and rational polynomial checks; requires Python 3.9 or later and no packages.
- `certificate.json`: row partition, all 48 successor-count triples, and the
  vectors proving the 14 recurrence certificates, their rational generating
  functions, and the polynomial gcds establishing minimality.
- `verification.json`: expected checker output.
- `metadata.json`: bibliographic and mathematical coverage metadata.
- `manifest.json` in the source archive: exact member sizes and SHA256 hashes.

Build with Tectonic 0.17.0:

```sh
tectonic --untrusted note.tex
```

Alternatively use `pdflatex note.tex` twice. No BibTeX step is needed because
the references use `thebibliography` directly.

Recompute the checks and compare their output:

```sh
python3 verify.py > verification-recomputed.json
diff -u verification.json verification-recomputed.json
python3 verify.py --certificate certificate-recomputed.json > /dev/null
diff -u certificate.json certificate-recomputed.json
```

All transfer operations use exact integers; polynomial gcds use exact rational
arithmetic. The checker enumerates all 243 possible
five-entry rows and all 2,304 ordered pairs of legal rows. It checks the
three-class quotient, fourteen finite vector identities for the companion
formulas, direct cell counts for five small rectangles, and agreement of
the five-column transfer and recurrence for heights 1–210, including all
48 prescribed first rows. It also checks
the 16 terms displayed in OEIS A233152. An optional
`--reference-bfile PATH` compares all 210 terms against the OEIS b-file.

## Mathematical and formal scope

The paper proves the transfer reduction, generating function, closed form,
and minimal recurrence order by written arguments. The finite row and column
identities are supplied as recomputable certificates. The pinned Lean
declaration `HardinA233152Column.result` states the five-column recurrence
for each natural index n+3. Its `finite_certificate` supplies the class sizes,
successor counts and Q^3*1 = 15*Q^2*1 - 18*Q*1. The shared declaration
`HardinA233155RowTransfer.count_transfer` supplies the width-generic
quotient-to-array counting identity for heights n+2. The generating functions,
closed form, prescribed-first-row counts, fourteen companion recurrences and
their minimality have the written-proof and finite-check scopes stated in the note.

- Primary sequence: https://oeis.org/A233152
- Companion table: https://oeis.org/A233155
- Formal recurrence: https://github.com/the-omega-institute/trureturing/blob/c756180f856821b32ddcd5bd4ece12abe20eb600/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA233152Column.lean
- Literal counting bridge: https://github.com/the-omega-institute/trureturing/blob/c756180f856821b32ddcd5bd4ece12abe20eb600/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA233155RowTransfer.lean

Haobo Ma (ChronoAI Pte Ltd, Singapore), followed by Wenlin Zhang
(National University of Singapore; ChronoAI Pte Ltd, Singapore).
License: CC BY 4.0 (`cc-by-4.0`).
