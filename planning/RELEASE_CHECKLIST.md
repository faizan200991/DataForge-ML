# DataForge ML — educational release gates

## Existing issues (maintainer review, not automatically closed)

| Issue | Evidence / remaining work |
| --- | --- |
| #1 | Four adapters ran and results published; review source schemas and split assertions before closure. |
| #2 | Colab results, 24 benchmark combinations, charts and frozen model artifacts published. Candidate for closure. |
| #3 | Offline tests exist; opt-in network adapter integration tests still required. |
| #4 | Limitations are in README; individual model cards still required. |
| #5 | Local inference smoke tests passed; fuller API contract coverage still required. |
| #6 | Bounded batch API, CSV checks and public CSV flow verified. Candidate for closure. |
| #7 | Docker deployed on Render; artifact-mount guidance and independent container test still to review. |
| #8 | Static benchmark explorer deployed instead of React. Close only if accepting that implementation as scope change. |
| #9 | Dataset EDA and comparison views shipped; verify accessibility/mobile criteria. |
| #10 | Schema-driven Prediction Lab and public predictions verified. Candidate for closure. |
| #11 | Python and JavaScript examples successfully executed against public backend. Candidate for closure. |
| #12 | Manifest and model release exist; checklist, external validation and security review not complete. |
| #13 | Additional dataset proposal still open (separate from external model validation). |

## Release requirements

- [ ] Run all core, SDK, CSV and artifact installer tests.
- [ ] Evaluate frozen phishing model on LegitPhish v2 and record exact domain overlap exclusion and limitations. No raw URL export. If weak, keep explicit educational warning or disable the phishing demo pending review.
- [ ] Review dependency audit, request limits, input handling, public endpoint privacy, concurrency and resource usage; resolve unacceptable findings.
- [ ] Review individual model cards, data provenance, licenses, and model archive hash; verify all four hosted predictions and batch export.
- [ ] Verify GitHub Actions and PyPI install from clean environment.
- [ ] Review existing issue acceptance criteria before closing; never close future work merely for launch.
- [ ] Add social preview banner via Settings > General > Social preview. The image is assets/social-preview.png.
- [ ] Review release notes and tag the exact tested commit. Publish an educational release only; no real-world security, lending or industrial safety claims.

The preview release can remain public while checks are pending. A version tag is not a safety certification. Future features do not need to block a scoped educational release. README layout polish is deferred.

## External validation

Download the CSV from https://data.mendeley.com/datasets/hx4m73v2sf/2 (LegitPhish v2, Potpelwar, Kulkarni and Waghmare, DOI 10.17632/hx4m73v2sf.2, CC BY 4.0). Extract locally, never open submitted URLs, never commit the dataset. The script reads URL and ClassLabel (or Label), reverses the dataset polarity (0 phishing, 1 legitimate), removes duplicate/conflicting URL records, and excludes domains appearing anywhere in UCI source #967. Source retrieval and the final sample size are not yet verified. If the CSV schema or source changes, stop and review. Report only aggregate results. Do not train or tune on this external test set. If used for model selection later, acquire a fresh evaluation dataset.

## Security audit

Use a fresh matching Python 3.13 virtual environment, install pinned requirements and dev requirements, run `python -m pip check` and `python -m pip_audit` (install pip-audit separately if needed). Record the resolved packages, audit date and findings. Passing checks does not establish absence of vulnerabilities; review unresolved issues and the deployed dependency set. Do not blindly upgrade the frozen model environment. Only use verified model artifacts, never user-supplied pickles. Do not send private inputs to the public demo.
