# ELIF Control Center — Read-only GitHub overview (V1)

Open `ops_dashboard/index.html` locally in a browser. It requests **only public metadata** about the six named repositories and their open pull requests.

## Implemented in the draft branch
- Repository search/filter, PR list and draft PR counts.
- Shared **15-minute cache** per origin using localStorage when available (in-memory fallback).
- Manual refresh is also subject to the cache and cooldown. Automatic refresh checks only while page is visible.
- One public repository listing followed by six PR-list requests on a complete refresh (**7 requests**, sequential PR fetches).
- `X-RateLimit-Remaining`, `X-RateLimit-Reset` and `Retry-After` headers are read when supplied; `401`, `403`, or `429` causes a cooldown and no fast retry.
- Cached data is labeled **stale** after failed requests. Cached data is not claimed to be live agent telemetry.
- Best-effort short-lived cross-tab lease suppresses duplicate refreshes, **not** a transactional lock. Private mode and browsers with disabled localStorage may not coordinate tabs.
- No API token, file-upload access, legal case data, shells, backend actions, merge or deployment.

## Limits and next tests
- **ETag / If-None-Match / 304 handling is NOT implemented.** A future server-side cache is not implemented.
- **End-to-end browser/network testing has NOT been performed.** Repository-only static checks are not an E2E test.
- The per-origin browser cache is not shared among separate users, browsers or devices. GitHub API quotas can still be exhausted across an IP.
- Public API data only; private repositories are not supported.
- For PR lists with exactly 100 items, page counts are treated as incomplete rather than silently assuming completeness.
- On a quota response the code reads headers when available; exact header visibility may depend on browser CORS policy. A fallback cooldown is used if a reset time is unavailable.

## Suggested manual test matrix (pending)
1. One tab / successful responses: confirm exactly seven GETs and correct counts.
2. Refresh immediately after load: no additional network requests.
3. Two same-origin tabs: cached data reused; note best-effort lease race.
4. 401/403/429 with reset header: show retry time; no automatic busy loop.
5. API failure after prior success: show stale label and old timestamp.
6. No localStorage: data should display with limited tab coordination.
7. Hidden tab: do not periodically refresh; active tab may refresh after 15 minutes.
8. Empty PR list: show zero only after complete successful response.
9. Offline and invalid API JSON: visible error, no fabricated values.

## Security notes
A separate draft security PR exists in `ot-backend-v3` for obfuscated command execution. Do **not** run unreviewed dependencies or the suspicious backend. The viewer does not touch that repository's source or `.env` files.

**Status:** Proposed feature branch / draft PR only. No GitHub Pages, live server, production rollout, or autonomous agents. Human review is required before merge or publication.
