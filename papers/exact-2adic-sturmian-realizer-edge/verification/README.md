# Verification scripts

`bash run_all.sh` runs all nine. Standard library only — no third-party packages. All arithmetic
is exact (`int`, `fractions.Fraction`, `decimal.Decimal` with the precision pinned); no
floating-point comparison decides any check. Expected output:

```
audit          exit 0   344/344 exact checks passed
spectrum_gap   exit 0   708593/708593 exact checks passed
transfer       exit 0   24/24 exact checks passed
residual       exit 0   612/612 exact checks passed
conventions    exit 0   20/20 exact checks passed
gcd_scan       exit 0
above_beta     exit 0
enriched       exit 0
shadows        exit 0   57/57 exact checks passed
```

The last four print diagnostic tables rather than check counts: `gcd_scan` the evidence for
hypothesis (H) and the `gcd = 10177` obstruction, `above_beta` the region in which two named
inputs would settle the exponent above `log₃2`, `enriched` the failed denser-family repair, and
`shadows` both a check count and the Bondurant-David sanity table.

Each script carries its own docstring stating exactly what it verifies and, where relevant, what
it does **not**: `spectrum_gap.py` is a finite consistency check of a gap that is proved
analytically in the note, and the rotation-coding table in `shadows.py` is a sanity check at
small cap, not a proof of `Dio ≥ φ`.

Runtime: a few minutes in total; `spectrum_gap.py` and `gcd_scan.py` dominate.
