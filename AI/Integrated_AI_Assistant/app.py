from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from chatbot import get_response
from database import save_message, get_messages


# Create FastAPI application
app = FastAPI()


# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request body model
class ChatRequest(BaseModel):
    message: str


# Load previous conversation history
conversation_history = []

messages = get_messages()

for message in messages:

    id, role, content, created_at = message

    conversation_history.append({
        "role": role,
        "parts": [{"text": content}]
    })


# Chat route
@app.post("/")
def chat(request: ChatRequest):

    message = request.message

    # Save user message
    save_message("user", message)

    # Get Gemini response
    response = get_response(
        message,
        conversation_history
    )

    # Save Gemini response
    save_message("model", response)

    return {
        "user_message": message,
        "bot_response": response
    }
