print("Welcome to Anuj AI 🤖")
print("Type 'bye' to exit\n")

while True:
    user = input("You: ").lower()

    if "hello" in user:
        print("AI: Hello Anuj! How are you?")
    
    elif "how are you" in user:
        print("AI: I am fine and learning every day!")

    elif "study" in user:
        print("AI: Focus on your goal. You will become IAS one day!")

    elif "bye" in user:
        print("AI: Goodbye Anuj 👋")
        break

    else:
        print("AI: Sorry, I am still learning.")
