import unittest
from legal_evidence_mvp.engine import Claim, audit_claims

HASH = 'a' * 64

def item(id, value, origin, *, status='VERIFIED', hypothesis=None):
    return Claim(id, 'EVENT-1', 'recorded_date', value, 'DOC-'+id, origin, status, HASH, 'page 1 field date', hypothesis)

class EvidenceAuditTests(unittest.TestCase):
    def test_shared_origin_is_not_multiple_independent_corroboration(self):
        report = audit_claims([item('A','2020-02-06','O1'),item('B','2020-02-06','O1')])
        self.assertEqual(report['findings'][0]['type'], 'SHARED_ORIGIN')
        self.assertEqual(report['findings'][0]['origin_count'], 1)

    def test_independent_agreement_does_not_raise_disagreement(self):
        report = audit_claims([item('A','2020-02-06','O1'),item('B','2020-02-06','O2')])
        self.assertEqual(report['findings'], [])

    def test_conflicting_recorded_values_flagged_not_legal_violation(self):
        report = audit_claims([item('A','2020-02-06','O1'),item('B','2020-07-17','O2')])
        self.assertEqual(report['findings'][0]['type'], 'RECORD_DISAGREEMENT')
        self.assertEqual(report['legal_conclusion'], 'NOT_ASSESSED')

    def test_hypotheses_do_not_mutate_factual_comparison(self):
        report = audit_claims([item('A','2020-02-06','O1'),item('B','2020-07-17','O2',hypothesis='H1')])
        self.assertEqual(report['hypotheses'], 1)
        self.assertEqual(report['findings'], [])

    def test_missing_in_file_is_not_proof_of_nonexistence(self):
        report = audit_claims([item('A','', 'O1',status='MISSING_IN_FILE')])
        self.assertEqual(report['findings'][0]['type'], 'EVIDENCE_REVIEW_REQUIRED')

    def test_invalid_hash_rejected(self):
        with self.assertRaises(ValueError):
            Claim('C','E','date','x','D','O','VERIFIED','bad','page 1')

if __name__ == '__main__':
    unittest.main()
