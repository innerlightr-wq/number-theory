# Version 3 — submitted manuscript

**Irrationality Exponents and Transcendence of the 3x+1 Conjugacy Map on Sturmian Words**  
Elias De Jesús · November 2026

## Publication record

| Record | Identifier | Status |
|---|---|---|
| Zenodo | [10.5281/zenodo.24696048](https://doi.org/10.5281/zenodo.24696048) | Deposited manuscript |
| Hexagon | [hexagon:2611.00108](https://hexagonmath.org/2611.00108) | Version 3 submitted; awaiting moderator approval as of 30 November 2026 |

The Hexagon link points to the record rather than an assumed public v3 URL.

## Submission file

[`submission/hexagon_v3.tex`](submission/hexagon_v3.tex) is the exact standalone source
supplied for submission. It includes all 37 bibliography entries and requires only standard
TeX Live packages. The PDF is available through the [Zenodo record](https://doi.org/10.5281/zenodo.24696048).

- Source size: **160,034 bytes**.
- Source SHA-256: `4cbc7c79f70b8040703ec5a519b6955078f9c6c6009e29c72446a6b122722663`.

Build from the submission directory, without running BibTeX:

```sh
pdflatex -halt-on-error -file-line-error hexagon_v3.tex
pdflatex -halt-on-error -file-line-error hexagon_v3.tex
pdflatex -halt-on-error -file-line-error hexagon_v3.tex
```

The retained `\bibliographystyle{amsplain}` command preserves the AMS bibliography-label
format; the bibliography itself is embedded and no external `.bib`, `.bbl`, or `.bst`
file is needed by these commands.

## Changes in this version

Version 3 incorporates the irrationality-exponent classification for characteristic Sturmian
conjugacy values, including the bounded-partial-quotient dichotomy, two-sided bounds, and
exactness in specified regions. It strengthens the single-place transcendence corollaries,
derives coprimality and height control from López–Stoll's identities, and corrects proof
details and attribution. The former claim about combinations of consecutive Hensel
truncations is withdrawn. Computational material and the precise Lean coverage inventory
are collected in appendices.

## Scope of this repository update

This directory contains the submitted source and its publication record. The manuscript
source has not been changed to add the DOI. Earlier paper, verification, and Lean files
remain in the parent directory; the additional audit files, verification scripts, and Lean
commits on the author's local `research/hexagon-v3` branch are not included here. This
publication update does not represent a merge of that local branch.

## How to cite

De Jesús, Elias. (2026). *Irrationality Exponents and Transcendence of the 3x+1 Conjugacy Map
on Sturmian Words*. Zenodo. https://doi.org/10.5281/zenodo.24696048

```bibtex
@misc{dejesus2026sturmian_exponents,
  author    = {De Jes{\'u}s, Elias},
  title     = {Irrationality Exponents and Transcendence of the
               {$3x+1$} Conjugacy Map on {Sturmian} Words},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24696048},
  url       = {https://doi.org/10.5281/zenodo.24696048}
}
```
