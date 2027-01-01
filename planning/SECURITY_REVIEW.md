# Security and reliability review — 1 January 2027

## Evidence

- Initial local audit reported 17 vulnerability entries (including repeated IDs) across Starlette, pytest and Pillow. Updated web-framework and test dependencies passed compatibility tests with the frozen ML models unchanged. The remaining development advisory is discussed below.
- The separate Windows inference runtime excluded visualization/testing dependencies and reported no known vulnerabilities. The [Linux workflow](https://github.com/faizan200991/DataForge-ML/actions/runs/53082041833) completed successfully at commit `15e4983`. Its [audit report](../validation/runtime/audit.json), supplied by the maintainer, lists 37 installed Python packages with no reported vulnerabilities and no fixes. Pillow, Matplotlib, Seaborn and pytest were absent from the audited serving image.
- The [HTTP report](../validation/runtime/http.json) records 13/13 passing checks with a 512 MB memory limit and one CPU, including a 100-row batch, four concurrent requests and invalid input rejection. A bounded readiness retry recovered from an initial connection reset.
- Two contributed PRs improved SDK error handling tests and archive checks. Maintainer integration tests verified 22 installed release files, 31 passing core tests, 13 passing SDK tests and all four inference pipelines.

The dependency audit covers installed Python packages at a particular commit and date. It is not an OS image scan, load test, penetration test or certification. The currently deployed hosting environment is not independently scanned by this workflow.

## Safeguards and gaps

The API validates schema and numeric inputs, limits JSON request bodies to 256 KiB and batches to 100 rows, and accepts HTTP(S) URL inputs for lexical parsing without visiting submitted sites. Docker uses a non-root user, one-thread numerical library settings and Uvicorn's configured concurrency limit of 16. Model installation verifies published hashes and archive structure.

The public demo has no verified per-client quotas, authentication, sustained-load capacity, request-body deadline or abuse monitoring. A concurrency cap is not rate limiting. Do not send sensitive records, tokens or private URLs. Provider logs and configuration have not been independently audited. Keep rate limiting, privacy-safe metrics, request deadlines and capacity testing in the backlog; restrict access or self-host if necessary. No SLA is offered.

The development/training environment retains the previously reported Pillow advisory CVE-2026-137940. A fixed distribution was unavailable from the maintainer's package index during review. Keep that environment separate from serving and reassess before processing untrusted images. Preserve compatible ML dependencies and never load untrusted pickle/joblib files.

## Release decision

The evidence supports a scoped educational software release after final documentation review, CI and exact-commit tagging. It does not establish production readiness or model safety. The failed external phishing V2 experiment is documented and not deployed. See [SECURITY.md](../SECURITY.md) for private vulnerability reporting.
