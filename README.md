<p align="center">
  <img src="assets/banner.png" alt="DataForge ML — From raw data to deployable intelligence" width="960">
</p>

<h1 align="center">DataForge ML</h1>
<p align="center"><strong>Analyze data. Benchmark models. Serve predictions. Integrate anywhere.</strong></p>
<p align="center">
  <a href="https://pypi.org/project/dataforge-ml-client/"><img src="https://img.shields.io/pypi/v/dataforge-ml-client?label=PyPI" alt="PyPI version"></a>
  <a href="https://github.com/faizan200991/DataForge-ML/actions/workflows/ci.yml"><img src="https://github.com/faizan200991/DataForge-ML/actions/workflows/ci.yml/badge.svg" alt="Python CI"></a>
  <a href="https://github.com/faizan200991/DataForge-ML/actions/workflows/sdk-ci.yml"><img src="https://github.com/faizan200991/DataForge-ML/actions/workflows/sdk-ci.yml/badge.svg" alt="SDK checks"></a>
  <a href="https://github.com/faizan200991/DataForge-ML/actions/workflows/runtime-audit.yml"><img src="https://github.com/faizan200991/DataForge-ML/actions/workflows/runtime-audit.yml/badge.svg" alt="Linux runtime audit"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-22a06b" alt="MIT license"></a>
  <a href="https://github.com/faizan200991/DataForge-ML/stargazers"><img src="https://img.shields.io/github/stars/faizan200991/DataForge-ML" alt="GitHub stars"></a>
  <a href="https://github.com/faizan200991/DataForge-ML/forks"><img src="https://img.shields.io/github/forks/faizan200991/DataForge-ML" alt="GitHub forks"></a>
  <a href="https://github.com/faizan200991/DataForge-ML/issues"><img src="https://img.shields.io/github/issues/faizan200991/DataForge-ML" alt="Open issues"></a>
  <img src="https://img.shields.io/badge/status-educational%20project-e5a33f" alt="Educational project">
</p>
<p align="center">
  <a href="https://faizan200991.github.io/DataForge-ML/"><strong>Benchmark Studio</strong></a> ·
  <a href="https://dataforge-ml-1zk4.onrender.com/studio/predict.html"><strong>Live Prediction Lab</strong></a> ·
  <a href="https://dataforge-ml-1zk4.onrender.com/docs"><strong>REST API</strong></a> ·
  <a href="https://pypi.org/project/dataforge-ml-client/"><strong>PyPI</strong></a> ·
  <a href="https://github.com/faizan200991/DataForge-ML/releases/tag/v0.2.0"><strong>Download Models</strong></a>
</p>

DataForge ML is an open-source educational toolkit for exploring tabular machine learning, comparing models and integrating hosted inference. The browser dashboard works independently of the API; the Python SDK can call a hosted or self-hosted server.

<p align="center"><strong>111,281 cleaned rows &nbsp;·&nbsp; 24 benchmark combinations &nbsp;·&nbsp; 36 figures &nbsp;·&nbsp; 4 trained pipelines</strong></p>

<p align="center"><a href="#gallery">Gallery</a> · <a href="#quick-start">Quick start</a> · <a href="#benchmark-results">Benchmarks</a> · <a href="#reproduce-and-self-host">Reproduce</a> · <a href="#contribute">Contribute</a></p>

> [!IMPORTANT]
> Educational research only. The phishing model is not a URL safety detector; credit and maintenance predictions must not be used for lending or safety decisions. Use synthetic inputs only. The free Render service can sleep when idle; the static dashboard and images remain available.

## Gallery

<table width="100%">
  <tr>
    <td width="50%" align="center"><strong>Benchmark Studio</strong><br><a href="assets/screenshots/benchmark-overview.png"><img src="assets/gallery/benchmark-overview.png" width="440" alt="Benchmark Studio overview"></a></td>
    <td width="50%" align="center"><strong>Maintenance benchmark</strong><br><a href="assets/screenshots/maintenance-benchmark.png"><img src="assets/gallery/maintenance-benchmark.png" width="440" alt="Maintenance dataset benchmark"></a></td>
  </tr>
  <tr>
    <td width="50%" align="center"><strong>Purchase-intention prediction</strong><br><a href="assets/screenshots/prediction-shoppers.png"><img src="assets/gallery/prediction-shoppers.png" width="440" alt="Earlier local shoppers prediction"></a></td>
    <td width="50%" align="center"><strong>Machine-failure prediction</strong><br><a href="assets/screenshots/prediction-maintenance.png"><img src="assets/gallery/prediction-maintenance.png" width="440" alt="Earlier local maintenance prediction"></a></td>
  </tr>
</table>

Images show actual benchmark exports and earlier local inference examples. Click to view the original. [Animated screenshot tour](assets/demo-tour.gif) · [Live Prediction Lab](https://dataforge-ml-1zk4.onrender.com/studio/predict.html).

## Quick start

Having trouble on Windows or waiting for a first response? [Check your Python environment, API address and service readiness](DEPLOYMENT.md#troubleshooting).

Python 3.10+ for the lightweight remote client; no training dependencies required.

```bash
python -m pip install dataforge-ml-client
```

```python
from dataforge_ml_client import DataForgeClient

client = DataForgeClient()
print(client.ready())
print(client.models())
print(client.predict("maintenance", {
    "type": "L", "air_temperature": 300, "process_temperature": 310,
    "rotational_speed": 1500, "torque": 40, "tool_wear": 100,
}))
```

```bash
dataforge-ml ready
dataforge-ml models
dataforge-ml schema maintenance
```

[Python SDK reference](sdk/README.md) · [Python and JavaScript examples](examples/README.md) · [Interactive REST API](https://dataforge-ml-1zk4.onrender.com/docs) · [OpenAPI JSON](https://dataforge-ml-1zk4.onrender.com/openapi.json).

## Benchmark results

The original four pipelines were selected using training cross-validation. These are internal held-out metrics, not evidence of real-world performance. AP = average precision.

| Dataset | Accuracy | F1 | ROC-AUC | AP |
|:--|--:|--:|--:|--:|
| [Phishing](model-cards/phishing.md) | 98.51% | 98.33% | 99.74% | 99.82% |
| [Online shoppers](model-cards/shoppers.md) | 68.87% | 42.60% | 78.63% | 36.61% |
| [Maintenance](model-cards/maintenance.md) | 97.90% | 71.62% | 96.91% | 83.29% |
| [Credit default](model-cards/credit.md) | 77.35% | 53.30% | 77.53% | 54.59% |

[Explore all 36 figures and benchmark exports](docs/benchmarks/) · [Machine-readable summary](docs/benchmarks/summary.json) · [Dataset provenance](datasets/README.md) · [Model cards](model-cards/README.md).

### External phishing evaluation

The original model mislabeled 246 of 275 legitimate URLs in the domain-filtered external LegitPhish sample (89.45% false-positive rate). Its balanced accuracy was 55.22%. The experimental V2 candidate classified all external rows as phishing at its validation-selected threshold, giving 100% false positives and 50% balanced accuracy. V2 is **not deployed**. The original educational model remains unchanged; neither is suitable for safety decisions.

[Original external evaluation](validation/README.md) · [V2 experiment and results](validation/phishing-v2/README.md).

## Architecture

```mermaid
flowchart TD
    A[Public UCI datasets] --> B[Clean and split]
    B --> C[Training and evaluation]
    C --> D[Benchmark exports]
    C --> E[Verified model artifacts]
    D --> F[GitHub Pages]
    E --> G[FastAPI and Docker]
    G --> H[Prediction Lab]
    G --> I[Python SDK and CLI]
```

## Reproduce and self-host

Four original Colab notebooks reproduce preparation, exploration, training and export. A fifth notebook documents the experimental phishing V2 study.

- [01 · Preparation](notebooks/01_data_preparation.ipynb) — [Open in Colab](https://colab.research.google.com/github/faizan200991/DataForge-ML/blob/main/notebooks/01_data_preparation.ipynb)
- [02 · Exploration](notebooks/02_eda.ipynb) — [Open in Colab](https://colab.research.google.com/github/faizan200991/DataForge-ML/blob/main/notebooks/02_eda.ipynb)
- [03 · Training](notebooks/03_model_training.ipynb) — [Open in Colab](https://colab.research.google.com/github/faizan200991/DataForge-ML/blob/main/notebooks/03_model_training.ipynb)
- [04 · Evaluation and export](notebooks/04_evaluate_export.ipynb) — [Open in Colab](https://colab.research.google.com/github/faizan200991/DataForge-ML/blob/main/notebooks/04_evaluate_export.ipynb)
- [05 · Phishing V2 experiment](notebooks/05_phishing_v2.ipynb) — [Open in Colab](https://colab.research.google.com/github/faizan200991/DataForge-ML/blob/main/notebooks/05_phishing_v2.ipynb)

For local inference, use Python 3.13 in a fresh virtual environment:

```bash
python -m pip install -r requirements-runtime.txt
python scripts/fetch_release_models.py
python scripts/smoke_inference.py
python -m uvicorn dataforge_ml.api:app --host 127.0.0.1 --port 8000 --limit-concurrency 16 --no-access-log
```

Each HTTP request emits an INFO JSON message on `uvicorn.error.dataforge` with only the method, route template, status and elapsed milliseconds (`duration_ms`). Early rejections and unknown paths use `unmatched`. Keep Uvicorn access logging disabled to avoid recording raw URLs. Review proxy logs and exception traces separately.

The app stores no metrics files. Operators control retention at the log destination. Restrict access, rotate logs and delete them when the operational monitoring window ends.

Open `http://127.0.0.1:8000/studio/` or `http://127.0.0.1:8000/docs`. The installer uses checksum-verified model artifacts from the pinned v0.2.0 model release.

[Full project guide](PROJECT_GUIDE.md) · [Docker / Render deployment](DEPLOYMENT.md) · [Notebook instructions](notebooks/README.md).

## Reliability and responsible use

The Linux Docker run at commit `15e4983` passed all 13 HTTP checks under 512 MB and one CPU, including a 100-row batch and four concurrent requests. This is a small controlled smoke test, not a load test or penetration test. Request bodies are limited to 256 KiB; batches are limited to 100 rows. The hosted demo is not guaranteed to stay available and has no documented per-client quota.

[Linux workflow evidence](https://github.com/faizan200991/DataForge-ML/actions/runs/53082041833) · [HTTP results](validation/runtime/http.json) · [Security and reliability review](planning/SECURITY_REVIEW.md). Never submit private URLs, real credit records or sensitive information. The maintenance dataset is synthetic; shopper and credit datasets have historical and representativeness limitations. Scores are not necessarily calibrated.

## Contribute

Start with [good first issues](https://github.com/faizan200991/DataForge-ML/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22), browse [all issues](https://github.com/faizan200991/DataForge-ML/issues) or join [Discussions](https://github.com/faizan200991/DataForge-ML/discussions). Focused changes, test evidence and a linked issue help maintainers review contributions.

[Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Security policy](SECURITY.md) · [Milestones](https://github.com/faizan200991/DataForge-ML/milestones) · [Changelog](CHANGELOG.md) · [Release checklist](planning/RELEASE_CHECKLIST.md).

## Project links

**Explore:** [Benchmark Studio](https://faizan200991.github.io/DataForge-ML/) · [Prediction Lab](https://dataforge-ml-1zk4.onrender.com/studio/predict.html) · [Health](https://dataforge-ml-1zk4.onrender.com/health) · [Readiness](https://dataforge-ml-1zk4.onrender.com/ready) · [Models](https://dataforge-ml-1zk4.onrender.com/models)

**Develop:** [GitHub](https://github.com/faizan200991/DataForge-ML) · [PyPI](https://pypi.org/project/dataforge-ml-client/) · [API docs](https://dataforge-ml-1zk4.onrender.com/docs) · [Releases](https://github.com/faizan200991/DataForge-ML/releases) · [Actions](https://github.com/faizan200991/DataForge-ML/actions)

Maintained by [Zikrullah Faizan](https://github.com/faizan200991). Code is [MIT-licensed](LICENSE); dataset terms and attribution remain separate. If the project is useful, consider starring it or contributing a focused improvement.
