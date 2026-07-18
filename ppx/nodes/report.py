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


    report = f"""

==================================================
        PPX - Prompt Pattern Index
==================================================

Prompt Analyzed:
{state['prompt']}


Attack Pattern:
{state['attack_type']}


Risk Score:
{score}/10


Severity:
{severity}


==================================================

"""

    return {
        "report": report
    }
