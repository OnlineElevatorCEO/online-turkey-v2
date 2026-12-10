#!/usr/bin/env python3
"""ELIF V1: read-only, seven-request public GitHub inventory.

No third-party packages; does not execute repo code, read secrets, write GitHub,
merge PRs, or deploy. Live mode is opt-in.
"""
from __future__ import annotations
import argparse
import datetime as dt
import json
import urllib.error
import urllib.request
from pathlib import Path

OWNER = "OnlineElevatorCEO"
REPOS = (
    "ot-backend", "online-turkey-complete", "online-turkey-v2",
    "ot-frontend", "ot-backend-v3", "ONLINETURKEY_FACTORY"
)
API = "https://api.github.com/"
MAX_REQUESTS = 7

class InventoryError(RuntimeError):
    pass

class PublicGitHubClient:
    """Strict allowlist; one inventory run issues at most seven GET requests."""
    def __init__(self):
        self.requests = 0

    def __call__(self, path: str):
        if self.requests >= MAX_REQUESTS:
            raise InventoryError("Request ceiling reached")
        allowed = "users/" + OWNER + "/repos?per_page=100&type=owner"
        repo_paths = {
            "repos/" + OWNER + "/" + repo + "/pulls?state=open&per_page=100"
            for repo in REPOS
        }
        if path != allowed and path not in repo_paths:
            raise InventoryError("Not an allowlisted public metadata endpoint")
        self.requests += 1
        request = urllib.request.Request(
            API + path, headers={"Accept": "application/vnd.github+json",
                                  "User-Agent": "ELIF-readonly-inventory-v1"})
        try:
            with urllib.request.urlopen(request, timeout=15) as response:
                remaining = response.headers.get("X-RateLimit-Remaining")
                if remaining == "0":
                    raise InventoryError("GitHub rate limit reached")
                return json.load(response)
        except urllib.error.HTTPError as exc:
            if exc.code in (401, 403, 429):
                raise InventoryError("GitHub access/rate limit HTTP " + str(exc.code)) from exc
            raise InventoryError("GitHub API HTTP " + str(exc.code)) from exc

def build_inventory(fetch):
    listing = fetch("users/" + OWNER + "/repos?per_page=100&type=owner")
    if not isinstance(listing, list):
        raise InventoryError("Invalid repository response")
    selected = {r.get("name", "").lower(): r for r in listing if isinstance(r, dict)}
    if any(repo.lower() not in selected for repo in REPOS):
        raise InventoryError("Not all six public repositories returned; refusing partial totals")
    rows = []
    for repo in REPOS:
        detail = selected[repo.lower()]
        pulls = fetch("repos/" + OWNER + "/" + repo + "/pulls?state=open&per_page=100")
        if not isinstance(pulls, list) or len(pulls) >= 100:
            raise InventoryError("Invalid or potentially paginated PR list: " + repo)
        rows.append({
            "repository": repo,
            "default_branch": detail.get("default_branch") or "unknown",
            "visibility": "public",
            "open_pull_requests": len(pulls),
            "draft_pull_requests": sum(bool(p.get("draft")) for p in pulls),
            "pull_requests": [{
                "number": p.get("number"),
                "draft": bool(p.get("draft")),
                "url": p.get("html_url")
            } for p in pulls if isinstance(p, dict)],
            "runtime_status": "not_verified",
            "workflow_count": None,
            "security_status": "not_fully_audited"
        })
    return {
        "schema": "elif.inventory.v1",
        "source": "public GitHub REST metadata, read-only",
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "request_budget": MAX_REQUESTS,
        "repositories": rows,
        "live_agents_verified": None,
        "production_deployments_verified": None,
        "security_reference": "https://github.com/OnlineElevatorCEO/ot-backend-v3/pull/3",
        "approval_required": True,
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true",
                        help="Allow seven public GitHub GET requests. No code execution.")
    parser.add_argument("--output", default="reports/inventory.json")
    args = parser.parse_args()
    if not args.live:
        parser.error("Live mode must be explicit; for tests use unittest mock fixtures")
    result = build_inventory(PublicGitHubClient())
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Wrote read-only inventory: " + str(output))

if __name__ == "__main__":
    main()
