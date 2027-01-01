<p align="center">
  <img src="assets/banner.png" alt="DataForge ML — From raw data to deployable intelligence" width="100%">
</p>

<h1 align="center">DataForge ML</h1>
<p align="center"><strong>Analyze data. Benchmark models. Serve predictions. Integrate anywhere.</strong></p>
<p align="center">
  <a href="https://pypi.org/project/dataforge-ml-client/"><img src="https://img.shields.io/pypi/v/dataforge-ml-client?label=PyPI" alt="PyPI version"></a>
  <a href="https://github.com/faizan200991/DataForge-ML/actions/workflows/ci.yml"><img src="https://github.com/faizan200991/DataForge-ML/actions/workflows/ci.yml/badge.svg" alt="Python CI"></a>
  <a href="https://github.com/faizan200991/DataForge-ML/actions/workflows/sdk-ci.yml"><img src="https://github.com/faizan200991/DataForge-ML/actions/workflows/sdk-ci.yml/badge.svg" alt="SDK checks"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-22a06b" alt="MIT license"></a>
  <a href="https://github.com/faizan200991/DataForge-ML/stargazers"><img src="https://img.shields.io/github/stars/faizan200991/DataForge-ML" alt="GitHub stars"></a>
  <a href="https://github.com/faizan200991/DataForge-ML/forks"><img src="https://img.shields.io/github/forks/faizan200991/DataForge-ML" alt="GitHub forks"></a>
  <a href="https://github.com/faizan200991/DataForge-ML/issues"><img src="https://img.shields.io/github/issues/faizan200991/DataForge-ML" alt="Open issues"></a>
  <img src="https://img.shields.io/badge/status-educational%20preview-e5a33f" alt="Educational preview">
</p>
<p align="center">
  <a href="https://faizan200991.github.io/DataForge-ML/"><strong>Benchmark Studio</strong></a> ·
  <a href="https://dataforge-ml-1zk4.onrender.com/studio/predict.html"><strong>Live Prediction Lab</strong></a> ·
  <a href="https://dataforge-ml-1zk4.onrender.com/docs"><strong>REST API</strong></a> ·
  <a href="https://pypi.org/project/dataforge-ml-client/"><strong>PyPI</strong></a> ·
  <a href="https://github.com/faizan200991/DataForge-ML/releases/tag/v0.2.0"><strong>Download Models</strong></a>
</p>

DataForge ML is an MIT-licensed, end-to-end tabular machine learning benchmark and inference toolkit. It combines reproducible dataset pipelines, leakage-aware evaluation, interactive results, four trained classification pipelines, a FastAPI service and a lightweight Python SDK/CLI. Explore the results without running Python, or integrate inference into your own educational application.

**111,281 cleaned records · 22,904 held-out rows · 24 model–dataset combinations · 36 figures · 4 trained pipelines**

> [!NOTE]
> Benchmark Studio is a static GitHub Pages site and does not depend on Render. The free hosted Prediction Lab/API may sleep when idle; the first request may take longer or require a retry. Screenshots and benchmark exports below remain available without the backend. This is an educational preview, not a production security, industrial safety or lending tool.

## See it in action

| Benchmark Studio | Dataset detail |
|:---:|:---:|
| [![Benchmark dashboard overview](assets/screenshots/benchmark-overview.png)](assets/screenshots/benchmark-overview.png) | [![Predictive maintenance benchmark](assets/screenshots/maintenance-benchmark.png)](assets/screenshots/maintenance-benchmark.png) |
| Explore actual held-out metrics | Inspect dataset preparation and model selection |
| **Purchase-intention prediction** | **Machine-failure prediction** |
| [![Online shoppers example prediction](assets/screenshots/prediction-shoppers.png)](assets/screenshots/prediction-shoppers.png) | [![Predictive maintenance example prediction](assets/screenshots/prediction-maintenance.png)](assets/screenshots/prediction-maintenance.png) |
| Earlier local Prediction Lab — real example output | Earlier local Prediction Lab — real example output |

Dashboard captures use the actual exported benchmark data; inference captures are from earlier successful local tests. The current lab also supports CSV upload, templates, bounded batch predictions and CSV result exports. Click an image to enlarge it.

[View animated screenshot tour](assets/demo-tour.gif) · [Release readiness and roadmap](planning/RELEASE_CHECKLIST.md).

## Quick start — Python SDK

Python 3.10+; no training libraries or model files required for the remote client.

```bash
python -m pip install dataforge-ml-client
```

```python
from dataforge_ml_client import DataForgeClient

client = DataForgeClient()
print(client.ready())
print(client.models())
print(client.metrics("maintenance"))

sample = {
    "type": "L", "air_temperature": 300, "process_temperature": 310,
    "rotational_speed": 1500, "torque": 40, "tool_wear": 100,
}
print(client.predict("maintenance", sample))
```

The client calls the hosted API by default. Use synthetic examples only. To connect a local backend, pass `DataForgeClient("http://127.0.0.1:8000")`. The SDK does not perform offline inference on its own. [SDK reference](sdk/README.md) · [Python and JavaScript examples](examples/README.md) · [PyPI release](https://pypi.org/project/dataforge-ml-client/0.3.0/).

### Command-line interface

```bash
dataforge-ml --version
dataforge-ml ready
dataforge-ml models
dataforge-ml schema maintenance
dataforge-ml metrics phishing
dataforge-ml predict maintenance examples/maintenance.json
```

### REST API

```bash
curl https://dataforge-ml-1zk4.onrender.com/ready
```

See [interactive Swagger documentation](https://dataforge-ml-1zk4.onrender.com/docs) for request schemas. Core endpoints:

| Method | Route | Purpose |
|---|---|---|
| GET | `/health`, `/ready` | Service health and model-file readiness |
| GET | `/models` | Model discovery |
| GET | `/models/{key}/schema` | Feature schema |
| GET | `/models/{key}/metrics` | Held-out metrics |
| POST | `/models/{key}/predict` | Single feature-row prediction |
| POST | `/models/{key}/predict/batch` | Batch feature-row prediction |
| POST | `/phishing/predict-url` | URL-only lexical inference |
| POST | `/phishing/predict-url/batch` | Batch URL-only inference |

Model keys: `phishing`, `shoppers`, `maintenance`, `credit`. Batch requests support 1–100 rows; JSON request bodies are limited to 256 KiB. Browser CSV inputs are limited to 128 KiB. No submitted URL is visited by the model pipeline.

## Features

- Four public UCI dataset adapters with cleaning, feature processing and leakage audits.
- Training-only EDA; six classification candidates including the dummy baseline; cross-validation and tuning.
- Independent held-out metrics, ROC and precision–recall plots, confusion matrices and permutation importance.
- Static benchmark explorer with downloadable results and a separate hosted Prediction Lab.
- Single and batch REST inference, CSV templates and result exports, model schemas and metrics.
- Published Python SDK/CLI, Docker deployment, checksum-verified model downloads and reproducible Colab notebooks.
- Automated core, SDK and CSV tests; contribution templates, issues and milestones.

## Benchmark results

Colab export, 1 January 2027. Held-out metrics are for the selected model per dataset, not an aggregate performance claim.

| Dataset | Selected model | Clean rows | Accuracy | F1 | ROC-AUC | AP |
|---|---|---:|---:|---:|---:|---:|
| [PhiUSIIL phishing](docs/benchmarks/phishing/test_metrics.json) | Extra Trees | 59,978 | 98.51% | 98.33% | 99.74% | 99.82% |
| [Online shoppers](docs/benchmarks/shoppers/test_metrics.json) | Histogram Gradient Boosting | 12,205 | 68.87% | 42.60% | 78.63% | 36.61% |
| [AI4I maintenance](docs/benchmarks/maintenance/test_metrics.json) | Histogram Gradient Boosting | 10,000 | 97.90% | 71.62% | 96.91% | 83.29% |
| [Credit default](docs/benchmarks/credit/test_metrics.json) | Histogram Gradient Boosting | 29,098 | 77.35% | 53.30% | 77.53% | 54.59% |

Selection uses three-fold training cross-validation by average precision (AP), excluding the dummy baseline; the held-out set is not used for selection. The phishing split is domain-grouped, using a 60,000-row source sample. Other splits are stratified. Classification threshold: 0.5. All selected models exceed their no-skill AP baselines, but accuracy alone can mislead on imbalanced data.

| Phishing ROC | Maintenance precision–recall |
|:---:|:---:|
| ![Phishing ROC](docs/benchmarks/phishing/roc.png) | ![Maintenance PR](docs/benchmarks/maintenance/precision_recall.png) |
| **Shoppers confusion matrix** | **Credit model comparison (training CV)** |
| ![Shoppers confusion matrix](docs/benchmarks/shoppers/confusion_matrix.png) | ![Credit model comparison](docs/benchmarks/credit/model_comparison.png) |

[All benchmark files](docs/benchmarks/) · [Machine-readable summary](docs/benchmarks/summary.json) · [Training environment](docs/benchmarks/environment.json) · [Dataset provenance and licensing](datasets/README.md).

## External phishing validation

**Research/educational use only:** external LegitPhish evaluation found an 89.45% false-positive rate (246/275 legitimate URLs) and 55.22% balanced accuracy. The 99.50% raw accuracy is misleading on this highly imbalanced sample; the always-positive baseline achieved 99.57%. Do not use the model for URL safety decisions. [External report](validation/README.md) · [Four model cards](model-cards/README.md).

## Architecture

```mermaid
flowchart LR
    A[Public UCI datasets] --> B[Validate, clean, split]
    B --> C[Training-only EDA]
    B --> D[Training CV and tuning]
    D --> E[Model selection]
    E --> F[Held-out evaluation]
    C --> G[Benchmark reports]
    F --> G
    F --> H[Trusted model artifacts]
    G --> I[GitHub Pages Studio]
    H --> J[FastAPI / Docker]
    J --> K[Prediction Lab]
    J --> L[Python SDK / CLI]
```

The benchmark explorer uses HTML/CSS/JavaScript; the ML engine uses Python, pandas and scikit-learn. The lightweight SDK is independently packaged from the training engine.

## Reproduce the experiments

Clone the repository, then create a compatible starter archive for Colab (the notebook accepts this exact root layout):

```bash
git clone https://github.com/faizan200991/DataForge-ML.git
cd DataForge-ML
git archive --format=zip --prefix=DataForge-ML/ -o dataforge-colab.zip HEAD dataforge_ml requirements.txt
```

Run the four notebooks in order; upload `dataforge-colab.zip` when notebook 01 prompts for code. The notebooks use the same Google Drive workspace. [Detailed notebook instructions](notebooks/README.md).

| Notebook | Purpose | Launch |
|---|---|---|
| [01 — Preparation](notebooks/01_data_preparation.ipynb) | Acquisition, cleaning, leakage audit, split | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/faizan200991/DataForge-ML/blob/main/notebooks/01_data_preparation.ipynb) |
| [02 — EDA](notebooks/02_eda.ipynb) | Training-only visualizations and profiles | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/faizan200991/DataForge-ML/blob/main/notebooks/02_eda.ipynb) |
| [03 — Training](notebooks/03_model_training.ipynb) | Cross-validation, tuning and model selection | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/faizan200991/DataForge-ML/blob/main/notebooks/03_model_training.ipynb) |
| [04 — Evaluation](notebooks/04_evaluate_export.ipynb) | Held-out evaluation, explanations and export | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/faizan200991/DataForge-ML/blob/main/notebooks/04_evaluate_export.ipynb) |

For local training, Python 3.13 is the tested artifact environment. Create a virtual environment, activate it (`.venv\Scripts\activate` on Windows CMD or `source .venv/bin/activate` on Linux/macOS), then:

```bash
python -m pip install -r requirements.txt
python -m dataforge_ml.workflow prepare
python -m dataforge_ml.workflow eda
python -m dataforge_ml.workflow train
python -m dataforge_ml.workflow export
```

Use `--datasets shoppers` on each stage for a smaller run. `--phishing-cap 0` during preparation uses the full source dataset. `--no-tune` on training enables a smaller smoke run. Export creates separate reports and model ZIPs. Do not commit raw data, live suspicious URLs or binary artifacts.

## Self-host the API

With a clean Python 3.13 virtual environment, run from the repository root:

```bash
python -m pip install -r requirements-dev.txt
python scripts/fetch_release_models.py
python scripts/smoke_inference.py
python -m uvicorn dataforge_ml.api:app --host 127.0.0.1 --port 8000
```

The installer downloads the pinned [v0.2.0 model archive](https://github.com/faizan200991/DataForge-ML/releases/download/v0.2.0/dataforge-models.zip) and verifies SHA-256 checksums. Only load trusted model artifacts. Open `http://127.0.0.1:8000/studio/` or `http://127.0.0.1:8000/docs`.

Alternatively, build and run with Docker:

```bash
docker build -t dataforge-ml:preview .
docker run --rm -p 127.0.0.1:10000:10000 dataforge-ml:preview
```

Open `http://127.0.0.1:10000/studio/`. See [deployment guide](DEPLOYMENT.md) for details. The free hosted demo has no uptime guarantee.

## Limitations and responsible use

- Phishing: HTTPS dominates feature importance; source collection patterns may inflate held-out performance. Known false positives include a legitimate portfolio URL and `example.com`. A low model score does not establish safety. External temporal/domain validation is needed.
- Shoppers: accuracy (68.87%) is below the always-negative baseline (84.35%); AP is 36.61% versus 15.65% no-skill baseline. Session features may be available only late in a session.
- Maintenance: AI4I is synthetic, with only 68 positive held-out examples. No industrial safety validation.
- Credit: historical data; direct demographics removed but fairness is not established. Not intended for credit decisions.
- Scores may be uncalibrated; no independent reproduction or external validation is claimed. Do not send personal information, private URLs, or real credit records to the public API.

## Contribute

Start with [good first issues](https://github.com/faizan200991/DataForge-ML/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22), browse [all issues](https://github.com/faizan200991/DataForge-ML/issues), or propose a feature in [Discussions](https://github.com/faizan200991/DataForge-ML/discussions). Useful contributions include dataset adapters, model cards, tests, better accessible visualizations and external validation.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m pip install ./sdk
python -m unittest discover -s sdk/tests -v
node tests/test_csv.cjs
```

[Contribution guide](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Security policy](SECURITY.md) · [Milestones](https://github.com/faizan200991/DataForge-ML/milestones) · [GitHub Actions](https://github.com/faizan200991/DataForge-ML/actions) · [Changelog](CHANGELOG.md).

## Project links

| Resource | Link |
|---|---|
| Source repository | [GitHub](https://github.com/faizan200991/DataForge-ML) |
| Static dashboard | [Benchmark Studio](https://faizan200991.github.io/DataForge-ML/) |
| Hosted inference | [Prediction Lab](https://dataforge-ml-1zk4.onrender.com/studio/predict.html) |
| Developer documentation | [Swagger UI](https://dataforge-ml-1zk4.onrender.com/docs) · [OpenAPI JSON](https://dataforge-ml-1zk4.onrender.com/openapi.json) |
| Service checks | [Health](https://dataforge-ml-1zk4.onrender.com/health) · [Readiness](https://dataforge-ml-1zk4.onrender.com/ready) · [Models](https://dataforge-ml-1zk4.onrender.com/models) |
| Python client | [PyPI](https://pypi.org/project/dataforge-ml-client/) · [SDK docs](sdk/README.md) |
| Model artifacts | [Releases](https://github.com/faizan200991/DataForge-ML/releases) |
| Community | [Issues](https://github.com/faizan200991/DataForge-ML/issues) · [Discussions](https://github.com/faizan200991/DataForge-ML/discussions) |

**Maintainer:** [Zikrullah Faizan](https://github.com/faizan200991). Code licensed under [MIT](LICENSE). Datasets retain their respective attribution and license requirements; see [data sources](datasets/README.md). If this project helps your work, consider starring it, reporting an issue or contributing a focused improvement.
