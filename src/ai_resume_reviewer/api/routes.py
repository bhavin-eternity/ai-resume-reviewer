from fastapi import APIRouter

router =APIRouter()

@router.get("/")
def root():
    return {"message": "Welcome to AI Resume Reviewer! from routes"}