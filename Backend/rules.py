def evaluate_rules(request_data):
    """
    Returns:
    - decision: 'APPROVE', 'DENY', or 'REVIEW'
    - reasons: list of rule explanations
    """
    reasons = []
    decision = "REVIEW"

    age = request_data.get("age")
    procedure_code = request_data.get("procedure_code")
    pre_existing = request_data.get("pre_existing")

    # Rule 1: Pediatric restriction
    if age < 18 and procedure_code == 999:
        decision = "DENY"
        reasons.append("Procedure not allowed for pediatric patients")

    # Rule 2: Common procedure auto-approval
    if procedure_code == 101:
        decision = "APPROVE"
        reasons.append("Standard procedure - auto approved")

    # Rule 3: Pre-existing condition requires review
    if pre_existing:
        decision = "REVIEW"
        reasons.append("Pre-existing condition requires manual review")

    return decision, reasons