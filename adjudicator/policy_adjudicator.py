def adjudicate(claim):

    approved_amount = claim["claim_amount"]

    if approved_amount > claim["sum_insured"]:
        approved_amount = claim["sum_insured"]

    return {
        "claimed": claim["claim_amount"],
        "approved": approved_amount
    }