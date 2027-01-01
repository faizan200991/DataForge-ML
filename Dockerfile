FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
WORKDIR /app
COPY requirements.txt requirements-dev.txt ./
RUN python -m pip install -r requirements-dev.txt
COPY dataforge_ml ./dataforge_ml
COPY docs ./docs
COPY models/manifest.json ./models/manifest.json
COPY scripts/fetch_release_models.py scripts/smoke_inference.py ./scripts/
RUN python scripts/fetch_release_models.py && python scripts/smoke_inference.py
RUN useradd --create-home --uid 10001 appuser && chown -R appuser:appuser /app
USER appuser
EXPOSE 10000
CMD ["sh", "-c", "exec python -m uvicorn dataforge_ml.api:app --host 0.0.0.0 --port ${PORT:-10000} --limit-concurrency 16"]
