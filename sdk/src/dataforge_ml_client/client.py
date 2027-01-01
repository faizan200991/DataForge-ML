"""HTTP API client. No training libraries or model files are required."""
import json
import math
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler

DEFAULT_URL = "https://dataforge-ml-1zk4.onrender.com"
MODEL_KEYS = frozenset({"phishing", "shoppers", "maintenance", "credit"})
MAX_BODY = 262144
MAX_RESPONSE = 2 * 1024 * 1024


class DataForgeError(RuntimeError):
    """Transport or API failure; status is the HTTP code when available."""
    def __init__(self, message, status=None):
        super().__init__(message)
        self.status = status


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class DataForgeClient:
    """Connect to the hosted demo or your own compatible FastAPI server.

    Inputs are sent to the configured server; use synthetic examples only.
    Scores are educational, not calibrated probabilities or safety decisions.
    """
    def __init__(self, base_url=DEFAULT_URL, timeout=90):
        parts = urlsplit(base_url)
        if (parts.scheme not in {"http", "https"} or not parts.hostname
                or parts.username is not None or parts.password is not None
                or parts.query or parts.fragment or parts.path not in {"", "/"}):
            raise ValueError("base_url must be an HTTP(S) origin without credentials or path")
        if parts.scheme == "http" and parts.hostname not in {"localhost", "127.0.0.1", "::1"}:
            raise ValueError("Use HTTPS for non-local servers")
        if not isinstance(timeout, (int, float)) or isinstance(timeout, bool) or not math.isfinite(timeout) or timeout <= 0:
            raise ValueError("timeout must be a positive finite number")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._opener = build_opener(_NoRedirect())

    def _request(self, path, payload=None):
        data = None if payload is None else json.dumps(payload, allow_nan=False).encode("utf-8")
        if data is not None and len(data) > MAX_BODY:
            raise ValueError("Request exceeds API body limit (256 KiB)")
        headers = {"Accept": "application/json", "User-Agent": "dataforge-ml-client/0.3.0"}
        if data is not None:
            headers["Content-Type"] = "application/json"
        req = Request(self.base_url + path, data=data, headers=headers, method="GET" if data is None else "POST")
        try:
            with self._opener.open(req, timeout=self.timeout) as response:
                raw = response.read(MAX_RESPONSE + 1)
            if len(raw) > MAX_RESPONSE:
                raise DataForgeError("Response exceeds client size limit")
            return json.loads(raw)
        except HTTPError as exc:
            status = exc.code
            exc.close()
            # Avoid echoing submitted URLs or feature values into logs.
            raise DataForgeError(f"API returned HTTP {status}; check inputs or service readiness", status) from None
        except (URLError, TimeoutError, OSError) as exc:
            raise DataForgeError("Could not reach the API; check connectivity and try again (free hosting may sleep)") from exc
        except (ValueError, UnicodeError) as exc:
            raise DataForgeError("API did not return valid JSON") from exc

    @staticmethod
    def _key(key):
        if not isinstance(key, str) or key not in MODEL_KEYS:
            raise ValueError("Model must be phishing, shoppers, maintenance or credit")
        return key

    @staticmethod
    def _features(features):
        if not isinstance(features, dict) or not all(isinstance(k, str) for k in features):
            raise ValueError("features must be a dictionary with string keys")
        return {"features": features}

    @staticmethod
    def _url(url):
        if not isinstance(url, str) or not url.strip() or len(url) > 8192:
            raise ValueError("url must be a nonempty string of at most 8192 characters")
        return {"url": url}

    @staticmethod
    def _rows(rows, transform):
        if not isinstance(rows, (list, tuple)) or not 1 <= len(rows) <= 100:
            raise ValueError("Provide 1–100 rows as a list or tuple")
        return {"rows": [transform(row) for row in rows]}

    def health(self):
        return self._request("/health")

    def ready(self):
        return self._request("/ready")

    def models(self):
        return self._request("/models")

    def schema(self, model):
        return self._request(f"/models/{self._key(model)}/schema")

    def metrics(self, model):
        return self._request(f"/models/{self._key(model)}/metrics")

    def predict(self, model, features):
        return self._request(f"/models/{self._key(model)}/predict", self._features(features))

    def predict_batch(self, model, rows):
        return self._request(f"/models/{self._key(model)}/predict/batch", self._rows(rows, self._features))

    def predict_url(self, url):
        return self._request("/phishing/predict-url", self._url(url))

    def predict_urls(self, urls):
        return self._request("/phishing/predict-url/batch", self._rows(urls, self._url))
