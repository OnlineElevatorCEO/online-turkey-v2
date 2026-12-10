"""Minimal deterministic, source-aware legal evidence audit. No legal conclusions.

All input must already have passed authorization and document-acquisition checks.
This module only compares structured claims and records provenance links.
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Literal

EvidenceStatus = Literal["VERIFIED", "MISSING_IN_FILE", "UNKNOWN", "CONFLICTED"]


@dataclass(frozen=True)
class Claim:
    claim_id: str
    event_id: str
    subject: str
    value: str
    document_id: str
    source_origin_id: str
    status: EvidenceStatus
    document_sha256: str
    source_location: str
    hypothesis_id: str | None = None

    def __post_init__(self) -> None:
        if not self.claim_id or not self.event_id or not self.document_id:
            raise ValueError("Claim, event and document IDs are required")
        if not self.source_origin_id:
            raise ValueError("An origin ID is mandatory; do not invent independent sources")
        if self.status not in ("VERIFIED", "MISSING_IN_FILE", "UNKNOWN", "CONFLICTED"):
            raise ValueError("Unsupported evidence status")
        if len(self.document_sha256) != 64 or any(c not in '0123456789abcdef' for c in self.document_sha256):
            raise ValueError("Document SHA-256 must be a 64-char lowercase hexadecimal digest")
        if not self.source_location:
            raise ValueError("A page/field reference is required")


def audit_claims(claims: list[Claim]) -> dict:
    """Return factual data-quality flags; never return 'violation' or legal finality."""
    groups: dict[tuple[str, str], list[Claim]] = {}
    for claim in claims:
        groups.setdefault((claim.event_id, claim.subject), []).append(claim)

    findings: list[dict] = []
    for (event_id, subject), group in sorted(groups.items()):
        factual = [c for c in group if c.hypothesis_id is None and c.status == "VERIFIED"]
        sources = {c.source_origin_id for c in factual}
        values = {c.value for c in factual}
        if len(factual) > len(sources):
            findings.append({
                "type": "SHARED_ORIGIN", "event_id": event_id, "subject": subject,
                "documents": len(factual), "origin_count": len(sources),
                "claim_ids": sorted(c.claim_id for c in factual),
                "meaning": "Multiple records trace to fewer stated source origins; not independent corroboration."
            })
        if len(values) > 1:
            findings.append({
                "type": "RECORD_DISAGREEMENT", "event_id": event_id, "subject": subject,
                "values": sorted(values), "claim_ids": sorted(c.claim_id for c in factual),
                "meaning": "Verified source text records disagree; legal effect is not determined."
            })
        if any(c.status in ("MISSING_IN_FILE", "UNKNOWN", "CONFLICTED") for c in group):
            findings.append({
                "type": "EVIDENCE_REVIEW_REQUIRED", "event_id": event_id, "subject": subject,
                "claim_ids": sorted(c.claim_id for c in group if c.status != "VERIFIED"),
                "meaning": "An unavailable or disputed source does not prove an act never occurred."
            })
    return {
        "engine": "legal-evidence-mvp/0.1.0", "claims": len(claims),
        "hypotheses": sum(c.hypothesis_id is not None for c in claims),
        "findings": findings, "legal_conclusion": "NOT_ASSESSED",
        "requires_human_legal_review": True,
    }


def example() -> dict:
    # Synthetic records; a hash alone does not prove provenance or authenticity.
    h = "a" * 64
    claims = [
        Claim("C1", "E1", "finality_date_record", "2020-02-06", "DOC1", "ORIGIN1", "VERIFIED", h, "page 1 field A"),
        Claim("C2", "E1", "finality_date_record", "2020-02-06", "DOC2", "ORIGIN1", "VERIFIED", h, "page 2 field B"),
        Claim("C3", "E1", "finality_date_record", "2020-07-17", "DOC3", "ORIGIN2", "VERIFIED", h, "page 3 field C"),
        Claim("H1", "E1", "notice_validity", "VALID", "DOC4", "ORIGIN3", "UNKNOWN", h, "page 4 field D", "T1_VALID_ASSUMPTION"),
    ]
    return {"inputs": [asdict(c) for c in claims], "report": audit_claims(claims)}


if __name__ == "__main__":
    import json
    print(json.dumps(example(), ensure_ascii=False, indent=2))
