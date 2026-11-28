import json


def load_rules(filepath="knowledge_base/rules.json"):
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)


def rule_matches(rule, working_memory):
    conditions = rule["conditions"]
    for fact_key, expected_value in conditions.items():
        if fact_key not in working_memory:
            return False
        if working_memory[fact_key] != expected_value:
            return False
    return True


def resolve_conflicts(matched_rules):
    eligibility_blockers = []
    for rule in matched_rules:
        if rule["priority"] == 1:
            eligibility_blockers.append(rule)

    if len(eligibility_blockers) > 0:
        return eligibility_blockers

    matched_rules.sort(key=lambda r: (r["priority"], -len(r["conditions"])))
    return matched_rules


def run_inference(user_facts, filepath="knowledge_base/rules.json"):
    rules = load_rules(filepath)
    working_memory = dict(user_facts)
    matched_rules = []

    for rule in rules:
        if rule_matches(rule, working_memory):
            matched_rules.append(rule)

    final_rules = resolve_conflicts(matched_rules)

    evidence_checklist = []
    explanation_trace = []

    for rule in final_rules:
        for item in rule["evidence"]:
            if item not in evidence_checklist:
                evidence_checklist.append(item)

        explanation_trace.append({
            "rule_id": rule["rule_id"],
            "section": rule["section"],
            "matched_conditions": rule["conditions"],
            "conclusion": rule["conclusion"]
        })

    return {
        "working_memory": working_memory,
        "triggered_rules": final_rules,
        "evidence_checklist": evidence_checklist,
        "explanation_trace": explanation_trace
    }


if __name__ == "__main__":
    sample_case = {
        "in_punjab": "yes",
        "personal_use": "yes",
        "product_faulty_construction": "yes",
        "breach_express_warranty": "yes",
        "consumer_misuse": "no",
        "receipt_refused": "yes",
        "notice_sent": "no",
        "within_30_days": "yes"
    }

    result = run_inference(sample_case)

    print("=== TRIGGERED RULES ===")
    for rule in result["triggered_rules"]:
        print(f"[{rule['rule_id']}] {rule['section']} -> {rule['conclusion']}")
        print(f"   Next Step: {rule['next_step']}")

    print("\n=== EVIDENCE CHECKLIST ===")
    for item in result["evidence_checklist"]:
        print(f"- {item}")

    print("\n=== EXPLANATION TRACE ===")
    for trace in result["explanation_trace"]:
        print(f"{trace['rule_id']} fired because: {trace['matched_conditions']}")