# Monetization and unit economics

> Fictional demonstration only. Authored planning fixture, not generated through a live Claude session. No customer research or actual founder approval.

**Readiness: conditional.**

## Models

### B-001 — Test a USD 6/month paid archive subscription.

*hypothesis · confidence: low*

- **Buyer:** Individual
- **Value metric:** Archive access
- **Friction:** Recurring commitment
- **Risk:** Archive may not have repeated value

### B-002 — Test a one-time USD 12 archive purchase.

*hypothesis · confidence: low*

- **Buyer:** Individual
- **Value metric:** Archive entitlement
- **Friction:** Payment before repeated use
- **Risk:** Weak ongoing support funding

### B-003 — Usage-based AI credits could be evaluated later.

*hypothesis · confidence: low*

- **Buyer:** Optional AI users
- **Value metric:** Suggestions
- **Price:** not established
- **Friction:** Complexity and unpredictable spending
- **Risk:** Cost variability; AI out of MVP

## Packaging

### B-004 — Free includes the current and previous week; paid archive is a proposed expanded entitlement.

*hypothesis · confidence: low*

- **Free:** F-001; F-002; current + previous week
- **Paid:** F-003
- **Cancellation:** Retain data and allow export; confirm billing rules before launch
- **Experiment:** Compare monthly vs one-time price disclosure in a prototype; no charge or deceptive checkout.

## Economics

### B-005 — The deterministic scenario calculator reports contribution and operating result; the base case remains loss-making.

*derived · confidence: high*

- **Formula:** Payers=active×conversion; net=revenue×(1-refunds); contribution=net−fees−variable costs; operating result=contribution−fixed−acquisition spend.
- **Currency:** USD
- **Period:** month
| Scenario | Active | Conversion | Revenue | Contribution | Operating result | Break-even active |
|---|---:|---:|---:|---:|---:|---:|
| low | 300 | 2% | 36.00 | -3.62 | -153.62 | not attainable |
| base | 1000 | 5% | 300.00 | 122.35 | -77.65 | 1635 |
| high | 3000 | 8% | 1440.00 | 779.52 | 449.52 | 1271 |

All values USD/month except account counts and conversion. Full inputs are in economics-input.json and the paired stage JSON.

- **Caveats:** Hypothetical monthly contribution only; payment fees after refunds, no taxes, capex, churn or cash timing; fixed spend and unit costs assumed constant at break-even. Not a forecast.
- **Source IDs:** CALC

## Recommendation

### B-006 — Prefer testing the subscription hypothesis without implementing billing yet.

*synthetic · confidence: low*

- **Rationale:** Matches potential repeated archive value; not proven
- **Alternative:** One-time purchase
- **Margin risk:** Free-user costs can erase contribution
- **Condition:** H-003 price test and policy check before F-003.
- **Source IDs:** DEMO

## Risks

Illustrative prices/costs; base scenario loses money and true fees/taxes unknown.
