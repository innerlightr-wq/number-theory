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

## What is in this directory

The manuscript source has not been changed to add the DOI. The Version 3 research branch has
now been merged, so the supporting material is here as well.

| Path | Contents |
|---|---|
| [`submission/hexagon_v3.tex`](submission/hexagon_v3.tex) | the exact submitted standalone source, bibliography embedded |
| [`submission/hexagon_v3.pdf`](submission/hexagon_v3.pdf) | the 37-page PDF compiled from that source alone |
| [`submission/hexagon_v3_source.zip`](submission/hexagon_v3_source.zip) | the equivalent two-file upload: `main_v3.tex` + `refs.bib` + `main_v3.bbl` |
| [`submission/README.md`](submission/README.md) | which of the two uploads to use, and why `\bibliographystyle` is retained |
| [`paper/`](paper/) | source of record: [`main_v3.tex`](paper/main_v3.tex), [`refs.bib`](paper/refs.bib), [`hexagon_v3.pdf`](paper/hexagon_v3.pdf) |
| [`verification/`](verification/) | 16 exact-arithmetic scripts driven by [`run_all.sh`](verification/run_all.sh), plus the shared certified-bracket module `certified.py`; see [`verification/README.md`](verification/README.md) |
| [`logs/`](logs/) | the recorded output of every script |
| [`lean/`](lean/) | [`Coprime.lean`](lean/Coprime.lean) as submitted to the development, and its [axiom audit](lean/AXIOM_AUDIT_Coprime.txt) |
| [`RESEARCH_REPORT.md`](RESEARCH_REPORT.md) | the full investigation, with proofs, counterexamples and open obstacles |
| [`ATTRIBUTION_AUDIT.md`](ATTRIBUTION_AUDIT.md) | primary-source locator and provenance for every main statement |
| [`ERRATA_V3.md`](ERRATA_V3.md) | every mathematical and computational correction made in this version |
| [`LEAN_AUDIT_V3.md`](LEAN_AUDIT_V3.md) | the formalization's coverage, result by result |
| [`VERSION_HISTORY.md`](VERSION_HISTORY.md) | the version statement as submitted |

The earlier `paper/`, `verification/` and `lean/` directories in the parent folder are
retained unchanged as the earlier snapshot.

### Reproducing the verification

```sh
cd verification && PY=python3 ./run_all.sh      # standard library only; logs land in ../logs
```

Exact integer or exact-rational arithmetic throughout; no floating-point number decides any
inequality. Floors are certified three ways — exact quadratic integers, certified convergent
brackets, and exact power comparisons at the resonance slope.

### Formalization

[`lean/Coprime.lean`](lean/Coprime.lean) is the module added for this version: seven proved
declarations, **no new axiom and no `sorry`**, all depending only on Lean's three standard
axioms (`propext`, `Classical.choice`, `Quot.sound`) — see
[`lean/AXIOM_AUDIT_Coprime.txt`](lean/AXIOM_AUDIT_Coprime.txt). It lives in the development at
[`papers/sturmian-transcendence/lean/Sturmian/Coprime.lean`](../lean/Sturmian/Coprime.lean).
The development still has exactly one axiom, Ridout's theorem. **The manuscript is not
formally verified as a whole**, and Appendix C states the coverage result by result; see
[`LEAN_AUDIT_V3.md`](LEAN_AUDIT_V3.md).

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
