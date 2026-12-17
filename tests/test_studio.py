import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from types import SimpleNamespace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plugins"/"product-studio"/"scripts"))
from studio import Studio, IDS, STAGES, GATES, atomic, read
from economics import calculate

class Workflow(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.st=Studio(self.tmp.name)
        self.quiet=contextlib.redirect_stdout(io.StringIO())
        self.quiet.__enter__()
        self.addCleanup(self.quiet.__exit__,None,None,None)
        self.st.init()
        atomic(self.st.brief,dict(product_name="Test",idea="Test a product",product_types=["mobile"],audience="unknown",geography="unknown",resources="unknown",current_state="concept",constraints="unknown"))
    def complete(self,i, readiness="ready"):
        self.st.draft(i,False)
        jp,mp=self.st.paths(i)
        d=read(jp); d["readiness"]=readiness; d["risks"]=["Test fixture, not real evidence"]
        for j,k in enumerate(STAGES[i]["sections"]):
            d["sections"][k]=[dict(id=f"test-{j}",statement="Synthetic test fixture",kind="hypothesis",confidence="low",source_ids=[],details={"test":"fixture"})]
        atomic(jp,d); mp.write_text("Fixture report")
        self.st.stage_check(i)
    def approve(self,g,decision="approved",condition=None):
        self.st.approve(SimpleNamespace(gate=g,fingerprint=self.st.gate_fingerprint(g),decision=decision,confirmation="TEST FIXTURE: explicit human approval",condition=condition or []))
    def test_all_gates_and_staleness(self):
        for i in range(len(IDS)):
            self.complete(i)
            for g in GATES:
                if self.st.gate_index(g)==i:
                    if i+1<len(IDS):
                        with self.assertRaises(ValueError): self.st.draft(i+1,False)
                    self.approve(g)
        self.assertTrue(self.st.gate_record("G4"))
        self.st.paths(0)[1].write_text("Changed")
        self.assertIsNone(self.st.gate_record("G1"))
        with self.assertRaises(ValueError): self.st.stage_check(1)
    def test_source_check(self):
        self.complete(0)
        jp,_=self.st.paths(0); d=read(jp); d["sections"]["problem"][0]["kind"]="observed"; atomic(jp,d)
        with self.assertRaisesRegex(ValueError,"Evidence required"): self.st.stage_check(0)
    def test_conditional(self):
        for i in range(3): self.complete(i,"conditional" if i==0 else "ready")
        with self.assertRaises(ValueError): self.approve("G1")
        self.approve("G1","conditional",["Test real customers"])
        self.st.draft(3,False)
    def test_wrong_hash(self):
        for i in range(3): self.complete(i)
        with self.assertRaisesRegex(ValueError,"Fingerprint changed"):
            self.st.approve(SimpleNamespace(gate="G1",fingerprint="bad",decision="approved",confirmation="test",condition=[]))
    def test_init_preserves(self):
        b=read(self.st.brief); self.st.init(); self.assertEqual(read(self.st.brief),b)
    def test_empty_condition_rejected(self):
        for i in range(3): self.complete(i)
        with self.assertRaisesRegex(ValueError,"nonempty condition"):
            self.approve("G1","conditional",["  "])
    def test_reapproval_invalidates_later_gate(self):
        for i in range(6):
            self.complete(i)
            if i == 2: self.approve("G1")
        self.approve("G2")
        self.assertIsNotNone(self.st.gate_record("G2"))
        self.approve("G1","conditional",["new evidence needed"])
        self.assertIsNone(self.st.gate_record("G2"))
    def test_draft_refuses_symlink(self):
        _, mp=self.st.paths(0)
        target=Path(self.tmp.name)/"outside.md"
        mp.symlink_to(target)
        with self.assertRaisesRegex(ValueError,"symlink"):
            self.st.draft(0,False)
        self.assertFalse(target.exists())
    def test_synthetic_source_cannot_support_observation(self):
        self.complete(0)
        jp,_=self.st.paths(0)
        d=read(jp)
        d["sources"]=[dict(id="S",type="synthetic",locator="example",date="2026-01-01",note="simulated")]
        d["sections"]["problem"][0].update(kind="observed",source_ids=["S"])
        atomic(jp,d)
        with self.assertRaisesRegex(ValueError,"non-synthetic"):
            self.st.stage_check(0)
    def test_economics(self):
        base=dict(active_accounts=1000,paid_conversion=.1,revenue_per_payer=100,refund_fraction=0,fee_fraction=.1,variable_cost_per_active=1,variable_cost_per_payer=10,fixed_monthly_cost=2000,acquisition_monthly_cost=1000)
        r=calculate(base); self.assertEqual(r["contribution"],7000); self.assertEqual(r["operating_result"],4000); self.assertEqual(r["break_even_active_accounts"],429)
        self.assertIsNone(calculate(dict(base,paid_conversion=0))["break_even_active_accounts"])
        with self.assertRaises(ValueError): calculate(dict(base,paid_conversion=1.2))
if __name__=="__main__": unittest.main()
