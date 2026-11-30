# Hexagon upload package

**Two equivalent options; `hexagon_v3.tex` is the simpler one.**

| upload | what it is |
|---|---|
| `hexagon_v3.tex` | **single self-contained file.** Bibliography embedded verbatim from the verified `.bbl`; compiles with `pdflatex` alone, no BibTeX, no companion files |
| `hexagon_v3_source.zip` | the two-file form: `main_v3.tex` + `refs.bib` + `main_v3.bbl` |

`hexagon_v3.tex` retains `\bibliographystyle{amsplain}`. That is **not** a BibTeX dependency:
amsart reads it to choose the bibliography label format, and dropping it silently reverts all 37
labels from the AMS `N.` form to the bracketed `[N]` form. It only writes `\bibstyle` into the
`.aux`, which nothing reads unless BibTeX is run, and `amsplain.bst` is never opened at compile
time (confirmed: `pdflatex -recorder` records no `.bst` input).

`hexagon_v3_source.zip` is the **complete upload package**. The `.tex` file alone will not
compile: it needs `refs.bib` (or the bundled `main_v3.bbl`) in the same directory.

Archive contents, all at the archive root:

| file | role |
|---|---|
| `main_v3.tex` | the main and only TeX source (no `\input`, no `\include`, no figures) |
| `refs.bib` | bibliography database for `bibtex` |
| `main_v3.bbl` | pre-generated bibliography, so a single `pdflatex` run suffices if the host does not run `bibtex` |

Build: `pdflatex main_v3` → `bibtex main_v3` → `pdflatex main_v3` → `pdflatex main_v3`.
Bibliography style `amsplain` (ships with AMS classes). Expected output: 37 pages.

Every class, package and style the document loads is standard TeX Live: `amsart`, `amsmath`,
`amssymb`, `amsthm`, `mathtools`, `geometry`, `xcolor`, `booktabs`, `microtype`, `hyperref`,
`url`, `fontenc`, `inputenc`, and `amsplain.bst`. No project-specific `.sty`, `.cls` or `.bst`
is required, and the build touches no file outside the archive and the standard TeX tree
(verified with `pdflatex -recorder`: 146 inputs, 0 outside).

Excluded from the archive, per Hexagon's guidance that code is not part of the submission:
the Lean development, verification scripts and logs, research notes and audit reports, earlier
manuscript versions, the compiled PDF, and all temporary TeX files. The manuscript's external
links to the Lean development are retained in the text and bibliography.
