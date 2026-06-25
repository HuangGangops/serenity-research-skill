#!/usr/bin/env python3
"""Serenity-style bottleneck scorecard.

Usage:
  python scripts/serenity_scorecard.py --template
  python scripts/serenity_scorecard.py scorecard.json --format md
  cat scorecard.json | python scripts/serenity_scorecard.py - --format both
"""
from __future__ import annotations

import argparse
import json
import sys
from typing import Any, Dict, List, Tuple

WEIGHTS = {
    "demand_inflection": 15,
    "architecture_coupling": 10,
    "chokepoint_severity": 15,
    "supplier_concentration": 12,
    "expansion_difficulty": 12,
    "evidence_quality": 15,
    "valuation_disconnect": 11,
    "catalyst_timing": 10,
}

PENALTY_MULTIPLIER = 2.0
PRIMARY_STRENGTHS = {"primary", "strong", "filing", "official", "transcript", "regulatory"}
MEDIUM_STRENGTHS = {"medium", "media", "trade", "analysis", "specialist"}
WEAK_STRENGTHS = {"weak", "social", "rumor", "kol", "forum", "screenshot"}

RATING_ANCHORS = {
    "demand_inflection": {
        "0": "No visible demand wave.",
        "1": "Narrative demand only; no buyer urgency.",
        "3": "Current customer spending, orders, or product cycles show demand.",
        "5": "Large, time-sensitive buildout with hard capex, backlog, or capacity reservations.",
    },
    "architecture_coupling": {
        "0": "Not tied to a system or architecture change.",
        "1": "Loose thematic exposure.",
        "3": "Product is used in a relevant design path.",
        "5": "System migration makes the product or process difficult to route around.",
    },
    "chokepoint_severity": {
        "0": "No bottleneck claim.",
        "1": "Possible bottleneck but easy substitution.",
        "3": "Qualification, yield, purity, or lead time creates friction.",
        "5": "Customers cannot scale on schedule without this scarce layer improving.",
    },
    "supplier_concentration": {
        "0": "Many suppliers with similar capability.",
        "1": "Some concentration claims but weak proof.",
        "3": "Few qualified suppliers shown by public sources.",
        "5": "Public evidence shows very few qualified suppliers and slow qualification.",
    },
    "expansion_difficulty": {
        "0": "Capacity can be added quickly.",
        "1": "Expansion requires ordinary capex only.",
        "3": "Expansion depends on specialized tools, permits, know-how, or yield ramp.",
        "5": "Expansion is constrained by long-cycle equipment, scarce materials, or deep process IP.",
    },
    "evidence_quality": {
        "0": "No evidence.",
        "1": "Social posts or unattributed screenshots only.",
        "3": "Credible media, trade publications, or cross-company public evidence.",
        "5": "Filings, official announcements, transcripts, contracts, patents, standards, or regulatory records.",
    },
    "valuation_disconnect": {
        "0": "No visible valuation gap or already fully priced.",
        "1": "Only a vague underappreciation claim.",
        "3": "Market appears to classify the company by an older or lower-value business.",
        "5": "Clear mismatch between strategic control, financial inflection, and market category.",
    },
    "catalyst_timing": {
        "0": "No visible catalyst.",
        "1": "Catalyst is distant or vague.",
        "3": "Likely filings, launches, capacity updates, or earnings checks within 3-12 months.",
        "5": "Near-term, source-backed events could confirm or falsify the thesis.",
    },
}

PENALTY_ANCHORS = {
    "dilution_financing": "0 = no visible financing pressure; 5 = repeated dilution, ATM, converts, or cash need before revenue conversion.",
    "governance": "0 = clean public governance; 5 = severe related-party, insider, audit, or control concerns.",
    "geopolitics": "0 = limited exposure; 5 = sanctions, export controls, military end-use, or approval dependency dominates the thesis.",
    "liquidity": "0 = normal liquidity; 5 = very thin trading where social attention can distort price.",
    "hype_risk": "0 = ignored or soberly covered; 5 = thesis mainly viral on social media or price action.",
    "accounting_quality": "0 = clean cash conversion; 5 = receivables, inventory, cash flow, or segment disclosure contradicts the story.",
    "cyclicality": "0 = structural demand; 5 = thesis may be ordinary cycle restocking.",
    "alternative_design_risk": "0 = few substitutes; 5 = alternate architecture can bypass the company.",
}

TEMPLATE = {
    "ticker": "EXAMPLE",
    "company": "Example Co",
    "market": "US/HK/A-share/Taiwan/Japan/Korea/Europe",
    "notes": "Replace ratings with 0-5 scores. Use --anchors to print scoring anchors. Strong rankings need primary evidence; weak or social-only evidence will cap the final score.",
    "factors": {key: 0 for key in WEIGHTS},
    "penalties": {
        "dilution_financing": 0,
        "governance": 0,
        "geopolitics": 0,
        "liquidity": 0,
        "hype_risk": 0,
        "accounting_quality": 0,
        "cyclicality": 0,
        "alternative_design_risk": 0,
    },
    "evidence": [
        {"claim": "", "source": "", "strength": "primary/medium/weak"}
    ],
    "what_could_weaken_view": ["", "", ""],
}


def _num_0_to_5(value: Any, label: str) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{label} must be a number from 0 to 5") from None
    if number < 0 or number > 5:
        raise ValueError(f"{label} must be from 0 to 5; got {number}")
    return number


def load_input(path: str) -> Dict[str, Any]:
    if path == "-":
        raw = sys.stdin.read()
    else:
        with open(path, "r", encoding="utf-8") as f:
            raw = f.read()
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise SystemExit("Input JSON must be an object")
    return data


def normalize_strength(value: Any) -> str:
    return str(value or "").strip().lower()


def evidence_profile(evidence: Any) -> Dict[str, Any]:
    counts = {"primary": 0, "medium": 0, "weak": 0, "unknown": 0}
    if not isinstance(evidence, list):
        evidence = []
    for item in evidence:
        strength = normalize_strength(item.get("strength") if isinstance(item, dict) else "")
        if strength in PRIMARY_STRENGTHS:
            counts["primary"] += 1
        elif strength in MEDIUM_STRENGTHS:
            counts["medium"] += 1
        elif strength in WEAK_STRENGTHS:
            counts["weak"] += 1
        else:
            counts["unknown"] += 1
    return {"counts": counts, "total": sum(counts.values())}


def apply_caps(final_score: float, data: Dict[str, Any], profile: Dict[str, Any]) -> Tuple[float, List[str]]:
    caps: List[Tuple[float, str]] = []
    counts = profile["counts"]
    penalties = data.get("penalties", {})

    if counts["primary"] == 0 and counts["medium"] == 0:
        caps.append((54.0, "No primary or medium evidence; this cannot rank above an early lead."))
    elif counts["primary"] == 0:
        caps.append((69.0, "No primary evidence; this cannot rank above worth tracking."))

    hype = _num_0_to_5(penalties.get("hype_risk", 0), "penalties.hype_risk")
    liquidity = _num_0_to_5(penalties.get("liquidity", 0), "penalties.liquidity")
    dilution = _num_0_to_5(penalties.get("dilution_financing", 0), "penalties.dilution_financing")
    accounting = _num_0_to_5(penalties.get("accounting_quality", 0), "penalties.accounting_quality")

    if hype >= 4:
        caps.append((70.0, "High social-media hype risk caps the thesis until hard evidence improves."))
    if liquidity >= 4:
        caps.append((70.0, "Severe liquidity risk caps the thesis because price action may overwhelm fundamentals."))
    if dilution >= 4:
        caps.append((75.0, "High financing or dilution risk caps priority until capital needs are clearer."))
    if accounting >= 4:
        caps.append((75.0, "Accounting-quality concerns cap priority until cash conversion and segment proof improve."))

    cap_notes: List[str] = []
    if caps:
        cap_value, _ = min(caps, key=lambda item: item[0])
        final_score = min(final_score, cap_value)
        cap_notes = [note for _, note in caps]
    return final_score, cap_notes


def verdict_for(final_score: float) -> str:
    if final_score >= 85:
        return "Top research priority"
    if final_score >= 70:
        return "High research priority"
    if final_score >= 55:
        return "Worth tracking"
    return "Early lead or low priority"


def score(data: Dict[str, Any]) -> Tuple[Dict[str, Any], str]:
    factors = data.get("factors", {})
    penalties = data.get("penalties", {})
    factor_details = {}
    total = 0.0

    for key, weight in WEIGHTS.items():
        rating = _num_0_to_5(factors.get(key, 0), f"factors.{key}")
        points = rating / 5.0 * weight
        factor_details[key] = {"rating": rating, "weight": weight, "points": round(points, 2)}
        total += points

    penalty_details = {}
    penalty_total = 0.0
    for key, value in penalties.items():
        rating = _num_0_to_5(value, f"penalties.{key}")
        points = rating * PENALTY_MULTIPLIER
        penalty_details[key] = {"rating": rating, "points": round(points, 2)}
        penalty_total += points

    raw_final_score = max(0.0, min(100.0, total - penalty_total))
    profile = evidence_profile(data.get("evidence", []))
    final_score, cap_notes = apply_caps(raw_final_score, data, profile)
    verdict = verdict_for(final_score)

    result = {
        "ticker": data.get("ticker", ""),
        "company": data.get("company", ""),
        "market": data.get("market", ""),
        "raw_factor_points": round(total, 2),
        "penalty_points": round(penalty_total, 2),
        "pre_cap_score": round(raw_final_score, 2),
        "final_score": round(final_score, 2),
        "verdict": verdict,
        "cap_notes": cap_notes,
        "evidence_profile": profile,
        "factor_details": factor_details,
        "penalty_details": penalty_details,
        "kill_switches": data.get("what_could_weaken_view", data.get("kill_switches", [])),
        "evidence": data.get("evidence", []),
    }
    return result, verdict


def to_markdown(result: Dict[str, Any]) -> str:
    title_bits = [result.get("ticker") or "Unknown"]
    if result.get("company"):
        title_bits.append(f"({result['company']})")
    title = " ".join(title_bits)

    lines = [
        f"# Bottleneck scorecard: {title}",
        "",
        f"Market: {result.get('market', '')}",
        f"Final score: **{result['final_score']} / 100**",
        f"Verdict: **{result['verdict']}**",
        f"Pre-cap score: {result['pre_cap_score']}",
        f"Raw factor points: {result['raw_factor_points']}",
        f"Penalty points: {result['penalty_points']}",
        "",
        "## Factors",
        "| Factor | Rating | Weight | Points |",
        "|---|---:|---:|---:|",
    ]
    for key, detail in result["factor_details"].items():
        lines.append(f"| {key} | {detail['rating']} | {detail['weight']} | {detail['points']} |")

    lines.extend(["", "## Penalties", "| Penalty | Rating | Points |", "|---|---:|---:|"])
    for key, detail in result["penalty_details"].items():
        lines.append(f"| {key} | {detail['rating']} | {detail['points']} |")

    profile = result.get("evidence_profile", {}).get("counts", {})
    if profile:
        lines.extend(
            [
                "",
                "## Evidence profile",
                f"Primary: {profile.get('primary', 0)} | Medium: {profile.get('medium', 0)} | Weak: {profile.get('weak', 0)} | Unknown: {profile.get('unknown', 0)}",
            ]
        )

    if result.get("cap_notes"):
        lines.extend(["", "## Score caps applied"])
        for note in result["cap_notes"]:
            lines.append(f"- {note}")

    weakening_items = [str(item).strip() for item in result.get("kill_switches", []) if str(item).strip()]
    if weakening_items:
        lines.extend(["", "## What could weaken the view"])
        for item in weakening_items:
            lines.append(f"- {item}")

    evidence_lines = []
    if result.get("evidence"):
        for ev in result["evidence"]:
            if isinstance(ev, dict):
                claim = ev.get("claim", "").strip()
                source = ev.get("source", "").strip()
                strength = ev.get("strength", "").strip()
                if claim or source:
                    evidence_lines.append(f"- [{strength}] {claim} - {source}")

    if evidence_lines:
        lines.extend(["", "## Evidence notes"])
        lines.extend(evidence_lines)

    lines.append("")
    return "\n".join(lines)


def anchors_to_markdown() -> str:
    lines = ["# Serenity scorecard rating anchors", ""]
    lines.append("## Factors")
    for factor, anchors in RATING_ANCHORS.items():
        lines.append(f"### {factor}")
        for rating, text in anchors.items():
            lines.append(f"- {rating}: {text}")
        lines.append("")
    lines.append("## Penalties")
    for penalty, text in PENALTY_ANCHORS.items():
        lines.append(f"- {penalty}: {text}")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Score a Serenity-style bottleneck thesis")
    parser.add_argument("input", nargs="?", help="JSON scorecard file, or '-' for stdin")
    parser.add_argument("--template", action="store_true", help="Print a JSON template")
    parser.add_argument("--anchors", action="store_true", help="Print scoring anchors in Markdown")
    parser.add_argument("--format", choices=["json", "md", "both"], default="json")
    args = parser.parse_args()

    if args.template:
        print(json.dumps(TEMPLATE, ensure_ascii=False, indent=2))
        return

    if args.anchors:
        print(anchors_to_markdown())
        return

    if not args.input:
        parser.error("input is required unless --template is used")

    data = load_input(args.input)
    try:
        result, _ = score(data)
    except ValueError as exc:
        raise SystemExit(f"Invalid scorecard: {exc}") from exc

    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif args.format == "md":
        print(to_markdown(result))
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        print("\n---\n")
        print(to_markdown(result))


if __name__ == "__main__":
    main()
