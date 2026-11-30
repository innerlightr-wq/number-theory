#!/usr/bin/env bash
# Hexagon V3 verification suite.  Exact integer / exact-rational arithmetic throughout.
# No floating-point number decides any inequality; no uncertified continued-fraction
# truncation is used.  Floors come either from exact quadratic-integer arithmetic, from
# certified convergent brackets (certified.py), or from exact power comparisons
# (2^U vs 3^V) at gamma = log_3 2.
set -u
PY="${PY:-python3}"
OUT="$(cd "$(dirname "$0")/../logs" && pwd)"
cd "$(dirname "$0")"
run () {
  echo "=== $1 ==="
  "$PY" -u "$1" > "$OUT/${1%.py}.log" 2>&1
  local rc=$?
  if [ $rc -eq 0 ]; then echo "  OK   -> logs/${1%.py}.log"; else echo "  FAIL (exit $rc) -> logs/${1%.py}.log"; fi
  return 0
}
run repro_indexing.py     # section 4: reproduce the indexing discrepancy (61/75, 10177 vs 1)
run audit_scan.py         # section 4: the published scan re-run in BOTH indexings
run count_levels.py       # section 4: resolve the 12-vs-14 artefact count
run verify_sec7.py        # section 5: Lemmas 7.3-7.5 and Theorem 7.6, both alphabets
run verify_ls.py          # sections 2-3: Lopez-Stoll determinant, coprimality, corrected approximants
run depth_log32.py        # section 4: the depth law at log_3 2, exact
run dichotomy.py          # sections 6-7: lambda, Lambda, Theta, region (20); corrected deviation
run hensel.py             # section 9 issue 6: Hensel-digit complexity to n = 14
run lincomb.py            # section 9 issue 5: truncation lattice combinations
run verify_v3rev.py       # the revision: two-case carry identities, SIGNED determinant,
                          #   non-noble gap, Lambda>=7 exactness
run review_check.py       # the three reviewer counterexamples, reproduced independently
run sign_check2.py        # what governs sgn(Delta_k): p_k/q_k vs BETA, not vs gamma
run oddindex.py           # the general coprimality from Lopez-Stoll via an odd-index CF
run boundary.py           # the noble boundary table from certified constants
run appendixB3.py         # the three numeric reports in Appendix B.3 (depth variant, silver
                          #   limit, the two subsequential limits at [0;(5,1)])
run falsify_gcd.py        # section 5: falsification sweep (slowest; ~minutes)
echo
echo "All logs in $OUT"
