import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from access_review import review, InventoryError
BASE=Path(__file__).resolve().parents[1]

class EvidenceReviewTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((BASE/'examples/proposed.json').read_text())
    def check(self,data,rule,identity='platform-admin'):
        return next(x for x in review(data)['checks'] if x['rule_id']==rule and x['identity_id']==identity)
    def test_privileged_mfa_absent_is_failure(self):
        self.data['identities'][0]['phishing_resistant_mfa']=False
        self.assertEqual(self.check(self.data,'AE01')['status'],'failed')
    def test_privileged_mfa_unknown_requires_review(self):
        del self.data['identities'][0]['phishing_resistant_mfa']
        self.assertEqual(self.check(self.data,'AE01')['status'],'needs_review')
    def test_nonhuman_owner_absent_and_unknown_are_distinct(self):
        i=self.data['identities'][1];i['owner']=''
        self.assertEqual(self.check(self.data,'AE02',i['id'])['status'],'failed')
        del i['owner']
        self.assertEqual(self.check(self.data,'AE02',i['id'])['status'],'needs_review')
    def test_long_lived_nonhuman_credential_requires_action(self):
        i=self.data['identities'][1];i['credential_type']='long_lived'
        self.assertEqual(self.check(self.data,'AE03',i['id'])['status'],'failed')
    def test_customer_permission_boundary_is_not_inferred(self):
        del self.data['identities'][0]['permission_scope']
        self.assertEqual(self.check(self.data,'AE04')['status'],'needs_review')
    def test_customer_data_reachability_unknown_requires_review(self):
        self.data['identities'][0]['customer_data_access']=None
        self.assertEqual(self.check(self.data,'AE04')['status'],'needs_review')
    def test_dormancy_boundary_and_override(self):
        self.data['identities'][0]['last_used_days_ago']=89
        self.assertEqual(self.check(self.data,'AE05')['status'],'passed')
        self.data['identities'][0]['last_used_days_ago']=90
        self.assertEqual(self.check(self.data,'AE05')['status'],'failed')
        matches=[x for x in review(self.data,91)['checks'] if x['rule_id']=='AE05' and x['identity_id']=='platform-admin']
        self.assertEqual(matches[0]['status'],'passed')
    def test_unapproved_high_impact_agent_is_failure(self):
        i=self.data['identities'][2];i['approval_required']=False
        self.assertEqual(self.check(self.data,'AE06',i['id'])['status'],'failed')
    def test_read_only_agent_does_not_require_action_approval(self):
        i=self.data['identities'][2];i['impact']='read_only'
        self.assertEqual(self.check(self.data,'AE06',i['id'])['status'],'not_applicable')
    def test_agent_dataset_unknown_empty_and_wildcard(self):
        i=self.data['identities'][2]
        for value,expected in [(None,'needs_review'),([],'failed'),(['*'],'failed')]:
            with self.subTest(value=value):
                i['allowed_datasets']=value
                self.assertEqual(self.check(self.data,'AE07',i['id'])['status'],expected)
    def test_revocation_assertion_needs_reference(self):
        self.data['identities'][0]['revocation_test']={'status':'passed'}
        self.assertEqual(self.check(self.data,'AE08')['status'],'needs_review')
    def test_failed_revocation_remains_failure_with_reference(self):
        self.data['identities'][0]['revocation_test']={'status':'failed','evidence_ref':'synthetic:failure'}
        self.assertEqual(self.check(self.data,'AE08')['status'],'failed')
    def test_empty_activity_reference_is_unknown(self):
        self.data['identities'][0]['activity_evidence_ref']='   '
        self.assertEqual(self.check(self.data,'AE09')['status'],'needs_review')
    def test_inactive_access_is_explicitly_excluded(self):
        rows=[x for x in review(self.data)['checks'] if x['identity_id']=='retired-build-connector']
        self.assertTrue(rows and all(x['status']=='not_applicable' for x in rows))
    def test_empty_inventory_cannot_produce_clean_result(self):
        self.data['identities']=[]
        with self.assertRaises(InventoryError):review(self.data)
    def test_malformed_types_are_rejected(self):
        for field,value in [('active','false'),('last_used_days_ago',True),('last_used_days_ago',-1),('permission_scope','scoped-ish'),('owner',[]),('revocation_test',{'status':'yes'})]:
            with self.subTest(field=field,value=value):
                data=copy.deepcopy(self.data);data['identities'][0][field]=value
                with self.assertRaises(InventoryError):review(data)
    def test_duplicate_identity_is_rejected(self):
        self.data['identities'][1]['id']=self.data['identities'][0]['id']
        with self.assertRaises(InventoryError):review(self.data)
    def test_review_does_not_mutate_input(self):
        self.data['identities'][0]['activity_evidence_ref']=' '
        original=copy.deepcopy(self.data);review(self.data)
        self.assertEqual(self.data,original)
    def test_unknown_activity_triggers_fail_on_findings(self):
        self.data['identities'][0]['activity_evidence_ref']=None
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'inventory.json';p.write_text(json.dumps(self.data))
            run=subprocess.run([sys.executable,str(BASE/'access_review.py'),str(p),'--fail-on-findings'],capture_output=True,text=True)
            self.assertEqual(run.returncode,1)
            self.assertEqual(json.loads(run.stdout)['summary']['failed'],0)
            self.assertGreater(json.loads(run.stdout)['summary']['needs_review'],0)
    def test_cli_invalid_input_is_error_not_clean(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'bad.json';p.write_text('{')
            run=subprocess.run([sys.executable,str(BASE/'access_review.py'),str(p)],capture_output=True,text=True)
            self.assertEqual(run.returncode,2)
            self.assertIn('Inventory error',run.stderr)
    def test_fixture_changes_resolve_declared_checks_only(self):
        before=review(json.loads((BASE/'examples/baseline.json').read_text()))
        after=review(self.data)
        self.assertGreater(before['summary']['failed'],0)
        self.assertGreater(before['summary']['needs_review'],0)
        self.assertEqual(after['summary']['failed'],0)
        self.assertEqual(after['summary']['needs_review'],0)
        self.assertIn('not a security',after['interpretation'])
        self.assertNotEqual(before['input_sha256'],after['input_sha256'])

if __name__=='__main__':unittest.main()
