from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
class Feedback(BaseModel):
    name: str
    message: str

app = FastAPI()
feedback_storage = []

@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    feedback_storage.append(feedback)
    return {
        "message": f"Feedback received. Thank you, {feedback.name}."
    }
@app.get("/feedback")
async def get_all_feedback():

    return {
        "all_feedback": feedback_storage,
        "count": len(feedback_storage)
    }

@app.get("/")
async def root():
    return {"message": "Feedback API is running. Use POST /feedback to send feedback."}