# Start here (Windows CMD)

1. Extract the ZIP and open Command Prompt in the `DataForge-ML` folder. Keep the original ZIP for Colab.
2. Confirm `git --version`, `gh --version`, `gh auth status`, `py -3 --version`. Check `gh api user --jq .login` before publishing. If needed, `gh auth login`.
3. Run `git init -b main`, `git add .`, `git commit -m "Initialize DataForge ML benchmark toolkit"`.
4. Create a new public GitHub repo (do not precreate it or add an auto-generated README): `gh repo create faizan200991/DataForge-ML --public --source=. --remote=origin --push`. If the name exists, stop and inspect the existing repo rather than overwrite it.
5. Run `scripts\configure_github.cmd faizan200991/DataForge-ML`. The script checks ownership and public visibility, sets metadata, creates/updates labels and creates missing milestones/issues by exact title. It does not create PRs or close issues.
6. Run the four notebooks in order in Google Colab (see notebooks/README.md). Notebook 01 prompts for the original ZIP. Notebook 04 exports results and model ZIPs to Drive.
7. Review results before publication; use report-only ZIP first. Do not commit model binaries or raw datasets. Next release: dashboard and integrations.

Validation at packaging: five dependency-independent unit tests passed, plus synthetic training/EDA/evaluation and API health smoke tests. Two URL tests require tldextract, which was unavailable in the packaging environment; UCI downloads and actual Colab execution were not verified. All four notebooks passed notebook schema and code syntax validation. GitHub commands have not been executed against your account.
