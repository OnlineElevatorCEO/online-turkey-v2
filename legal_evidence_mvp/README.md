# Legal Evidence MVP — isolated prototype

A Python standard-library-only, **offline and factual** evidence consistency audit. It is intentionally separate from the marketplace, payments, and protected ELIF CORE components.

## What it does

- Stores document origin IDs separately from claim IDs and document IDs.
- Flags repetitions derived from the same declared origin (not independent confirmation).
- Flags differing recorded values for the same **event and subject**.
- Separates hypothetical inputs from verified source-text claims.
- Treats missing-in-file/unknown/conflicted evidence as needing review; it does not assert that the originating institution lacks the document.
- Emits no legal determination; every report requires human legal review.

## Limits

This is **not** UDF/PDF ingestion, OCR, legal-deadline computation, authentication, legal research, source authenticity checking, or a court-ready report. The mock provenance ID must be verified by an authorized reviewer. SHA-256 is an integrity indicator only, not proof of authenticity. The synthetic dates are not legal conclusions. Never place personal case records or credentials in this repository.

## Test locally

From the **repository root**:

```bash
python -m unittest discover -s legal_evidence_mvp/tests -v
python -m legal_evidence_mvp.engine
```

## Next steps

Add an authorized, read-only document-acquisition layer; source-region references and OCR review; norm-version lookups; audit log; per-case access control; and jurisdiction-specific legal-review workflow. Protected systems must not be changed.
