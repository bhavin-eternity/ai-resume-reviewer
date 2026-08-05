from fastapi import APIRouter,UploadFile
from ai_resume_reviewer.services.resume import process_resume
from ai_resume_reviewer.schemas.resume import UploadResponse

router =APIRouter()

@router.get("/")
def root():
    return {"message": "Welcome to AI Resume Reviewer! from routes"}

@router.post("/upload",response_model=UploadResponse)
async def upload_resume(file: UploadFile)-> UploadResponse:
    result = await process_resume(file)
    return result