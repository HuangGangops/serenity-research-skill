# Scorecard Rubric

Use this file when scoring a company or comparing candidates. The local script exposes the same anchors with:

```bash
python scripts/serenity_scorecard.py --anchors
```

## Product Principle

The scorecard is a research-priority tool, not a trading signal. A high score means the thesis deserves deeper work because it combines demand pressure, scarce-layer control, evidence, timing, and manageable risk.

## Factor Anchors

Score each factor from 0 to 5.

| Factor | 0 | 1 | 3 | 5 |
|---|---|---|---|---|
| demand_inflection | No visible demand wave | Narrative demand only | Customer spending, orders, or product cycles show demand | Large, time-sensitive buildout with capex, backlog, or reservations |
| architecture_coupling | Not tied to system change | Loose theme exposure | Product is used in a relevant design path | System migration makes it hard to route around |
| chokepoint_severity | No bottleneck claim | Possible but easy substitution | Qualification, yield, purity, or lead time creates friction | Customers cannot scale on schedule without this layer |
| supplier_concentration | Many similar suppliers | Concentration claim has weak proof | Few qualified suppliers in public sources | Very few qualified suppliers and slow qualification |
| expansion_difficulty | Capacity can be added quickly | Ordinary capex expansion | Requires specialized tools, permits, know-how, or yield ramp | Long-cycle equipment, scarce material, or deep process IP |
| evidence_quality | No evidence | Social posts/screenshots only | Credible media, trade, or cross-company evidence | Filings, official announcements, transcripts, contracts, patents, standards |
| valuation_disconnect | No gap or fully priced | Vague underappreciation | Market classifies it by an older business | Strategic control and financial inflection look miscategorized |
| catalyst_timing | No catalyst | Distant or vague | Checks within 3-12 months | Near-term events can confirm or falsify the thesis |

## Penalty Anchors

Score each penalty from 0 to 5.

| Penalty | 0 | 3 | 5 |
|---|---|---|---|
| dilution_financing | No visible pressure | Financing risk exists | Repeated dilution, ATM, converts, or cash need before revenue |
| governance | Clean public governance | Some related-party or disclosure concerns | Severe related-party, insider, audit, or control concerns |
| geopolitics | Limited exposure | Material policy or export-control exposure | Sanctions, military end-use, or approvals dominate thesis |
| liquidity | Normal liquidity | Thin enough to distort entries | Very thin trading; social attention can dominate price |
| hype_risk | Ignored or soberly covered | Crowded social discussion | Thesis mainly viral on social media or price action |
| accounting_quality | Clean cash conversion | Some receivable, inventory, or segment questions | Financials contradict the story |
| cyclicality | Structural demand | Partly restocking/cycle-driven | Could be ordinary cycle peak |
| alternative_design_risk | Few substitutes | Plausible alternate suppliers or architectures | Customers can bypass the company with another route |

## Score Caps

Use caps to prevent false precision:

- No primary or medium evidence: cap at 54.
- No primary evidence: cap at 69.
- Hype risk >= 4: cap at 70.
- Liquidity risk >= 4: cap at 70.
- Dilution risk >= 4: cap at 75.
- Accounting-quality risk >= 4: cap at 75.

## Interpretation

- 85-100: Top research priority.
- 70-84: High research priority.
- 55-69: Worth tracking.
- Below 55: Early lead or low priority.


