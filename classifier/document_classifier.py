def classify_document(text):

    text = text.lower()

    if "discharge summary" in text:
        return "discharge_summary"

    elif "medical bill" in text:
        return "medical_bill"

    elif "pharmacy" in text:
        return "pharmacy_bill"

    elif "lab report" in text:
        return "lab_report"

    else:
        return "unknown"