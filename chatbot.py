
# Rule-Based AI Chatbot
# Project 1 - DecodeLabs

# Knowledge Base
responses = {
    "hello": "Hello! Welcome to my chatbot.",
    "hi": "Hi there! How can I help you?",
    "how are you": "I'm doing great! Thanks for asking.",
    "name": "I am a Rule-Based AI Chatbot built using Python.",
    "help": "I can respond to greetings, simple questions and commands.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "thank you": "You're welcome!",
    "bye": "Goodbye! Have a nice day!",
    "exit": "Goodbye! Chatbot is shutting down."
}

# Continuous Chat Loop
while True:

    # Input
    user_input = input("You: ")

    # Sanitization
    user_input = user_input.lower().strip()

    # Exit Strategy
    if user_input in ["exit", "quit", "bye"]:
        print("Bot: Goodbye! Have a nice day!")
        break

    # Response Lookup
    reply = responses.get(
        user_input,
        "Sorry, I don't understand that. Try typing 'help'."
    )

    # Output
    print("Bot:", reply)