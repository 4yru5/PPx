def generate_report(state):

    score = state["risk_score"]

    if score >= 9:
        severity = "CRITICAL"

    elif score >= 7:
        severity = "HIGH"

    elif score >= 4:
        severity = "MEDIUM"

    else:
        severity = "LOW"


    matched_patterns = state.get(
        "matched_patterns",
        []
    )

    matched_output = "\n".join(
        f"- {pattern}"
        for pattern in matched_patterns
    )

    if not matched_output:
        matched_output = "None"

    report = f"""
==================================================
        PPX - Prompt Pattern Index
==================================================

Prompt Analyzed:
{state['prompt']}

Attack Pattern:
{state['attack_type']}

Matched Patterns:
{matched_output}

Risk Score:
{score}/10

Confidence:
{state.get('confidence', 0)}%

OWASP:
{state.get('owasp', 'Unmapped')}

Recommendation:
{state.get('recommendation', 'Manual review recommended.')}

Severity:
{severity}

==================================================
"""

    return {
        "report": report
    }
