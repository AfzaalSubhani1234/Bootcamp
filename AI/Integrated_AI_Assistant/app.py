
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from chatbot import get_response
from database import save_message, get_messages


app = FastAPI(title="AI Chatbot API")


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request model
class ChatRequest(BaseModel):
    message: str


# Load conversation history
conversation_history = []

messages = get_messages()

for message in messages:
    id, role, content, created_at = message

    conversation_history.append({
        "role": role,
        "parts": [{"text": content}]
    })


# Home route
@app.get("/")
def home():
    return {"message": "AI Chatbot API is running!"}


# Chat route
@app.post("/chat")
def chat(request: ChatRequest):

    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    try:
        save_message("user", message)

        response = get_response(
            message,
            conversation_history
        )

        save_message("model", response)

        return {
            "user_message": message,
            "bot_response": response
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Something went wrong while generating the response."
        )
