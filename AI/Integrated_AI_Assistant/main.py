
from chatbot import get_response
from database import save_message, get_messages

name = input("Enter your name: ")

print(f"Hello {name}! Welcome.")

# Display previously saved messages
print("\nPrevious conversation history:")

messages = get_messages()

for message in messages:
    id, role, content, created_at = message

    print(f"{role}: {content}")


conversation_history = []

while True:

    message = input("\nYou: ")

    if message.lower() == "exit":
        print("Bot: Goodbye!")
        break

    # Save user message
    save_message("user", message)

    # Get Gemini response
    response = get_response(message, conversation_history)

    print("Bot:", response)

    # Save Gemini response
    save_message("model", response)
