# number-theory

General number-theory work by Elias De Jesús — results whose interest is not specific to the
3x+1 problem. One self-contained folder per deposited paper, plus a small tested library of
exact-arithmetic primitives.

Collatz-specific work lives in its own repositories:
[eoc-divergence](https://github.com/innerlightr-wq/eoc-divergence),
[eoc-lean-verification](https://github.com/innerlightr-wq/eoc-lean-verification),
[periodicity-conjecture-bridge](https://github.com/innerlightr-wq/periodicity-conjecture-bridge).

## Index

| Title | DOI | Code | Scope | Status |
|---|---|---|---|---|
| Exact 2-Adic Irrationality Exponents and the Critical Sturmian Realizer Edge of the 3x + 1 Map | [10.5281/zenodo.24426774](https://doi.org/10.5281/zenodo.24426774) (version) | [`papers/exact-2adic-sturmian-realizer-edge`](papers/exact-2adic-sturmian-realizer-edge) | exact 2-adic irrationality exponents; Sturmian realizer edge; synthesis | deposited 2026-11-21 |
| Irrationality Exponents and Transcendence of the 3x+1 Conjugacy Map on Sturmian Words | [10.5281/zenodo.24696048](https://doi.org/10.5281/zenodo.24696048) | [`papers/sturmian-transcendence`](papers/sturmian-transcendence) | 2-adic irrationality exponents; Sturmian words; transcendence | Zenodo deposit; [Hexagon 2611.00108](https://hexagonmath.org/2611.00108) v3 awaiting moderator approval (2026-11-30) |
| The 3x+1 conjugacy map sends every Sturmian word to an irrational 2-adic integer | [10.5281/zenodo.23108370](https://doi.org/10.5281/zenodo.23108370) (version; concept [22920055](https://doi.org/10.5281/zenodo.22920055)) | with the deposit; primitives in [`lib/`](lib) | 2-adic irrationality; Sturmian words | deposited 2026-10-02 |
| A δ²–L³ Sensitivity Law for Finite-Window Weil Positivity, with a Function-Field Control of the Connes–van Suijlekom Pipeline | [10.5281/zenodo.23195177](https://doi.org/10.5281/zenodo.23195177) (version) | [github.com/innerlightr-wq/weil-window-control](https://github.com/innerlightr-wq/weil-window-control) | Weil positivity on finite windows; function-field control | deposited 2026-10-06 |
| Riemann Hypothesis: The Weil Enforcer in Audit Coordinates | [10.5281/zenodo.21115524](https://doi.org/10.5281/zenodo.21115524) (version) | — | Weil positivity, audit coordinates | deposited 2026-07-01 |
| The Partition Potential and the Laguerre Tower: An Exact Derivative–Response Witness | [10.5281/zenodo.21108392](https://doi.org/10.5281/zenodo.21108392) (version) | — | Laguerre tower; derivative-response witness | deposited 2026-07-01 |

Publication details are recorded in each paper's folder. The latest Sturmian manuscript is
[Version 3](papers/sturmian-transcendence/v3/README.md); its submitted single-file TeX source,
the compiled PDF, the verification suite and the Lean module are all included there. The
Hexagon status above is recorded as of 30 November 2026.

> **Row 1 is a synthesis, not a replacement.** *Exact 2-Adic Irrationality Exponents and the
> Critical Sturmian Realizer Edge* consolidates the Sturmian–Mahler, transcendence,
> Christoffel-depth and two-block lines into one record: it makes the exact rational
> approximation exponent explicit, proves a sharp gap in its values, and identifies the Collatz
> realizer edge with the critical Sturmian slope by an exact identity. It does **not** reprove
> the underlying theorems, and where recent work of other authors is stronger — Allikvere on
> all-Sturmian transcendence, Houze and Weaver on effective positive-integer approximation,
> Bondurant-David on rotation codings — it says so and uses theirs. It is deposited as a
> supplement to [10.5281/zenodo.22917246](https://doi.org/10.5281/zenodo.22917246)
> (*The Sturmian–Mahler Edge of the Accelerated Collatz Realizer Problem*), which is not in
> this repository; its folder here links to that record and to the other deposited papers it
> builds on.

> **Note on rows 3 and 4.** *A δ²–L³ Sensitivity Law…* (23195177) and *Riemann Hypothesis:
> The Weil Enforcer in Audit Coordinates* (21115524) are **two versions of a single Zenodo
> record**, concept DOI [10.5281/zenodo.21109955](https://doi.org/10.5281/zenodo.21109955),
> which has eight versions and now resolves to the δ²–L³ paper. The version DOIs above are
> stable and resolve to the stated titles; the concept DOI does **not** resolve to the Weil
> Enforcer. Cite the version DOI for either.

## Rules

- Only material **already published on Zenodo** goes here. Work in progress stays out.
- **One self-contained folder per paper**, under `papers/`, holding the deposited source and
  PDF, its verification scripts, and its own credit section.
- **Each folder keeps its own credit section.** Attribution is per paper, not repository-wide.
- The shared library in `lib/` holds only primitives that more than one paper uses, with tests
  that reproduce published values.

## Layout

```
lib/        exact-arithmetic primitives (ntlib) + tests
papers/     one folder per deposited paper
```

## Reproduction

Python 3.9+, standard library only. No third-party packages, no network access.

```
python3 lib/tests/test_ntlib.py          # 23 library tests                     <1 s
cd papers/sturmian-transcendence/verification && python3 rev_main.py   # Appendix B   7 s
```

These commands run the existing library and earlier Sturmian verification suite. The
Version 3 suite is separate:

```
cd papers/sturmian-transcendence/v3/verification && PY=python3 ./run_all.sh   # 16 scripts
```

See the [Version 3 record](papers/sturmian-transcendence/v3/README.md) for the full inventory
of submitted and supporting files.

## License

Dual-licensed.

- **Code** — **MIT**, see [`LICENSE`](LICENSE). Covers `lib/` and all `verification/` scripts.
- **Papers and documentation** — **CC BY 4.0**, see
  [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0). Covers `papers/*/paper/`, every `README.md`, and
  the ingredient tables and checklists.

CC BY 4.0 requires attribution: if you use a paper, its figures or its data, please cite that
paper by its DOI.

## How to cite

Cite the individual paper by its DOI. For the repository as a whole see
[`CITATION.cff`](CITATION.cff).
