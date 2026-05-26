def chatbot():
    responses = {
        "hello": "Hi there!",
        "hi": "Hello!",
        "how are you": "I am doing well.",
        "what is your name": "I am a rule-based chatbot.",
        "help": "You can ask me simple questions."
    }

    exit_commands = ["bye", "quit", "exit"]

    print("Chatbot started. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in exit_commands:
            print("Bot: Goodbye!")
            break

        elif user_input in responses:
            print("Bot:", responses[user_input])

        else:
            print("Bot: I don't understand that.")
            

chatbot()