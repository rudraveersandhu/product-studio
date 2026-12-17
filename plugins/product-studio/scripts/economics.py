#!/usr/bin/env python3
"""Illustrative monthly scenario calculator; no external dependencies."""
import argparse,json,math,sys
from pathlib import Path
FIELDS=("active_accounts","paid_conversion","revenue_per_payer","refund_fraction",
        "fee_fraction","variable_cost_per_active","variable_cost_per_payer","fixed_monthly_cost","acquisition_monthly_cost")
def calculate(s):
    for k in FIELDS:
        v=s.get(k)
        if isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or v<0:
            raise ValueError(f"{k} needs a finite nonnegative number")
    for k in ("paid_conversion","refund_fraction","fee_fraction"):
        if s[k]>1: raise ValueError(f"{k} must be a fraction in [0,1]")
    users=s["active_accounts"]; conv=s["paid_conversion"]; payers=users*conv
    gross=payers*s["revenue_per_payer"]
    net=gross*(1-s["refund_fraction"])
    fees=net*s["fee_fraction"]
    contribution=net-fees-users*s["variable_cost_per_active"]-payers*s["variable_cost_per_payer"]
    fixed=s["fixed_monthly_cost"]+s["acquisition_monthly_cost"]
    per_active=conv*(s["revenue_per_payer"]*(1-s["refund_fraction"])*(1-s["fee_fraction"])-s["variable_cost_per_payer"])-s["variable_cost_per_active"]
    result=dict(expected_payers=payers,gross_monthly_revenue=gross,net_after_refunds=net,fees=fees,
                contribution=contribution,contribution_per_active=per_active,operating_result=contribution-fixed,
                break_even_active_accounts=math.ceil(fixed/per_active) if per_active>0 else None)
    return {k:round(v,2) if isinstance(v,float) else v for k,v in result.items()}
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("input"); a=p.parse_args()
    try:
        data=json.loads(Path(a.input).read_text())
        if not isinstance(data.get("currency"),str) or not data["currency"].strip(): raise ValueError("currency required")
        scenarios=data["scenarios"]
        if set(scenarios)!={"low","base","high"}: raise ValueError("Need low/base/high scenarios")
        print(json.dumps({"currency":data["currency"],"period":"month","assumptions":data.get("assumptions",[]),
                          "scenarios":{k:{"inputs":v,"outputs":calculate(v)} for k,v in scenarios.items()},
                          "limitations":"Expected fractional payers; fees applied after refunds; taxes, startup capex, financing, churn and cash timing not separately modeled. Include appropriate expenses in inputs or model separately. Break-even assumes constant conversion, unit costs, and monthly acquisition spend. Not a forecast."},indent=2,allow_nan=False))
    except (ValueError,OSError,KeyError,TypeError) as e: print(e,file=sys.stderr); return 1
    return 0
if __name__=="__main__": sys.exit(main())
