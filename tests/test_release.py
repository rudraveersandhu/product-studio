import contextlib
import io
import json
from pathlib import Path
import re
import subprocess
import struct
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
PLUGIN=ROOT/"plugins/product-studio"
DEMO=ROOT/"examples/weekly-planner-demo"
sys.path.insert(0,str(PLUGIN/"scripts"))
from studio import Studio, STAGES, GATES, read
from economics import calculate

class ReleaseTests(unittest.TestCase):
    def test_manifests_and_skill_layout(self):
        market=read(ROOT/".claude-plugin/marketplace.json")
        self.assertEqual(market["name"],"product-studio-marketplace")
        self.assertTrue(market["owner"]["name"])
        self.assertEqual(len(market["plugins"]),1)
        entry=market["plugins"][0]
        self.assertTrue(entry["source"].startswith("./"))
        self.assertEqual((ROOT/entry["source"]).resolve(),PLUGIN.resolve())
        plugin=read(PLUGIN/".claude-plugin/plugin.json")
        self.assertEqual(plugin["name"],entry["name"])
        self.assertRegex(plugin["version"],r"^\d+\.\d+\.\d+$")
        self.assertEqual(plugin["license"],"MIT")
        skills={p.parent.name:p for p in PLUGIN.glob("skills/*/SKILL.md")}
        self.assertEqual(set(skills),{s["id"] for s in STAGES}|{"studio","founder-bridge"})
        for name,p in skills.items():
            text=p.read_text()
            front=text.split("---",2)[1]
            self.assertRegex(front,rf"(?m)^name: {name}$")
            self.assertRegex(front,r"(?m)^description: .+$")
            self.assertLess(len(text.splitlines()),500)
    def test_listing_icon(self):
        manifest=read(PLUGIN/".claude-plugin/plugin.json")
        self.assertEqual(manifest["icon"],"./.claude-plugin/icon.png")
        icon=PLUGIN/manifest["icon"]
        self.assertLess(icon.stat().st_size,2_000_000)
        with icon.open("rb") as f:
            hdr=f.read(24)
        self.assertEqual(hdr[:8],b"\x89PNG\r\n\x1a\n")
        self.assertEqual(hdr[12:16],b"IHDR")
        w,h=struct.unpack(">II",hdr[16:24])
        self.assertEqual(w,h)
        self.assertTrue(512<=w<=2048)
    def test_standalone_copy_contains_dependencies(self):
        for name in ("scripts/studio.py","scripts/economics.py","references/workflow.json","references/protocol.md","examples/economics-input.json","LICENSE"):
            self.assertTrue((PLUGIN/name).is_file(),name)
        self.assertEqual((ROOT/"LICENSE").read_bytes(),(PLUGIN/"LICENSE").read_bytes())
        self.assertFalse((PLUGIN/".claude-plugin/marketplace.json").exists())
    def test_demo_artifacts_and_approvals(self):
        st=Studio(DEMO)
        st.prior(len(STAGES))
        for g in GATES:
            rec=st.gate_record(g)
            self.assertIsNotNone(rec,g)
            self.assertEqual(rec["decision"],"conditional")
            self.assertIn("DEMO FIXTURE ONLY",rec["confirmation"])
        for i,s in enumerate(STAGES):
            self.assertEqual(st.stage_check(i)["readiness"],"conditional")
            self.assertIn("Fictional demonstration only",st.paths(i)[1].read_text())
        self.assertIn("not-run",st.stage_check(7)["sections"]["results"][0]["details"]["status"])
    def test_demo_financials(self):
        w=DEMO/"product-studio-workspace"
        inp,out=read(w/"economics-input.json"),read(w/"economics-output.json")
        for k,data in inp["scenarios"].items():
            self.assertEqual(calculate(data),out["scenarios"][k]["outputs"])
        self.assertLess(out["scenarios"]["base"]["outputs"]["operating_result"],0)
    def test_demo_feature_traceability(self):
        w=DEMO/"product-studio-workspace"
        features={item["id"] for item in read(w/"04-features.json")["sections"]["features"]}
        prd=read(w/"10-prd.json")["sections"]
        self.assertEqual({item["id"] for item in prd["requirements"]},features)
        mapping=prd["traceability"][0]["details"]["mapping"]
        self.assertEqual({m["feature"] for m in mapping},features)
    def test_cli_status_and_blocking(self):
        cli=[sys.executable,str(PLUGIN/"scripts/studio.py")]
        result=subprocess.run(cli+["--root",str(DEMO),"status"],capture_output=True,text=True,check=True)
        self.assertIn("G4: conditional",result.stdout)
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(cli+["--root",tmp,"init"],capture_output=True,check=True)
            result=subprocess.run(cli+["--root",tmp,"draft","features"],capture_output=True,text=True)
            self.assertNotEqual(result.returncode,0)
            self.assertIn("Brief field missing",result.stderr)
    def test_demo_generator_in_clean_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable,str(ROOT/"tools/build_example.py"),tmp],capture_output=True,check=True)
            st=Studio(tmp)
            self.assertIsNotNone(st.gate_record("G4"))
            result=subprocess.run([sys.executable,str(ROOT/"tools/build_example.py"),tmp],capture_output=True,text=True)
            self.assertNotEqual(result.returncode,0)
            self.assertIn("will not replace",result.stderr)
if __name__=="__main__": unittest.main()
