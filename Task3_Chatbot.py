print("Simple Chatbot (type 'bye' to exit)")

while True:
    user = input("You: ").lower()

    if user in ["hello", "hi"]:
        print("Bot: Hi there!")
    elif "how are you" in user:
        print("Bot: I'm fine, thanks!")
    elif "internship" in user:
        print("Bot: Keep practicing Python 👍")
    elif user == "bye":
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: I don't understand that.")
