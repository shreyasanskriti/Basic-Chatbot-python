def chatbot():
    print("Chatbot: Hello! Welcome to my chatbot.")
    print("Chatbot: You can say hello, ask how are you, or say bye.")

    while True:
        user = input("You: ").lower()

        if user == "hello" or user == "hi":
            print("Chatbot: Hi! Nice to meet you.")

        elif user == "how are you":
            print("Chatbot: I'm fine, thanks! How are you?")

        elif user == "what is your name":
            print("Chatbot: I am a simple Python chatbot.")

        elif user == "what are you doing":
            print("Chatbot: I am chatting with you!")

        elif user == "bye":
            print("Chatbot: Goodbye! Have a nice day!")
            break

        else:
            print("Chatbot: Sorry, I don't understand that.")

# Calling the function
chatbot()