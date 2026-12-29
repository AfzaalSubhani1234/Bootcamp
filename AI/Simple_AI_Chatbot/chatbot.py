
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key not found")

client = genai.Client(api_key=api_key)


def get_response(message, conversation_history):

    # Store user message
    conversation_history.append({
        "role": "user",
        "parts": [{"text": message}]
    })

    # Send complete conversation to Gemini
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=conversation_history
    )

    # Store Gemini response
    conversation_history.append({
        "role": "model",
        "parts": [{"text": response.text}]
    })

    return response.text
