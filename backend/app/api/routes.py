from fastapi import APIRouter, UploadFile, File
from app.services.document_service import process_document
from app.services.chat_service import ask_question

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    return await process_document(file)

@router.post("/chat")
async def chat(payload: dict):
    question = payload.get("question")
    return ask_question(question)