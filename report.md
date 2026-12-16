# Postfiatd LoanManage Safety Assessment

Pinned upstream: postfiatorg/postfiatd `0085a1ff885d6a446369cf73a4430f75af22be55`. All file:line citations verified in a local checkout of that commit.

## Source inventory
- `src/xrpld/app/tx/detail/LoanManage.cpp` L22-L42 preflight: zero LoanID temINVALID; Default/Impair/Unimpair flags mutually exclusive temINVALID_FLAG.
- LoanManage.cpp L44-L116 preclaim: loan missing tecNO_ENTRY; defaulted loan immutable tecNO_PERMISSION; no double-impair; no unimpair of unimpaired; fully-paid immutable; default before due date + grace tecTOO_SOON; broker missing tecINTERNAL; only broker owner tecNO_PERMISSION.

## Findings
- F1 (medium): default is terminal and time-gated (due date + grace must expire).
- F2 (low): impairment state machine forbids no-op transitions.
- F3 (low): only broker owner manages; borrower cannot self-impair/default.
- F4 (info): fully-paid loans immutable.

## Claim-to-evidence index
- Preflight flags: [source-derived] LoanManage.cpp#L22-L42; cases zero-loan-id, two-flags, one-flag-ok.
- State machine: [source-derived] LoanManage.cpp#L59-L89; cases default-terminal, impair-twice, unimpair-unimpaired, fully-paid, impair-ok, unimpair-ok.
- Default timing: [source-derived] LoanManage.cpp#L90-L99; cases default-too-soon, default-after-grace.
- Owner gate: [source-derived] LoanManage.cpp#L101-L115; case not-broker-owner.
- Account deletion interaction: [source-derived] gone loan tecNO_ENTRY LoanManage.cpp#L52-L57; case account-deletion-loan-gone. [unsupported] live deleted-loan state.
- Resource exhaustion: [modelled] fee-bounded manage count; cases resource-exhaustion-1000-manages, resource-exhaustion-fee-bound. [unsupported] live load test.
- Manifest integrity: [modelled] cases manifest-report.md, manifest-README.md, manifest-tamper-detected with full SHA-256 digests.

## Reproduction
`bash run_all.sh` verifies `evidence/SHA256SUMS` before regeneration, runs `harness/loanmanage.py`, prints `harness=PASS`, regenerates and re-verifies the manifest. CI runs the same plus a tamper-abort job.
