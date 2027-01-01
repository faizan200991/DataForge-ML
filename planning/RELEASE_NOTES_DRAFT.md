# DataForge ML v1.0.0 — Educational Release

The first official repository release packages a reproducible tabular ML learning platform, a static benchmark explorer, an inference API and a published Python client.

## Highlights

- Four trained pipelines and 24 original model/dataset benchmark combinations; 111,281 cleaned rows and 36 figures.
- Static Benchmark Studio, hosted Prediction Lab, bounded CSV batch inference and downloadable model artifacts.
- FastAPI/Docker inference, Python SDK and CLI on PyPI (`dataforge-ml-client` 0.3.0), Python and JavaScript examples.
- Individual model cards, original and V2 external phishing evaluation evidence, and reproducible notebooks.
- Archive tampering protections and expanded SDK tests, with thanks to @alessiocapelli9-max for PRs #49 and #50.
- Linux constrained-container smoke report: 13/13 HTTP checks, including a 100-row batch and four concurrent requests. Dependency audit workflow passed at the tested commit; not a full security or load assessment.

## Limitations

Educational research only. The original phishing model's external false-positive rate was 89.45%; the experimental V2 candidate performed worse and is not deployed. Other models have synthetic or historical-data limitations. Scores are not necessarily calibrated. Free hosting may sleep; per-client quotas and production reliability have not been established. Do not submit sensitive inputs or use these predictions for safety or credit decisions.

## Compatibility

The repository release is v1.0.0; the existing model archive remains v0.2.0 and the independently distributed SDK remains v0.3.0. Existing API endpoints and model artifacts are unchanged by this documentation release. See the [model release](https://github.com/faizan200991/DataForge-ML/releases/tag/v0.2.0) and [PyPI](https://pypi.org/project/dataforge-ml-client/).

## Links

[Benchmark Studio](https://faizan200991.github.io/DataForge-ML/) · [Prediction Lab](https://dataforge-ml-1zk4.onrender.com/studio/predict.html) · [REST API](https://dataforge-ml-1zk4.onrender.com/docs) · [Contributor issues](https://github.com/faizan200991/DataForge-ML/issues)
