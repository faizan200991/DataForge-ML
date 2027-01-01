# DataForge ML — educational release (draft)

DataForge ML provides reproducible tabular classification benchmarks, a static Benchmark Studio, hosted FastAPI Prediction Lab, CSV batch inference and exports, downloadable model artifacts, a Python SDK and CLI on PyPI.

- Four UCI datasets; 111,281 cleaned rows; 24 model–dataset benchmark combinations; 36 charts.
- Four reproducible Google Colab notebooks, frozen model artifacts with checksums, single and bounded batch inference, Docker deployment and Python/JavaScript examples.
- Benchmark dashboard: https://faizan200991.github.io/DataForge-ML/
- Prediction Lab: https://dataforge-ml-1zk4.onrender.com/studio/predict.html
- API: https://dataforge-ml-1zk4.onrender.com/docs
- SDK: https://pypi.org/project/dataforge-ml-client/
- Model archive: https://github.com/faizan200991/DataForge-ML/releases/tag/v0.2.0

Known limitations: The phishing model has known false positives on legitimate example URLs; scores are not necessarily calibrated. Maintenance data are synthetic and credit predictions are educational only. Render may sleep between requests. No production security, lending or safety decisions are supported. External validation and the security review must be documented before finalizing this draft. The model archive remains the frozen v0.2.0 artifact unless explicitly replaced after review.
