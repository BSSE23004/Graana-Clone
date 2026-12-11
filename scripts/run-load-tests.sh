#!/usr/bin/env bash
set -euo pipefail

project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_root"

if [[ -z "${JMETER_BIN:-}" ]]; then
  if [[ -x /home/ibrahim/Git/apache-jmeter-5.6.3/bin/jmeter ]]; then
    JMETER_BIN=/home/ibrahim/Git/apache-jmeter-5.6.3/bin/jmeter
  else
    JMETER_BIN="$(command -v jmeter || true)"
  fi
fi

if [[ -z "$JMETER_BIN" || ! -x "$JMETER_BIN" ]]; then
  echo "Set JMETER_BIN to an executable Apache JMeter 5.6+ binary." >&2
  exit 1
fi

version_output="$($JMETER_BIN --version 2>&1 | tail -n 4)"
if ! grep -Eq '5\.[6-9]|[6-9]\.' <<<"$version_output"; then
  echo "Apache JMeter 5.6 or newer is required. Detected: $version_output" >&2
  exit 1
fi

mkdir -p evidence/jmeter
python3 generate-jmx.py

for users in 5 10 20; do
  echo "Starting ${users}-user, 150-second run at $(date -Is)."
  "$JMETER_BIN" -n \
    -t "test-plan-run${users}.jmx" \
    -l "evidence/jmeter/run${users}.csv" \
    -j "evidence/jmeter/run${users}.log" \
    -Jjmeter.save.saveservice.output_format=csv \
    -Jjmeter.save.saveservice.print_field_names=true
  if [[ "$users" != 20 ]]; then
    echo "Waiting 60 seconds before the next run."
    sleep 60
  fi
done
