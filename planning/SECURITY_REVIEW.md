# Dependency review — 1 January 2027

Maintainer audit reported 17 entries across Starlette 0.46.2, pytest 8.4.2 and Pillow 13.0.0; duplicate advisory IDs are present. The audit interpreter warning warrants a rerun with the target interpreter explicitly selected. This is not a clean audit.

- Starlette: upgrade FastAPI and Starlette together in a separate environment, then rerun the API and actual-artifact tests. Candidate file is not applied to deployment automatically.
- pytest: development dependency; test the 9.x update, remove test-only libraries from runtime in a later Docker change.
- Pillow: no fix version was reported; verify advisory and seek a patched release, or exclude plotting dependencies from inference runtime and audit the runtime separately. Do not treat this as resolved.
- Preserve frozen model dependencies. Do not change model hashes or use untrusted pickle files.
- Public deployment uses bounded request bodies/batch sizes and Uvicorn concurrency limits. Review runtime resources, privacy, rate limits and dependency audit before declaring a stable release. A successful unit test does not establish production safety.
