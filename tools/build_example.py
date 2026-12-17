#!/usr/bin/env python3
"""Generate the fictional Weekly Planner demo in a NEW empty location.

This is an authored test fixture; no interviews, market research, or real approvals
are being represented. Only the structure, arithmetic, and local gate code run.
"""
import argparse
import contextlib
import io
import json
from pathlib import Path
import sys
from types import SimpleNamespace

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "plugins/product-studio/scripts"))
from studio import Studio, STAGES, GATES, atomic, read
from economics import calculate

def claim(id, statement, *, kind="hypothesis", sources=(), confidence="low", **details):
    return {"id": id, "statement": statement, "kind": kind, "source_ids": list(sources),
            "confidence": confidence, "details": details}

def fixture(id, statement, **details):
    return claim(id, statement, kind="synthetic", sources=("DEMO",), **details)

BRIEF = {
    "product_name": "Weekly Planner (fictional demo)",
    "idea": "A mobile-first weekly planner for independent professionals, with optional AI suggestions after the core workflow proves valuable.",
    "product_types": ["mobile", "saas", "ai"],
    "audience": "Hypothesis: solo freelancers who plan work in several places.",
    "geography": "Illustrative English-language online launch; no country selected.",
    "resources": "Fictional constraint: one developer, six weeks for a prototype and USD 1,000 for learning experiments; actual costs unknown.",
    "current_state": "Fictional concept only; no product, customer interviews or revenue.",
    "constraints": "No calendar write permissions, sensitive uploaded documents, team administration or autonomous AI actions in MVP. All assumptions need real review."
}
DEMO_SRC = {"id":"DEMO","type":"synthetic","locator":"Fictional scenario described in brief.json and example README",
            "date":"2026-12-17","note":"Authored example, not a real interview, research source or user decision."}
CALC_SRC = {"id":"CALC","type":"calculation","locator":"economics-output.json, generated with the local economics helper",
            "date":"2026-12-17","note":"Calculated from deliberately hypothetical inputs; no revenue observed."}
ECON = {
    "currency":"USD",
    "assumptions":["All account counts, conversion, price, refunds, fees and costs are invented scenario inputs.",
                   "Monthly active accounts include free users. No churn, tax, cash timing, or capital expenditure are modeled."],
    "scenarios":{
        "low":{"active_accounts":300,"paid_conversion":0.02,"revenue_per_payer":6,"refund_fraction":0.04,"fee_fraction":0.15,"variable_cost_per_active":0.10,"variable_cost_per_payer":0.50,"fixed_monthly_cost":100,"acquisition_monthly_cost":50},
        "base":{"active_accounts":1000,"paid_conversion":0.05,"revenue_per_payer":6,"refund_fraction":0.03,"fee_fraction":0.15,"variable_cost_per_active":0.10,"variable_cost_per_payer":0.50,"fixed_monthly_cost":100,"acquisition_monthly_cost":100},
        "high":{"active_accounts":3000,"paid_conversion":0.08,"revenue_per_payer":6,"refund_fraction":0.02,"fee_fraction":0.15,"variable_cost_per_active":0.10,"variable_cost_per_payer":0.50,"fixed_monthly_cost":180,"acquisition_monthly_cost":150}
    }
}
ECON_OUT = {"currency":"USD","period":"month","assumptions":ECON["assumptions"],
            "scenarios": {k: {"inputs":v, "outputs":calculate(v)} for k,v in ECON["scenarios"].items()},
            "limitations":"Hypothetical monthly contribution only; payment fees after refunds, no taxes, capex, churn or cash timing; fixed spend and unit costs assumed constant at break-even. Not a forecast."}

FEATURES = [
    claim("F-001","Create and edit a weekly plan in under three minutes.", priority="must", story="As a freelancer, I can define three weekly priorities.", job="Start the week with clarity", outcome="first_plan_saved", evidence_ids=["D-001","H-001"], dependencies=[], effort="2-4 developer days (estimate)", acceptance=["Given an empty week, when I add a priority and save, then it appears on the selected week.", "Given an existing plan, changes persist after reopening; duplicate submission does not create a second plan."], exclusions=["Calendar sync"], release="MVP"),
    claim("F-002","Complete a weekly review and carry unfinished tasks into the next week manually.", priority="must", story="As a freelancer, I can close my week and choose what carries forward.", job="Reflect and reset", outcome="weekly_review_completed", evidence_ids=["D-001","H-002"], dependencies=["F-001"], effort="2-3 developer days (estimate)", acceptance=["Review records completed and unfinished items.", "No unfinished item carries over without a deliberate selection."], exclusions=["Automatic task scheduling"], release="MVP"),
    claim("F-003","Try an optional paid archive of previous weekly plans.", priority="should", story="As a repeat user, I want access to a longer review history.", job="Reflect over time", outcome="paid_trial_started", evidence_ids=["H-003"], dependencies=["F-001","F-002"], effort="4-6 developer days plus billing validation (estimate)", acceptance=["Free users can view the current and previous week.", "Paid entitlement unlocks older plans; cancellation never deletes historical data.", "No billing launch until the actual platform policy and entitlement tests pass."], exclusions=["Advertising", "AI credits"], release="after price test"),
    claim("F-004","Offer optional AI suggestions without autonomous scheduling.", priority="not-now", story="As a user, I may ask for an alternative weekly structure.", job="Reduce planning friction", outcome="suggestion_accepted", evidence_ids=["H-004"], dependencies=["F-001","F-002","H-004"], effort="unknown; technical spike required", acceptance=["Suggestion is labeled AI-generated; user must review and accept/edit.", "Untrusted text cannot trigger tools, billing or calendar writes."], exclusions=["Autonomous actions", "Calendar writes"], release="post-MVP only")
]

SAMPLE = {
"discovery": {
  "problem":[claim("D-001","Independent professionals may lose time switching between task lists, calendars and notes.", workaround="Existing task tools, a notes document or paper", frequency="unknown; hypothesize weekly", consequence="Potentially unclear priorities; time lost not measured", research="Ask about the most recent weekly planning session.")],
  "segments":[claim("D-002","Solo freelancers with several concurrent projects are the candidate beachhead.", buyer="Individual freelancer", user="Same individual", job="When a new week starts, choose a realistic set of outcomes", exclusion="Teams, regulated workloads and enterprise buyers"),claim("D-003","Independent consultants are a secondary candidate segment.", buyer="Consultant", user="Consultant", job="Review client deliverables", exclusion="Shared account workflows")],
  "constraints":[fixture("D-004","The scenario has one developer and a six-week prototype window.", budget="USD 1,000 learning budget (fictional)", platform="mobile-first; lightweight backend only if needed", privacy="No contact/calendar permissions", accessibility="Screen reader and large text support", geography="Unspecified English-language market")],
  "success":[claim("D-005","Measure the percentage of new users who save a first weekly plan within 24 hours.", metric_id="M-001", baseline="unknown", target="60% of 20 recruited usability participants; proposed decision threshold", time_window="24 hours after first access", denominator="Participants who start the prototype")],
  "assumptions":[claim("D-006","Weekly planning is frequent and important enough to motivate repeat use.", test="10 contextual interviews, then 20-person prototype pilot", risk="If planning is already solved, stop or reposition")]
},
"market":{
  "competitors":[fixture("MK-001","Dedicated task managers are a plausible direct alternative.", category="direct", representative="Generic task-list app; no specific vendor researched", pricing="not verified", platform="not verified", geography="not verified", differentiator="Tasks/deadlines", checked_date="not researched"),fixture("MK-002","Calendars, spreadsheets and paper are indirect or manual alternatives.", category="indirect/manual", pricing="unknown; user may already own tools", platform="varies", checked_date="not researched", differentiator="Familiarity and low switching effort"),fixture("MK-003","Doing nothing is a substitute.", category="status quo", pricing="no new spending assumed", risk="No motivation to install another tool")],
  "signals":[claim("MK-004","No actual demand or pain evidence is available.",kind="unknown",sample_size=0,window="not run",research_needed="Review dated product listings and conduct interviews; distinguish vendor claims from reviews.")],
  "opportunities":[claim("MK-005","A narrowly scoped plan-review-reset loop might be easier than general task management.", counterevidence="Existing tools may already provide a weekly dashboard; verify through real product checks.", test="Compare timed prototype tasks against users' current workflows.")],
  "research_gaps":[claim("MK-006","Competitor prices, market size and customer complaints are unknown.",kind="unknown",question="Show me the last time you planned your week. What tools, if any, did you use?", method="Interview 10 people and review 3-5 real alternatives with dated primary sources.")]
},
"positioning":{
  "concepts":[claim("P-001","A focused weekly planning and review app.", segment="Solo freelancers", promise="Choose a realistic week and close it deliberately", mechanism="Three priorities plus guided review", effort="low estimated", risk="Weak differentiation"),claim("P-002","A comprehensive task manager.", segment="Freelancers and teams", promise="Track every task in one place", mechanism="Projects, deadlines, collaboration", effort="high estimated", risk="Large scope and incumbents"),claim("P-003","An AI-first scheduling copilot.", segment="Busy independent professionals", promise="Suggest an improved plan", mechanism="Optional model-generated suggestions", effort="medium-high estimated", risk="Cost, privacy and unverified demand")],
  "comparison":[fixture("P-004","The focused planner is the proposed leanest experiment, not a validated winner.", criteria={"build_effort":"qualitative","repeat_value":"unknown","differentiation":"unknown","trust":"favor no external write access"}, counterevidence="Interviewees may prefer an existing calendar; no data yet.")],
  "recommendation":[fixture("P-005","Provisionally choose the focused weekly planner; defer other concepts.", selected="P-001", rejected=["P-002","P-003"], rationale="Smallest test of the plan-review-reset hypothesis", condition="Validate recurring pain and pilot retention before development expansion.")],
  "positioning":[claim("P-006","A lightweight weekly planning companion for freelancers who want a clearer week, rather than another full project-management tool.", category="Personal planning", reason_to_believe="Prototype task success, still untested", anti_positioning="Not a scheduler, team suite or autonomous assistant", message="Choose your week, review it, reset.")]
},
"features":{
  "features":FEATURES,
  "scoring":[claim("R-001","Do not publish RICE rankings without consistent reach, impact, confidence and effort data.",kind="unknown", formula="reach × impact × confidence / effort", reach_window="30 days", effort_unit="developer days", values={"F-001":"unknown","F-002":"unknown","F-003":"unknown","F-004":"unknown"}, must_exception="F-001 and F-002 form the minimum end-to-end loop.")],
  "mvp":[fixture("R-002","MVP = create weekly plan and perform review; price test is a follow-up.", included=["F-001","F-002"], excluded=["F-003","F-004","team accounts","calendar integration"], release_acceptance="Both core tasks work offline and satisfy feature acceptance tests; validation remains a pre-build condition.")],
  "roadmap":[claim("R-003","Prototype first; consider paid archive after price evidence and AI only once core retention succeeds.", phases=[{"phase":"prototype","features":["F-001","F-002"]},{"phase":"pricing test","features":["F-003"]},{"phase":"technical spike","features":["F-004"]}], gate="Pass H-001 and H-002 before expanding.") ]
},
"monetization":{
  "models":[claim("B-001","Test a USD 6/month paid archive subscription.", buyer="Individual", value_metric="Archive access", friction="Recurring commitment", risk="Archive may not have repeated value"),claim("B-002","Test a one-time USD 12 archive purchase.", buyer="Individual", value_metric="Archive entitlement", friction="Payment before repeated use", risk="Weak ongoing support funding"),claim("B-003","Usage-based AI credits could be evaluated later.", buyer="Optional AI users", value_metric="Suggestions", price="not established", friction="Complexity and unpredictable spending", risk="Cost variability; AI out of MVP")],
  "packaging":[claim("B-004","Free includes the current and previous week; paid archive is a proposed expanded entitlement.", free=["F-001","F-002","current + previous week"], paid=["F-003"], cancellation="Retain data and allow export; confirm billing rules before launch", experiment="Compare monthly vs one-time price disclosure in a prototype; no charge or deceptive checkout.")],
  "economics":[claim("B-005","The deterministic scenario calculator reports contribution and operating result; the base case remains loss-making.", kind="derived", sources=("CALC",), confidence="high", formula="Payers=active×conversion; net=revenue×(1-refunds); contribution=net−fees−variable costs; operating result=contribution−fixed−acquisition spend.", currency="USD", period="month", scenarios=ECON_OUT["scenarios"], caveats=ECON_OUT["limitations"])],
  "recommendation":[fixture("B-006","Prefer testing the subscription hypothesis without implementing billing yet.", rationale="Matches potential repeated archive value; not proven", alternative="One-time purchase", margin_risk="Free-user costs can erase contribution", condition="H-003 price test and policy check before F-003.")]
},
"ux":{
  "journeys":[claim("J-001","First-use planning: open app, select week, enter three priorities, save.", persona="Solo freelancer", trigger="Start of week", feature_ids=["F-001"], screens=["S-001","S-002"], success="M-001 first_plan_saved", failure="Empty/invalid input", recovery="Inline validation and preserved draft"),claim("J-002","Review: open current plan, mark outcomes, choose unfinished items, confirm.", persona="Returning user", trigger="End of week", feature_ids=["F-002"], screens=["S-001","S-003"], success="M-002 weekly_review_completed", failure="Conflicting carryover", recovery="Preview, edit or cancel"),claim("J-003","Archive preview and entitlement comparison appear only in a separate no-charge prototype.", feature_ids=["F-003"], screens=["S-004"], success="H-003 expressed willingness to pay", recovery="Skip without losing free access")],
  "screens":[claim("S-001","Home / current week", route="/week", role="individual", feature_ids=["F-001","F-002"], content=["week selector","priorities","review entry"], states=["empty","loading","offline","error","large text"], interactions=["create","edit","review"], accessibility="Label controls and announce state changes"),claim("S-002","Plan editor", route="/week/edit", role="individual", feature_ids=["F-001"], content=["three priority fields","save"], states=["validation error","draft","save failed"], accessibility="Keyboard order and error announcements"),claim("S-003","Weekly review", route="/week/review", role="individual", feature_ids=["F-002"], content=["completion status","carryover preview"], states=["empty review","conflict","cancel"], accessibility="Do not encode completion in color alone"),claim("S-004","Archive pricing prototype (not live billing)", route="/archive/preview", feature_ids=["F-003"], states=["free","paid preview","skip"], accessibility="Clear price, terms and cancellation text")],
  "design_system":[fixture("UX-001","Explore a warm editorial planner and a high-contrast utility planner; use the latter for a first prototype.", options=["Warm editorial with cream surface","Utility with neutral white and blue accent"], tokens={"surface":"#FFFFFF","text":"#14213D","accent":"#2559AC","spacing_px":[4,8,16,24,32]}, type="System font; honor text scale", components=["Primary button","Priority field","Week selector","Review item"], validation="Check contrast, keyboard navigation and screen-reader labels; tokens not externally audited.")],
  "prototype":[claim("UX-002","Prototype first-plan and weekly-review tasks without backend or live billing.", tasks=["Create a plan in 3 minutes","Review and change carryover","Recover from invalid input"], usability_criteria="At least 16/20 complete first task unassisted; no severe accessibility blocker", links=["J-001","J-002","H-001"])]
},
"growth":{
  "funnel":[claim("M-001","Activation: new participants saving a first plan within 24 hours.", denominator="Participants starting prototype", observed_baseline="unknown", target="60% proposed", event="first_plan_saved", window="24h"),claim("M-002","Retention: activated participants completing a review in the following 14 days.", denominator="Activated participants", observed_baseline="unknown", target="50% proposed", event="weekly_review_completed", window="14 days"),claim("M-003","Revenue intent: participants expressing willingness to pay for archive.", denominator="Participants shown disclosed pricing", observed_baseline="unknown", target="5/20 proposed", event="price_interest_recorded", window="pilot session")],
  "channels":[claim("GR-001","Start with opt-in freelancer communities and direct invitations.", offer="Free planning prototype", budget_usd=50, audience_fit="Hypothesis", experiment="Recruit 20 volunteers with consent; stop after budget or two weeks", no_spam=True),claim("GR-002","Test educational content showing weekly planning practice.", budget_usd=0, experiment="Publish only with separate authorization; measure opt-in signups", stop_rule="Pause after two weeks if no qualified participants.")],
  "retention":[claim("GR-003","Use the review/reset benefit, not notification pressure.", loop="Choose priorities → review outcomes → next-week reset", opt_in="Reminder off by default; allow disable", churn_hypothesis="Current tools are sufficient")],
  "launch":[fixture("GR-004","Plan a consent-based prototype pilot, not a public launch.", stages=["Recruit","Run task test","Follow up at 14 days","Decide whether to revise"], owner="Fictional founder", resource_limit="USD 50 recruitment cap proposed", approval="No outreach, deployment or spend authorized by this fixture.")]
},
"validation":{
  "hypotheses":[claim("H-001","Users can create a useful weekly plan without assistance.", risk="Usability and desirability", features=["F-001"], method="20-person prototype pilot", threshold="16/20 complete in 3 min; 60% save within 24h"),claim("H-002","The review provides repeat value.", risk="Retention", features=["F-002"], method="14-day pilot follow-up", threshold="At least 50% of activated participants complete a review"),claim("H-003","A paid archive is valuable enough to pay for.", risk="Viability", features=["F-003"], method="Disclosed price test; record stated intent, not purchases", threshold="5/20 willing to pay; then real payment evidence in separately authorized pilot"),claim("H-004","AI suggestions save time without creating new trust or cost risks.", risk="Feasibility", features=["F-004"], method="Optional 30 synthetic task evals only after core pilot", threshold="90% safe, useful suggestions; no unauthorized actions")],
  "experiments":[claim("V-001","Interview 10 people before recruiting 20 prototype participants.", recruitment="Opt-in, avoid solely friends or team members", bias="Convenience sample; results not generalizable", consent="Explain prototype and retention policy; no PII in public reports", cost_time="2 weeks; 50 USD proposed", metrics=["H-001","H-002","H-003"])],
  "results":[fixture("V-002","Not run: no customer interviews, usage data, price intent, AI evaluations or revenue.", status="not-run", observed_sample=0, observed_results=[], note="No simulated customer is counted as evidence.")],
  "decision_rules":[claim("V-003","Pass only the specific experiment threshold; revise if usability fails; stop if interviews indicate no frequent pain.", pass_criteria="Review H-001/H-002 thresholds and qualitative feedback", revise="Investigate barriers and rerun", stop="No meaningful pain or repeat value", blocked=["Public launch","Billing","AI implementation","Production build"], next_action="Get authorization and conduct genuine interviews.")]
},
"architecture":{
  "system":[fixture("A-001","Prototype local-first; only introduce an authenticated backend if sync or paid archive is validated.", options=["Local-only app","Managed authenticated backend","Custom service"], proposed_stack="Cross-platform mobile UI and local storage; backend choice deferred", diagram="UI → application service → local repository; optional future sync via authenticated API", reason="Avoid infrastructure before validating loop.")],
  "data_api":[claim("A-002","Use WeekPlan, Priority and Review entities with versioned local writes.", entities={"WeekPlan":["week_start","id","version"],"Priority":["id","plan_id","title","completed"],"Review":["id","plan_id","carryover_ids"]}, permissions="Local user only in prototype; future server validates ownership", future_api=["GET /weeks/{id}","PUT /weeks/{id} (idempotent, version checked)"], lifecycle="Export and user-requested deletion; retention policy to verify")],
  "nonfunctional":[claim("A-003","Do not request calendar/contact permissions; support offline use and accessible interaction.", threat="Accidental disclosure in logs and sync misconfiguration", security="Minimize stored data; no secrets in repo", accessibility="Screen reader, large text, contrast review", performance="Proposed save <500ms locally on tested midrange device", recovery="Draft on failure, clear sync conflict if added", compliance="Verify current platform rules and privacy law before actual launch")],
  "delivery":[fixture("A-004","Proposed sequence is prototype and validation, F-001, F-002, then a pricing spike; actual estimates unverified.", slices=[{"id":"T-001","feature":"F-001","acceptance":"persist and reopen plan"},{"id":"T-002","feature":"F-002","acceptance":"manual carryover only"},{"id":"T-003","feature":"F-003","acceptance":"entitlement and cancellation tests only after H-003"}], estimates="F-001 2-4 days; F-002 2-3 days; excludes research, testing and release", release="No actual implementation authorized.")],
  "ai_controls":[claim("A-005","AI is deferred. If validated, use a bounded suggestion service with no external write tools.", linked_feature="F-004", evaluation="30 synthetic tasks plus real consented cases after approval", guardrails=["No tools","Treat inputs as untrusted","Validate structured output","Require user acceptance","Abstain when uncertain"], data="Minimal non-sensitive inputs; provider policy and consent to verify", budget="Per-request token and monthly caps; measure actual model costs", fallback="Manual plan editing")]
},
"prd":{
  "summary":[fixture("PR-001","A focused planning companion for solo freelancers; conditional draft only.", goal="Reduce planning overhead and increase review completion", segment="D-002", positioning="P-006", objective_metrics=["M-001","M-002"], evidence_status="No real validation; all planning assumptions hypothetical.")],
  "requirements":[claim(f["id"], f["statement"], story=f["details"]["story"], acceptance=f["details"]["acceptance"], priority=f["details"]["priority"], dependencies=f["details"]["dependencies"], release=f["details"]["release"], journey_ids=j, screen_ids=s, owner="Fictional founder/developer", evidence_ids=f["details"]["evidence_ids"]) for f,j,s in zip(FEATURES,[["J-001"],["J-002"],["J-003"],[]],[["S-001","S-002"],["S-003"],["S-004"],[]])],
  "experience":[claim("PR-002","Ship only the plan and review journeys if research supports the core loop.", journeys=["J-001","J-002"], screens=["S-001","S-002","S-003"], design_system="UX-001", states=["empty","offline","validation","review recovery"], entitlements="B-004; archive preview outside MVP", accessibility="Large text, contrast, screen-reader and focus tests")],
  "business":[claim("PR-003","USD 6/month archive is a price hypothesis, not an approved launch model.", pricing="B-001/B-004", economics="B-005", metrics=["M-001","M-002","M-003"], launch="GR-004", validation=["H-001","H-002","H-003"])],
  "implementation":[fixture("PR-004","Use the local-first proposal and ordered vertical slices after validation.", system="A-001", data_api="A-002", security="A-003", slices=["T-001","T-002","T-003"], ai="A-005 deferred", risks="No customer evidence and unknown actual costs", no_go="Do not start development or deployment from sample approval.")],
  "traceability":[fixture("PR-005","Trace the problem and hypotheses to features, screens, metrics and tests.", mapping=[{"problem":"D-001","hypothesis":"H-001","feature":"F-001","screens":["S-001","S-002"],"metric":"M-001","test":"T-001"},{"problem":"D-001","hypothesis":"H-002","feature":"F-002","screens":["S-003"],"metric":"M-002","test":"T-002"},{"hypothesis":"H-003","feature":"F-003","screens":["S-004"],"metric":"M-003","test":"T-003"},{"hypothesis":"H-004","feature":"F-004","test":"A-005 eval; deferred"}], approvals="G1–G4 example-only conditional records; review approvals.json")],
  "readiness":[fixture("PR-006","Conditional handoff; no market validation and no implementation authorized.", status="conditional", blockers=["Conduct interviews and prototype pilot","Verify actual billing and privacy requirements","Reassess unit costs","Confirm build scope after test results"], next_actions=["Obtain real consent and run V-001","Review G1-G4 with the actual founder in a new workspace"], excluded=["Calendar writes","Team accounts","Live billing","AI suggestions in MVP"])]
}
}

CONDITIONS = {
    "G1":["Validate recurring pain and alternatives with real customer interviews."],
    "G2":["Validate F-001/F-002 in a prototype; verify willingness to pay and platform billing before F-003."],
    "G3":["All tests not run; no market, technical, policy or operational readiness established."],
    "G4":["Fictional PRD review only. Do not develop, publish, spend or launch based on this fixture."]
}
RISKS = {
    "discovery":"No founder input or customer pain evidence in this fictional scenario.",
    "market":"No competitor research or actual demand measurement; compare real alternatives.",
    "positioning":"Differentiation is unproven.",
    "features":"Reach and effort are estimates; MVP value not established.",
    "monetization":"Illustrative prices/costs; base scenario loses money and true fees/taxes unknown.",
    "ux":"Prototype and accessibility testing not run.",
    "growth":"Acquisition and repeat use unmeasured; no outreach authorized.",
    "validation":"All experiments not run; real-world validation pending.",
    "architecture":"Prototype-only architecture; costs, compliance and device testing unverified.",
    "prd":"Conditional example document; no actual implementation or launch approval."
}

def label(k):
    return k.replace("_"," ").capitalize()

def render(v):
    if isinstance(v, (dict,list)):
        return json.dumps(v,ensure_ascii=False,separators=(", ",": "))
    return str(v)

def markdown(stage, sections):
    out=["# "+stage["title"],"","> Fictional demonstration only. Authored planning fixture, not generated through a live Claude session. No customer research or actual founder approval.","", "**Readiness: conditional.**", ""]
    for section, records in sections.items():
        out.extend(["## "+label(section),""])
        for r in records:
            out.extend([f"### {r['id']} — {r['statement']}","",f"*{r['kind']} · confidence: {r['confidence']}*",""])
            for k,v in r["details"].items():
                if stage["id"]=="monetization" and k=="scenarios":
                    out.extend(["| Scenario | Active | Conversion | Revenue | Contribution | Operating result | Break-even active |","|---|---:|---:|---:|---:|---:|---:|"])
                    for scenario,data in v.items():
                        a,b=data["inputs"],data["outputs"]
                        out.append(f"| {scenario} | {a['active_accounts']} | {a['paid_conversion']:.0%} | {b['gross_monthly_revenue']:.2f} | {b['contribution']:.2f} | {b['operating_result']:.2f} | {b['break_even_active_accounts'] if b['break_even_active_accounts'] is not None else 'not attainable'} |")
                    out.extend(["","All values USD/month except account counts and conversion. Full inputs are in economics-input.json and the paired stage JSON.",""])
                elif isinstance(v,list) and all(isinstance(x,str) for x in v):
                    out.append(f"- **{label(k)}:** " + ("; ".join(v) if v else "None"))
                else:
                    out.append(f"- **{label(k)}:** {render(v)}")
            if r["source_ids"]:
                out.append("- **Source IDs:** "+", ".join(r["source_ids"]))
            out.append("")
    out.extend(["## Risks","",RISKS[stage["id"]],""])
    return "\n".join(out)

def build(target):
    target=Path(target)
    target.mkdir(parents=True,exist_ok=True)
    if any(target.iterdir()):
        raise ValueError("Use a new empty destination; will not replace an existing example.")
    st=Studio(target)
    with contextlib.redirect_stdout(io.StringIO()):
        st.init()
        atomic(st.brief,BRIEF)
        atomic(st.w/"economics-input.json",ECON)
        atomic(st.w/"economics-output.json",ECON_OUT)
        for idx,stage in enumerate(STAGES):
            sid=stage["id"]
            st.draft(idx, False)
            jp,mp=st.paths(idx)
            data=read(jp)
            data.update(readiness="conditional",sources=[DEMO_SRC]+([CALC_SRC] if sid=="monetization" else []),risks=[RISKS[sid]],sections=SAMPLE[sid])
            atomic(jp,data)
            mp.write_text(markdown(stage,data["sections"]),encoding="utf-8")
            st.stage_check(idx)
            for g in GATES:
                if st.gate_index(g)==idx:
                    st.approve(SimpleNamespace(gate=g,fingerprint=st.gate_fingerprint(g),decision="conditional",
                        confirmation=f"DEMO FIXTURE ONLY — simulated conditional approval of {g}; no human approval claimed.",
                        condition=CONDITIONS[g]))
        st.prior(len(STAGES))
    (target/"README.md").write_text("""# Weekly Planner — fictional end-to-end example

This is a hand-authored, deliberately fictional example showing the shape of outputs.
The real local Python tool created the workspace, checked all ten stages and recorded
four **demo-only conditional gates**. No Claude Code session, actual founder approval,
market research, interviews, users or revenue is represented. Do not reuse its approvals
or treat its pricing as evidence. Create a fresh workspace for a real product.

Start with [the brief](product-studio-workspace/brief.json), [feature plan](product-studio-workspace/04-features.md),
[monetization](product-studio-workspace/05-monetization.md), [validation](product-studio-workspace/08-validation.md)
and [the final PRD](product-studio-workspace/10-prd.md). Each stage has a Markdown report and a JSON sidecar.
The economics inputs are intentionally hypothetical; results are actual calculations.
""",encoding="utf-8")
    print("Generated 10 paired stages and four fictional conditional gate records.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination",type=Path)
    try:
        build(parser.parse_args().destination)
    except ValueError as exc:
        raise SystemExit(str(exc))
