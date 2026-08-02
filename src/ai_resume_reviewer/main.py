from fastapi import FastAPI
from ai_resume_reviewer.api.routes import router

app=FastAPI(title="AI Resume Reviewer")

app.include_router(router)