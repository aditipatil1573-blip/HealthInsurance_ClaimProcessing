def validate_claim(claim):

    flags = []

    if claim["admission_date"] > claim["discharge_date"]:
        flags.append(
            "Discharge date before admission date"
        )

    return flags