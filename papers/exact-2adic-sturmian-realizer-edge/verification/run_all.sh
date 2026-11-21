#!/usr/bin/env bash
# Reproduce every exact check of the note.  Standard library only.
# Logs are written to a temporary directory and are not committed.
set -u
cd "$(dirname "$0")"
out="$(mktemp -d)"
status=0
for s in audit spectrum_gap transfer residual conventions gcd_scan above_beta enriched shadows; do
  printf '%-14s ' "$s"
  if timeout 3600 python3 "$s.py" > "$out/$s.log" 2>&1; then
    printf 'exit 0   %s\n' "$(grep -oE '[0-9]+/[0-9]+ exact checks passed' "$out/$s.log" | tail -1)"
  else
    printf 'FAILED (see %s/%s.log)\n' "$out" "$s"; status=1
  fi
done
echo "logs in $out"
exit $status
