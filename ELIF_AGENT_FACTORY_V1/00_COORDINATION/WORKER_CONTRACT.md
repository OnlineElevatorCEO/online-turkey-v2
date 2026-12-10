# ELIF Agent Factory V1 — Model 2 operating contract

**Purpose:** Coordinate parallel VS Code / Cursor / Antigravity workspaces through public GitHub Issues and draft PRs. This document does **not** launch or provision those desktop agents.

## Roles, ownership, and boundaries

| Workspace | GitHub task | Worker responsibility | Allowed outputs |
|---|---|---|---|
| `00_COORDINATION` | #5 | Coordinator; assign work packages; verify evidence | `taskboard.json`, review notes |
| `01_GITHUB_READONLY` | #3 | Inventory six public repos via allowlisted REST GET only | `inventory.json` artifact |
| `02_DASHBOARD_QA` | #4 | Synthetic HTTP tests, cross-tab/rate-limit QA of draft PR #2 | test report, draft PR |
| `03_SECURITY` | #3 + security PR #3 | Review only allowed source metadata; never execute suspicious repository | cited findings |
| `04_REPORTS` | #3–#5 | Summarize reproducible test/PR status and open risks | status and evidence report |
| `05_APPROVALS` | #3–#5 | Independent human gate | approve/reject/changes requested |

## Separate-workspace strategy

Assign **one branch and one filesystem workspace per worker**. Suggested names:
- Agent A: `agent/elif-003-inventory` and workspace `elif-worker-a`; owns inventory and fixtures.
- Agent B: `agent/elif-004-qa` and workspace `elif-worker-b`; owns test/report paths and proposes dashboard fixes.
- Agent C: `agent/elif-005-architecture` and workspace `elif-worker-c`; owns architecture/coordination docs.

Never run two agents against the same writable folder or working tree. The coordinator reconciles proposed changes **only after reviewing their draft PRs**. A PR is a proposed change, not an approved deployment.

## Required worker inputs / outputs

```json
{
  "task_id": "ELIF-003",
  "source_issue": "https://github.com/OnlineElevatorCEO/online-turkey-v2/issues/3",
  "agent_tool": "VS Code / Cursor / Antigravity (select when connected)",
  "workspace": "unique_directory",
  "branch": "agent/elif-003-inventory",
  "allowed_paths": ["ELIF_AGENT_FACTORY_V1/01_GITHUB_READONLY/**"],
  "permissions": ["read:public_github_metadata", "write:own_branch_only"],
  "forbidden": ["read_secret", "run_untrusted_backend", "auto_merge", "auto_deploy"],
  "expected_artifacts": ["inventory.json", "test_results.json", "draft_pr_url"],
  "human_approval_required": true
}
```

Worker must return: source URLs + commit SHA, modified file list, test invocation and output, known unknowns, draft PR URL, and whether a real external agent actually ran.

## Safety gates

1. Only **public repository metadata** in initial V1. No real legal case files, customer data, payment credentials, or personal data.
2. Do not read tracked `.env` contents or modify protected `ONLINETURKEY_FACTORY` folders `01_ELIF_CORE` and `02_GLOBALPAY`; `07_SHARED_UTILS` is sealed.
3. No unreviewed `npm install`, `node index.js`, shell scripts, outbound shell connections, VPS access, payment operations, government submissions, auto-merge, or live deployment.
4. The suspicious source in `ot-backend-v3` is isolated; security remediation is a **draft** PR #3, not an incident-closure certificate.
5. Offline fixture tests can run independently; scheduled public report generation must be separately enabled by human-reviewed merge and appropriate GitHub Actions settings.
6. No conclusion of "secure", "running", or "tested" without corresponding evidence and links.

## Three implementation reviews (current architecture, not external agent feedback)

**A — GitHub-first:** Lowest operational surface; Actions for public inventory artifact and synthetic tests. Workflow exists only on a feature branch. It does not establish any running scheduled worker until reviewed and enabled.

**B — Antigravity / VS Code / Cursor parallel workspaces:** Best fit for isolated code, QA, and architecture contributors; requires external IDE/tool connection and each agent's explicit permission before execution. GitHub Issues are durable handoff points, not proof that agents started.

**C — n8n / stateful agent framework:** Deferred; more expressive visual queues but introduces secrets, hosts, maintenance, and additional audit scope.

## Real GitHub handoffs

- #3 https://github.com/OnlineElevatorCEO/online-turkey-v2/issues/3
- #4 https://github.com/OnlineElevatorCEO/online-turkey-v2/issues/4
- #5 https://github.com/OnlineElevatorCEO/online-turkey-v2/issues/5
- Dashboard draft PR #2 https://github.com/OnlineElevatorCEO/online-turkey-v2/pull/2
- Security draft PR #3 https://github.com/OnlineElevatorCEO/ot-backend-v3/pull/3

**Current execution proof:** GitHub files and work packages created; no confirmed Cursor, VS Code, Antigravity or Copilot agent worker session in this chat.
