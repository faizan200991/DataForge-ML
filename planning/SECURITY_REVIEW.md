# Security and reliability review — 1 January 2027

## Evidence

- Initial local audit reported 17 entries (including repeated IDs) across Starlette, pytest and Pillow. The upgraded Windows release-candidate environment passed 22 core tests and all four model smoke checks; only Pillow remained in that audit.
- The separate Windows inference runtime excluded plotting/testing dependencies and reported no known vulnerabilities. The audited Linux image also excluded Pillow, Matplotlib, Seaborn and pytest and the [Linux workflow](https://github.com/faizan200991/DataForge-ML/actions/runs/53082041833) completed successfully at commit `15e4983`. The raw Linux audit JSON is not included in this update and should be retained after review. This is a Python dependency audit, not an OS image scan or a security certification.
- The [HTTP report](../validation/runtime/http.json) records 13/13 passing checks, including four concurrent requests, invalid input rejection and a 100-row batch at 512 MB / one CPU. Startup succeeded after one initial connection reset. No public load or penetration test was performed.
- Two contributed PRs added SDK error handling tests and archive checks. The maintainer's isolated integration test passed 31 core tests and verified installation of 22 published files.

## Existing safeguards and gaps

The API caps POST bodies at 256 KiB before JSON parsing, accepts batches of at most 100, validates schema and numeric values, and restricts URL input to HTTP(S). URL processing is lexical; it does not visit the submitted address. Docker uses a non-root user, one-thread numerical library settings and Uvicorn's configured concurrency limit of 16. Model installation checks published hashes and archive structure. These controls reduce risk but do not ensure availability, prevent all abuse or make pickle artifacts safe from untrusted publishers.

The public demo has no verified per-client quotas, authentication, sustained-load capacity, request-body deadline or abuse monitoring. A concurrency cap is not rate limiting. Do not send sensitive records, tokens, or private URLs. Provider logs and hosting configuration have not been independently audited. Maintain the existing backlog for rate limits, privacy-safe metrics, request deadlines and controlled capacity testing; restrict access or self-host if demand exceeds demo capacity. Do not advertise a production service or SLA.

The development/training environment retains the Pillow advisory CVE-2026-137940 as reported in the local audit; a fixed distribution was unavailable in the maintainer's package index. Keep it separate from serving and reassess before processing untrusted images. Preserve the frozen ML versions and verify hashes before using the models.

## Release decision

The evidence supports a scoped educational software release after the final repository tests, audit artifact review, README review and exact-commit tagging. It does not support a production readiness or model safety claim. The failed external phishing V2 experiment is documented and not promoted.
