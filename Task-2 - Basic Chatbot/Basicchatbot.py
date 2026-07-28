def Chatbot():
    print("🤖 Welcome to Simple Chatbot!")
    print("You can say: hello, how are you, your name, help, bye")
    print("-" * 40)
    
    while True:
        user = input("You: ").lower()

        if user == 'hello' or user == "hi":
            print("Bot: Hi! Nice to meet you. 😊")

        elif user == "how are you":
            print("Bot: I'm doing great, Thanks you for asking😄")

        elif user == "your name":
            print("Bot: My name is ChatBot.")

        elif user == "help":
            print("Bot: Try saying 'hello', 'how are you', 'your name', or 'bye'.")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day👋")

        else:
            print("Bot: I'm sorry, I don't understand that.😅 ")

Chatbot()