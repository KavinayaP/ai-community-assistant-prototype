from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
import os

from ai_engine import generate_response


# -----------------------------
# Session memory (simple demo)
# -----------------------------

sessions = {}


# -----------------------------
# FastAPI App
# -----------------------------

app = FastAPI(
    title="AI Community Assist API",
    description="AI assistant for government schemes",
    version="1.0"
)


# -----------------------------
# Enable CORS
# -----------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# Request Model
# -----------------------------

class Query(BaseModel):
    question: str
    profile: dict = {}


# -----------------------------
# Health Check
# -----------------------------

@app.get("/")
def home():
    return {"status": "AI Community Assist API running"}


# -----------------------------
# Serve Web UI
# -----------------------------

@app.get("/app", response_class=HTMLResponse)
def serve_app():

    if not os.path.exists("index.html"):
        return "<h2>index.html not found</h2>"

    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()


# -----------------------------
# AI Chat Endpoint
# -----------------------------

@app.post("/ask")
def ask(q: Query):

    user_id = "demo_user"

    # create session if not exists
    if user_id not in sessions:
        sessions[user_id] = {}

    profile = sessions[user_id]

    try:

        answer = generate_response(q.question, profile)

        return {
            "answer": answer,
            "profile": profile
        }

    except Exception as e:

        return {
            "error": str(e)
        }