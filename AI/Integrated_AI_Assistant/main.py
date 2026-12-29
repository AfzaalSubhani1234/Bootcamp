
from chatbot import get_response
from database import save_message, get_messages

name = input("Enter your name: ")

print(f"Hello {name}! Welcome.")

# Get previous messages from Supabase
print("\nPrevious conversation history:")

messages = get_messages()

conversation_history = []

for message in messages:

    id, role, content, created_at = message

    print(f"{role}: {content}")

    # Load previous messages into Gemini history
    conversation_history.append({
        "role": role,
        "parts": [{"text": content}]
    })


# Start chatbot
while True:

    message = input("\nYou: ")

    if message.lower() == "exit":
        print("Bot: Goodbye!")
        break

    # Save user message in Supabase
    save_message("user", message)

    # Get Gemini response
    response = get_response(message, conversation_history)

    print("Bot:", response)

    # Save Gemini response in Supabase
    save_message("model", response)
