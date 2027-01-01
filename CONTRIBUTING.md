# Contributing to DataForge ML

Thank you for helping improve this educational machine learning project. Contributions to the dashboard, API, SDK, reproducibility, accessibility, tests and documentation are welcome. Please follow our [code of conduct](CODE_OF_CONDUCT.md) and [security policy](SECURITY.md).

## Find a task

- Browse [open issues](https://github.com/faizan200991/DataForge-ML/issues), [good first issues](https://github.com/faizan200991/DataForge-ML/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) and [milestones](https://github.com/faizan200991/DataForge-ML/milestones).
- Comment on the issue before starting substantial work so maintainers can coordinate overlapping contributions. Use [Discussions](https://github.com/faizan200991/DataForge-ML/discussions) for broader ideas.
- For new features, agree on scope and acceptance criteria before making large changes. Small documentation fixes may be proposed directly.

## Set up a local workspace

Fork the repository, clone your fork, and create a focused branch:

```bash
git clone https://github.com/YOUR-USERNAME/DataForge-ML.git
cd DataForge-ML
git remote add upstream https://github.com/faizan200991/DataForge-ML.git
git switch -c fix/short-description
```

Use Python 3.13 for the release-candidate and local inference environments. The existing core CI also exercises Python 3.11; SDK CI exercises 3.10 and 3.13. Use separate virtual environments for training/testing and serving. Node.js is needed for JavaScript checks.

```bash
python -m venv .venv
```

Activate it with `.venv\Scripts\activate` in Windows CMD, or `source .venv/bin/activate` on Linux/macOS. For development tests:

```bash
python -m pip install -r requirements-release-candidate.txt
python -m pip install --no-deps -e ./sdk
python -m pytest -q
python -m unittest discover -s sdk/tests -v
node tests/test_csv.cjs
```

The original core CI uses `requirements-dev.txt`. The release-candidate environment uses the tested newer web framework and pytest versions. Training/plotting dependencies are not intended for serving; see the [security review](planning/SECURITY_REVIEW.md) for outstanding development dependency findings. Avoid processing untrusted images in the affected environment.

For actual-model tests and local serving, use a separate Python 3.13 virtual environment with `requirements-runtime.txt`:

```bash
python -m pip install -r requirements-runtime.txt
python scripts/fetch_release_models.py
python scripts/smoke_inference.py
python -m uvicorn dataforge_ml.api:app --host 127.0.0.1 --port 8000 --limit-concurrency 16
```

See the [project guide](PROJECT_GUIDE.md), [deployment guide](DEPLOYMENT.md), [dataset adapter guide](docs/dataset-adapters.md) and [notebook instructions](notebooks/README.md). Only use verified model artifacts; the installer retrieves the pinned model release.

## Quality expectations

| Area | What to verify |
|---|---|
| Frontend | Responsive layout, keyboard access, invalid input and failed API requests; include screenshots for visual changes. |
| API | Input validation, error responses, batch limits, existing client compatibility and regression tests. |
| SDK | Error handling, timeouts, privacy-safe messages, tests on supported Python versions. |
| ML/data | Provenance, license, feature definitions, split protocol, leakage checks, metrics and limitations. |
| Docs | Accurate commands, working links and claims supported by evidence. |

Keep patches focused, avoid unrelated formatting or dependency changes, and add tests that fail before a bug fix where practical. Never commit secrets, private records, raw phishing URLs, raw datasets or model binaries. Do not visit suspicious URLs. New dataset adapters and model artifacts require maintainer discussion, provenance and license review. Do not replace published models without evaluation and approval.

AI-assisted contributions are welcome when contributors review and understand their changes, verify correctness and disclose material assistance in the PR. Do not submit generated code, test results or benchmark claims that you have not verified.

## Submit a pull request

1. Sync your branch with upstream `main` and resolve conflicts.
2. Run the relevant checks and commit your changes with descriptive messages.
3. Push to your fork and open a PR targeting upstream `main`.
4. Describe the problem, changes, test commands/results, limitations and any screenshots. Link the issue; use `Closes #123` only if the PR satisfies all its acceptance criteria.
5. Respond to review feedback on the PR. A green CI check is necessary but does not replace maintainer review.

Maintainers may request changes or decline work outside the agreed scope. The project welcomes thoughtful contributions from beginners and experienced developers alike.
