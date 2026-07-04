def fraud_score(claim):

    score = 0

    if claim["claim_amount"] > 500000:
        score += 40

    if claim["hospital_days"] < 1:
        score += 20

    if score > 50:
        return "HIGH"

    return "LOW"