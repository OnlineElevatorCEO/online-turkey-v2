# ELIF Agent Factory V1 — safe Model 2 starter

This is a **draft, public-metadata-only coordinator and worker contract**. GitHub Issues are the durable task queue, isolated VS Code/Cursor/Antigravity workspaces are optional external execution environments, GitHub PRs record proposed changes, and a human approves the results.

## Confirmed components in this branch

- `00_COORDINATION/taskboard.json` — explicit tasks #3, #4, #5 and truthful execution statuses; a snapshot, not live telemetry.
- `00_COORDINATION/WORKER_CONTRACT.md` — worker ownership, separate branches/workspaces, security rules and review criteria.
- `01_GITHUB_READONLY/inventory.py` — allowlisted public GitHub metadata **GET only** with a seven-request ceiling.
- `tests/test_inventory.py` — synthetic offline unit tests.
- `.github/workflows/elif-v1-readonly.yml` — proposed Actions CI, 6-hour scheduled inventory and artifact upload **only if reviewed and enabled**.

## Offline tests

```sh
python -m unittest discover -s ELIF_AGENT_FACTORY_V1/tests -v
```

Do **not** execute the suspicious `ot-backend-v3` source or dependencies. The inventory module does not clone or execute those repositories.

## Manual public inventory (opt-in only)

```sh
python ELIF_AGENT_FACTORY_V1/01_GITHUB_READONLY/inventory.py --live --output reports/inventory.json
```

Uses one public repository list + six PR lists (at most 7 GETs) and writes only a local JSON report. No secrets, credentials, personal cases, GitHub writes, PR merges, deployments or server contact beyond GitHub public API.

## Cautions

- Workflow YAML exists in a **feature branch**, not the default branch. Do not claim scheduled runs until observed.
- `taskboard.json` is a snapshot, not proof of actual external desktop agents.
- Public GitHub API rate limits and 100-PR paging are enforced by refusing potentially incomplete counts.
- Security remediation is still draft PR #3; no production runtime forensics or credential rotation has been done.
- A browser QA report for dashboard PR #2 is separate; untested browser features remain unverified.

Review and sign off on this PR before any merge or deployment.
