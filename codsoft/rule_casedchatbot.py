# Simple Rule-Based Chatbot
def chatbot():
    print("Chatbot: Hello! I'm your assistant. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hi there! How can I help you?")
        elif "your name" in user_input:
            print("Chatbot: I'm a simple rule-based chatbot created for your internship task.")
        elif "how are you" in user_input:
            print("Chatbot: I'm doing great! Thanks for asking. What about you?")
        elif "bye" in user_input:
            print("Chatbot: Goodbye! Have a nice day.")
            break
        else:
            print("Chatbot: Sorry, I don't understand that.")

# Run chatbot
chatbot()