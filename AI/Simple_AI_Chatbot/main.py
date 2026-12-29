
from chatbot import get_response

name = input("Enter your name: ")

print(f"Hello {name}! Welcome.")

conversation_history = []

while True:

    message = input("You: ")

    if message.lower() == "exit":
        print("Bot: Goodbye!")
        break

    response = get_response(message, conversation_history)

    print("Bot:", response)


print("\nConversation history:")

for chat in conversation_history:
    print(chat)

