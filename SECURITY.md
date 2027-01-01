# Security Policy

DataForge ML is a volunteer-maintained educational research and software project, not a production security service. This policy explains how to report software vulnerabilities and the limitations of the hosted demonstration.

## Supported versions

Security reports are welcome for the following components. Maintenance is best effort; there is no guaranteed patch schedule or SLA.

| Component | Version / branch | Maintenance scope |
|---|---|---|
| Repository software | v1.0.0 and current `main` | Current educational release and development |
| Python client | `dataforge-ml-client` 0.3.0 | Current published SDK |
| Model archive | v0.2.0 | Pinned artifact integrity; not a guarantee of prediction accuracy |
| Older previews and experimental candidates | Earlier versions / phishing V2 | No routine backports; experimental V2 is not deployed |

## Report a vulnerability privately

Use [GitHub Security Advisories](https://github.com/faizan200991/DataForge-ML/security/advisories) and select **Report a vulnerability** if private reporting is enabled. If the button is unavailable, contact the [maintainer](https://github.com/faizan200991) through an available private channel, or request a private contact without sharing technical details publicly.

Please include the affected component and version or commit, a description and impact, a minimal reproducible example using synthetic inputs on your own local instance, and relevant redacted logs. Suggested fixes are welcome. Do not post credentials, personal data or exploit details in a public issue, discussion or pull request. Coordinate disclosure with maintainers.

Do not scan, stress-test or exploit the hosted public demo. Reproduce issues locally or obtain explicit authorization for any other testing. This project does not offer a bug bounty or guarantee a response within a fixed time.

## Runtime safeguards and known limitations

- The inference runtime is separated from training/plotting dependencies. The Linux Python dependency audit at commit `15e4983` reported zero known vulnerabilities in 37 packages on 1 January 2027; see the [audit evidence](validation/runtime/audit.json) and [review](planning/SECURITY_REVIEW.md). This is a point-in-time dependency audit, not an OS scan, penetration test or guarantee of safety.
- The API limits request bodies to 256 KiB and batches to 100 rows, validates inputs and uses a configured concurrency cap. The public demo lacks established per-client quotas, authentication and sustained-load guarantees.
- The development environment has a previously reported Pillow advisory (CVE-2026-137940); a fixed distribution was unavailable in the maintainer's package index at review. Pillow is absent from the audited serving runtime. Reassess before processing untrusted images.
- Only load trusted joblib/pickle artifacts. Use the pinned installer and verify published checksums; hashes alone do not make untrusted publishers safe.
- URL features are extracted from strings without visiting the submitted sites. Never submit private URLs, tokens, real credit records or other sensitive inputs to the hosted demo.

## Model reliability is not software security

The original phishing model has a high external false-positive rate and the experimental V2 candidate is not deployed. Neither is a URL safety detector. Credit and maintenance predictions must not be used for real lending or safety decisions. See the [model cards](model-cards/README.md) and [validation evidence](validation/README.md).

Report ordinary bugs and model-quality issues through [GitHub Issues](https://github.com/faizan200991/DataForge-ML/issues), using safe synthetic examples. For security-sensitive findings, use the private process above.
