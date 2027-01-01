# Integration examples

Run from the repository root. Examples use synthetic machine sensor values and the public educational API; scores are not necessarily calibrated. The free hosted service may sleep when idle. Retry after the service becomes ready if a request fails. Never send personal or real credit data.

## Python (3.10+)

```sh
python -m pip install dataforge-ml-client
python examples/python_quickstart.py
```

## CLI

```sh
dataforge-ml predict maintenance examples/maintenance.json
```

## JavaScript (Node.js 18+)

```sh
node examples/javascript_quickstart.mjs
```

No npm packages are needed. This is a server-side Node example, not a cross-origin browser application. The API and hosted Prediction Lab use same-origin requests; do not assume browser CORS access is enabled.

See the [REST schema](https://dataforge-ml-1zk4.onrender.com/docs) and [SDK guide](../sdk/README.md). Both examples exercise discovery, one prediction and a two-row batch. The readiness endpoint checks installed model files; a successful inference request is the stronger runtime verification.
