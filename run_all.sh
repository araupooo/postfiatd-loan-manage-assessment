#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c evidence/SHA256SUMS
python3 harness/loanmanage.py | tee evidence/harness.log
grep -q '^harness=PASS$' evidence/harness.log
sha256sum report.md README.md harness/loanmanage.py evidence/harness.log evidence/transcript.txt > evidence/SHA256SUMS
sha256sum -c evidence/SHA256SUMS
