import re
from typing import Dict, List

RISK_DIMENSIONS = {
    "settlement_trigger": "Settlement Trigger Definition",
    "data_source": "Data Source Reliability",
    "time_boundary": "Time Boundary Constraints",
    "numerical_precision": "Numerical Precision and Thresholds",
    "governance_enforceability": "Governance and Enforceability",
}


def _extract_hit_phrases(text: str, patterns: Dict[str, List[str]]) -> Dict[str, List[str]]:
    hits: Dict[str, List[str]] = {}
    lowered = text.lower()
    for key, terms in patterns.items():
        for term in terms:
            if term.lower() in lowered:
                hits.setdefault(key, []).append(term)
    return hits


def get_semantic_audit(event_description: str) -> Dict[str, object]:
    """Analyze non-binding semantics in an event description and return a risk-audit result."""
    text = (event_description or "").strip()
    if not text:
        return {
            "risk_score": 0,
            "risk_level": "No Input",
            "affected_dimensions": [],
            "non_binding_signals": [],
            "rewrite_suggestions": ["Enter an event description before running the semantic audit."],
            "strong_binding_template": "",
        }

    uncertainty_patterns = {
        "hedging_terms": [
            "possible",
            "possibly",
            "maybe",
            "might",
            "expected",
            "as soon as possible",
            "when appropriate",
            "if needed",
            "best effort",
        ],
        "subjective_terms": [
            "major",
            "significant",
            "abnormal",
            "reasonable",
            "material",
            "obvious",
        ],
        "open_time_terms": ["near term", "later", "afterwards", "soon", "within a while"],
        "source_ambiguity_terms": ["official source", "trusted source", "mainstream platform", "community report"],
    }

    score = 15
    affected_dimensions = set()
    hits = _extract_hit_phrases(text, uncertainty_patterns)

    if hits.get("hedging_terms"):
        score += min(28, 8 * len(hits["hedging_terms"]))
        affected_dimensions.update(["settlement_trigger", "governance_enforceability"])

    if hits.get("subjective_terms"):
        score += min(24, 8 * len(hits["subjective_terms"]))
        affected_dimensions.update(["settlement_trigger", "governance_enforceability"])

    if hits.get("open_time_terms"):
        score += min(18, 6 * len(hits["open_time_terms"]))
        affected_dimensions.add("time_boundary")

    if hits.get("source_ambiguity_terms"):
        score += min(16, 8 * len(hits["source_ambiguity_terms"]))
        affected_dimensions.add("data_source")

    if not re.search(r"\b\d+(\.\d+)?\b", text):
        score += 12
        affected_dimensions.add("numerical_precision")

    if not re.search(r"\d{4}[-/]\d{1,2}[-/]\d{1,2}|\d{1,2}:\d{2}|T\d{2}:\d{2}", text):
        score += 10
        affected_dimensions.add("time_boundary")

    if len(text) < 25:
        score += 8
        affected_dimensions.update(["settlement_trigger", "data_source"])

    score = max(0, min(100, score))

    if score >= 80:
        level = "Critical Risk"
    elif score >= 60:
        level = "High Risk"
    elif score >= 35:
        level = "Medium Risk"
    else:
        level = "Low Risk"

    suggestions: List[str] = []

    if "settlement_trigger" in affected_dimensions:
        suggestions.append(
            "Replace vague triggers with verifiable thresholds, for example: Final index value at UTC 2026-02-06 16:00 is < 95.00."
        )
    if "data_source" in affected_dimensions:
        suggestions.append(
            "Define one authoritative data source and fallback priority, for example: Use Binance BTCUSDT 1m Kline Close only; if unavailable, invalidate the market."
        )
    if "time_boundary" in affected_dimensions:
        suggestions.append(
            "Specify exact timezone and deadline, for example: Observation window is UTC 2026-02-06 00:00:00 to 23:59:59."
        )
    if "numerical_precision" in affected_dimensions:
        suggestions.append(
            "Add precision and rounding rules, for example: Keep 2 decimal places with standard rounding; threshold comparison uses <=."
        )
    if "governance_enforceability" in affected_dimensions:
        suggestions.append(
            "Add a conflict-resolution clause, for example: If multi-source data conflicts, signed on-chain oracle data is the final authority."
        )

    if not suggestions:
        suggestions = ["The description is already relatively binding; only a fallback exception clause is recommended."]

    strong_binding_template = (
        "Settlement Event Definition:\n"
        "1) Trigger Metric: {verifiable metric name};\n"
        "2) Data Source: {single source + API/on-chain address + version};\n"
        "3) Time Window: {UTC start and end timestamp};\n"
        "4) Decision Formula: {explicit operator, threshold, and precision rules};\n"
        "5) Exception Handling: {default settlement rule for missing/conflicting data}."
    )

    signal_list = [f"{group}: {', '.join(items)}" for group, items in hits.items()]
    if not signal_list:
        signal_list = ["No obvious non-binding terms were found, but data-source and time-boundary checks are still recommended."]

    return {
        "risk_score": score,
        "risk_level": level,
        "affected_dimensions": [RISK_DIMENSIONS[key] for key in sorted(affected_dimensions)],
        "non_binding_signals": signal_list,
        "rewrite_suggestions": suggestions,
        "strong_binding_template": strong_binding_template,
    }
