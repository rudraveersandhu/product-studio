#!/usr/bin/env python3
"""Local, standard-library workspace manager. No network or application writes."""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile

CONFIG = json.loads((Path(__file__).resolve().parents[1] / "references/workflow.json").read_text())
STAGES = CONFIG["stages"]
IDS = [s["id"] for s in STAGES]
GATES = CONFIG["gates"]
KINDS = {"observed", "sourced", "founder", "derived", "hypothesis", "synthetic", "unknown"}
TYPES = {"primary", "secondary", "interview", "measurement", "founder", "repository", "synthetic", "calculation"}
BRIEF = dict(product_name="", idea="", product_types=[], audience="unknown", geography="unknown",
             resources="unknown", current_state="unknown", constraints="unknown")
def read(path):
    if path.is_symlink():
        raise ValueError(f"Refusing symlink: {path}")
    return json.loads(path.read_text(encoding="utf-8"))
def atomic(path, obj):
    if path.is_symlink():
        raise ValueError(f"Refusing symlink: {path}")
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
            temp = Path(f.name)
            json.dump(obj, f, indent=2, ensure_ascii=False, allow_nan=False)
            f.write("\n")
        os.replace(temp, path)
    finally:
        if temp is not None and temp.exists():
            temp.unlink()
def nonempty(v):
    return isinstance(v, str) and bool(v.strip())

class Studio:
    def __init__(self, root):
        root = Path(root).expanduser().resolve(strict=True)
        if not root.is_dir():
            raise ValueError("Root must be an existing directory.")
        self.w = root / "product-studio-workspace"
        self.brief = self.w / "brief.json"
        self.log = self.w / "approvals.json"
        if self.w.is_symlink():
            raise ValueError("Workspace cannot be a symlink.")
    def init(self):
        self.w.mkdir(exist_ok=True)
        for path, val in [(self.brief, BRIEF), (self.log, [])]:
            if path.is_symlink():
                raise ValueError(f"Refusing symlink: {path}")
            if not path.exists():
                atomic(path, val)
        print(self.w)
    def paths(self, i):
        stem = f"{i+1:02d}-{IDS[i]}"
        return self.w / (stem + ".json"), self.w / (stem + ".md")
    def fingerprint(self, stop):
        h = hashlib.sha256()
        for p in [self.brief] + [p for i in range(stop) for p in self.paths(i)]:
            if p.is_symlink() or not p.is_file():
                raise ValueError(f"Missing or unsafe artifact: {p.name}")
            h.update(p.name.encode() + b"\0" + hashlib.sha256(p.read_bytes()).digest())
        return h.hexdigest()
    def brief_check(self):
        b = read(self.brief)
        if not isinstance(b, dict):
            raise ValueError("Brief must be an object.")
        for k in BRIEF:
            if k == "product_types":
                if not isinstance(b.get(k), list) or not b[k] or any(x not in ("mobile", "saas", "ai", "other") for x in b[k]):
                    raise ValueError("Set product_types to one or more of mobile, saas, ai, other.")
            elif not nonempty(b.get(k)):
                raise ValueError(f"Brief field missing: {k}")
        if b["idea"].lower() == "unknown" or b["product_name"].lower() == "unknown":
            raise ValueError("Provide at least a working name and product idea.")
    def stage_check(self, i):
        self.brief_check()
        jp, mp = self.paths(i)
        if jp.is_symlink() or mp.is_symlink():
            raise ValueError("Unsafe artifact symlink.")
        d = read(jp)
        if not isinstance(d, dict) or d.get("schema_version") != 1 or d.get("stage") != IDS[i]:
            raise ValueError("Wrong stage or schema.")
        if d.get("dependency_fingerprint") != self.fingerprint(i):
            raise ValueError("Stale upstream inputs; review and refresh stage.")
        if d.get("readiness") not in ("conditional", "ready"):
            raise ValueError("Stage still draft; set conditional or ready after review.")
        if not mp.is_file() or not mp.read_text(encoding="utf-8").strip() or "STUDIO_DRAFT_TEMPLATE" in mp.read_text(encoding="utf-8"):
            raise ValueError("Markdown report missing or still a template.")
        if not isinstance(d.get("risks"), list) or not d["risks"] or any(not nonempty(r) for r in d["risks"]):
            raise ValueError("Record risks or explicitly state none identified.")
        sources = d.get("sources")
        if not isinstance(sources, list):
            raise ValueError("sources must be a list.")
        lookup = {}
        for s in sources:
            if not isinstance(s, dict) or any(not nonempty(s.get(k)) for k in ("id","type","locator","date","note")):
                raise ValueError("Invalid source fields.")
            if s["id"] in lookup or s["type"] not in TYPES:
                raise ValueError("Duplicate source or invalid type.")
            dt.date.fromisoformat(s["date"])
            lookup[s["id"]] = s["type"]
        sections = d.get("sections")
        if not isinstance(sections, dict):
            raise ValueError("sections must be an object.")
        used = set()
        for key in STAGES[i]["sections"]:
            rows = sections.get(key)
            if not isinstance(rows, list) or not rows:
                raise ValueError(f"Empty required section: {key}")
            for r in rows:
                if not isinstance(r, dict) or any(not nonempty(r.get(k)) for k in ("id", "statement", "kind", "confidence")):
                    raise ValueError(f"Incomplete claim in {key}")
                if r["id"] in used or r["kind"] not in KINDS or r["confidence"] not in ("low","medium","high"):
                    raise ValueError(f"Duplicate ID or invalid kind/confidence: {r['id']}")
                used.add(r["id"])
                refs = r.get("source_ids")
                if not isinstance(refs, list) or any(not isinstance(x,str) or x not in lookup for x in refs):
                    raise ValueError(f"Broken source reference: {r['id']}")
                details = r.get("details")
                if not isinstance(details, dict) or not details:
                    raise ValueError(f"Missing structured details: {r['id']}")
                if r["kind"] in ("observed","sourced","founder","derived") and not refs:
                    raise ValueError(f"Evidence required: {r['id']}")
                if r["kind"] == "founder" and "founder" not in [lookup[x] for x in refs]:
                    raise ValueError("Founder claim requires founder source.")
                if r["kind"] in ("observed","sourced") and not any(lookup[x] not in ("synthetic","calculation","founder") for x in refs):
                    raise ValueError("Observed/sourced claim needs non-synthetic evidence.")
        return d
    def gate_index(self, gate):
        return IDS.index(GATES[gate]["after"])
    def gate_fingerprint(self, gate):
        idx = self.gate_index(gate)
        earlier = [self.gate_record(g) for g in GATES if self.gate_index(g)<idx]
        payload = [self.fingerprint(idx+1), earlier]
        return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    def gate_record(self, gate):
        digest = self.gate_fingerprint(gate)
        for item in reversed(read(self.log)):
            if item["gate"] == gate:
                return item if item["fingerprint"] == digest else None
        return None
    def prior(self, i):
        for j in range(i):
            self.stage_check(j)
            for gate in GATES:
                if self.gate_index(gate)==j and not self.gate_record(gate):
                    raise ValueError(f"{gate} approval required after {IDS[j]}.")
    def draft(self, i, refresh):
        self.brief_check()
        self.prior(i)
        jp, mp = self.paths(i)
        if jp.is_symlink() or mp.is_symlink():
            raise ValueError("Unsafe artifact symlink.")
        if jp.exists():
            if refresh:
                d = read(jp)
                d["dependency_fingerprint"] = self.fingerprint(i)
                d["readiness"] = "draft"
                atomic(jp,d)
            else:
                print(f"Preserved {jp.name}; edit only with consent.")
        else:
            atomic(jp, {"schema_version":1,"stage":IDS[i],"dependency_fingerprint":self.fingerprint(i),
                        "readiness":"draft","sources":[],"risks":[],
                        "sections":{k:[] for k in STAGES[i]["sections"]}})
        if not mp.exists():
            mp.write_text("# "+STAGES[i]["title"]+"\n\nSTUDIO_DRAFT_TEMPLATE — replace with report.\n", encoding="utf-8")
        print(jp, mp, sep="\n")
    def gate(self, gate):
        idx = self.gate_index(gate)
        self.prior(idx)
        self.stage_check(idx)
        fingerprint = self.gate_fingerprint(gate)
        print(f"{gate}: {GATES[gate]['title']}\nFingerprint: {fingerprint}")
        flags = [IDS[i] for i in range(idx+1) if self.stage_check(i)["readiness"] == "conditional"]
        print("Conditional stages:", ", ".join(flags) or "none")
        record = self.gate_record(gate)
        print("Existing approval:", record["decision"] if record else "pending")
        if record and record["conditions"]:
            print("Conditions:", "; ".join(record["conditions"]))
        return fingerprint
    def approve(self, args):
        actual = self.gate(args.gate)
        if actual != args.fingerprint:
            raise ValueError("Fingerprint changed; present gate again for new confirmation.")
        if not nonempty(args.confirmation):
            raise ValueError("Human confirmation required.")
        if args.decision not in ("approved", "conditional"):
            raise ValueError("Invalid decision.")
        if args.decision=="conditional" and (not args.condition or any(not nonempty(c) for c in args.condition)):
            raise ValueError("Conditional approval needs at least one nonempty condition.")
        if args.decision=="approved" and args.condition:
            raise ValueError("Use conditional decision with conditions.")
        idx = self.gate_index(args.gate)
        if args.decision=="approved" and any(self.stage_check(i)["readiness"]=="conditional" for i in range(idx+1)):
            raise ValueError("At least one stage is conditional: record conditional gate with explicit blockers.")
        if args.decision=="approved" and any(self.gate_record(g)["decision"]=="conditional" for g in GATES if self.gate_index(g)<idx):
            raise ValueError("Earlier conditional approval is still active: resolve/reapprove earlier gate or keep conditional.")
        log = read(self.log)
        log.append({"gate":args.gate,"fingerprint":actual,"decision":args.decision,
                    "confirmation":args.confirmation,"conditions":args.condition,
                    "recorded_at":dt.datetime.now(dt.timezone.utc).isoformat()})
        atomic(self.log,log)
        print("Recorded planning decision only.")
    def status(self):
        if not self.brief.exists():
            print("Workspace not initialized; run init.")
            return
        try:
            self.brief_check()
        except (ValueError,OSError) as e:
            print(f"Brief incomplete: {e}")
            return
        blocked = False
        for i, stage in enumerate(STAGES):
            jp,mp = self.paths(i)
            if blocked:
                print(f"{i+1:02d} {stage['id']}: blocked ({'existing' if jp.exists() else 'not started'})")
                continue
            try:
                self.stage_check(i)
            except (ValueError,OSError,TypeError,KeyError) as e:
                print(f"{i+1:02d} {stage['id']}: {'incomplete/stale' if jp.exists() else 'not started'} — {e}")
                blocked=True
                continue
            print(f"{i+1:02d} {stage['id']}: checked")
            for g in GATES:
                if self.gate_index(g)==i:
                    rec=self.gate_record(g)
                    print(f"  {g}: {rec['decision'] if rec else 'pending'}")
                    if rec and rec["conditions"]:
                        print("  Conditions: "+"; ".join(rec["conditions"]))
                    if not rec:
                        blocked=True
        if not blocked:
            print("All stages and gates recorded; review conditions before implementation.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",default=".")
    sub=p.add_subparsers(dest="cmd",required=True)
    for c in ("init","status"):
        sub.add_parser(c)
    for c in ("draft","check"):
        s=sub.add_parser(c); s.add_argument("stage",choices=IDS)
        if c=="draft": s.add_argument("--refresh",action="store_true")
    s=sub.add_parser("gate"); s.add_argument("gate",choices=GATES)
    s=sub.add_parser("approve"); s.add_argument("gate",choices=GATES)
    s.add_argument("--fingerprint",required=True); s.add_argument("--decision",choices=("approved","conditional"),required=True)
    s.add_argument("--confirmation",required=True); s.add_argument("--condition",action="append",default=[])
    a=p.parse_args()
    try:
        st=Studio(a.root)
        if a.cmd=="init": st.init()
        elif a.cmd=="status": st.status()
        elif a.cmd=="draft": st.draft(IDS.index(a.stage),a.refresh)
        elif a.cmd=="check":
            i=IDS.index(a.stage); st.prior(i); st.stage_check(i); print("Structural check passed:",a.stage)
        elif a.cmd=="gate": st.gate(a.gate)
        elif a.cmd=="approve": st.approve(a)
    except (OSError,ValueError,KeyError,TypeError) as e:
        print(f"Error: {e}",file=sys.stderr); return 1
    return 0
if __name__=="__main__":
    sys.exit(main())
