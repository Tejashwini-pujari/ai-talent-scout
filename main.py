from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="AI Talent Scout")

app.include_router(router)

@app.get("/")
def home():
    return {"message": "AI Talent Scout Running 🚀"}