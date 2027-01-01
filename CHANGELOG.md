# Changelog

Notable changes to the DataForge ML repository are documented here. Repository releases, the independently packaged Python SDK, and frozen model artifacts have separate version numbers.

## [1.0.0] — 2027-01-01 (Educational release)

### Added
- Four reproducible tabular ML pipelines, dataset adapters, 24 original benchmark combinations and 36 visualizations covering 111,281 cleaned records.
- Static Benchmark Studio with dataset comparison and downloadable benchmark results.
- FastAPI inference service, schema-driven Prediction Lab, bounded CSV and URL batch inference, templates and result exports.
- Docker distribution, verified model installer and public Render deployment instructions.
- Lightweight Python SDK and CLI distributed on PyPI as `dataforge-ml-client` 0.3.0; Python and JavaScript integration examples.
- Model cards, external phishing validation and a fifth notebook for the experimental V2 study.
- Linux runtime dependency audit and constrained-container HTTP smoke checks, with recorded evidence.
- Contributor roadmap, community policies, project guide, screenshots, banner and animated screenshot tour.

### Changed
- Separated serving dependencies from training and visualization packages; tested updated FastAPI and Starlette without replacing the frozen ML artifacts.
- Improved input handling, bounded batch workflows and readiness retry diagnostics.
- Expanded SDK network/error/privacy tests and archive integrity checks (thanks to @alessiocapelli9-max for PRs #49 and #50).
- Consolidated documentation and release guidance for the first official educational release.

### Known limitations
- The deployed phishing model has an 89.45% false-positive rate on the domain-filtered external sample. The experimental V2 candidate performed worse and is not deployed.
- Model scores are not necessarily calibrated. Predictions are for educational use, not security, lending or industrial safety decisions.
- Free hosting can sleep. Authentication, per-client quotas and sustained-load capacity remain future work.
- Python dependency audit results are point-in-time; the development environment retains a documented Pillow advisory. See [security review](planning/SECURITY_REVIEW.md).

### Version compatibility
- Repository software: v1.0.0.
- Frozen model archive: [v0.2.0](https://github.com/faizan200991/DataForge-ML/releases/tag/v0.2.0), unchanged.
- Independent PyPI SDK: [0.3.0](https://pypi.org/project/dataforge-ml-client/), unchanged.

The v1.0.0 tag is the first official educational software release, not a production safety or availability certification.

[1.0.0]: https://github.com/faizan200991/DataForge-ML/releases/tag/v1.0.0
