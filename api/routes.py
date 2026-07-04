from fastapi import APIRouter, UploadFile, File
from ocr.ocr_engine import extract_text
from classifier.document_classifier import classify_document

router = APIRouter()

@router.post("/process-claim")
async def process_claim(
        file: UploadFile = File(...)
):

    contents = await file.read()

    with open("temp.pdf", "wb") as f:
        f.write(contents)

    text = extract_text("temp.pdf")

    doc_type = classify_document(text)

    return {
        "document_type": doc_type,
        "status": "processed"
    }