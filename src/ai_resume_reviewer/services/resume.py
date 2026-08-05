from fastapi import UploadFile
from ai_resume_reviewer.schemas.resume import UploadResponse


async def process_resume(file: UploadFile) -> UploadResponse:
    content = await file.read()
    
    return UploadResponse(
        filename=file.filename,
        content_type=file.content_type,
        size=len(content),
    )
    