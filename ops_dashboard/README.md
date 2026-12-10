# ELIF Control Center — GitHub overview

Open `ops_dashboard/index.html` in a browser to inspect the six known public repositories and their open pull requests.

- Read-only **GET** requests to the public GitHub REST API.
- Manual refresh button and automatic refresh every two minutes only while the page is visible.
- Repository name filter, open PRs, draft PR counts, and error reporting.
- No GitHub token, private case data, or executable shell commands.
- No claims about agent runtime, deployments or uptime without runtime evidence.
- When an API call fails, the page warns that the previous counts might be stale.
- This is a browser prototype, **not** an autonomous agent runner or a live deployment.

**Security:** A separate security draft PR exists for `ot-backend-v3`. Never run the unreviewed repository or place secrets in browser code.

**Status:** Feature branch / draft pull request only. No production changes, no GitHub Pages configuration and no CI/deployment are included.