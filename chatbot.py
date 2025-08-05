print("Hey there! I'm your friendly chatbot.")
print("You can say things like 'hi', 'how are you', or 'tell me a joke'.")
print("Type 'bye' when you want to leave.\n")

while True:
    user = input("You: ").lower()

    if user in ["hi", "hello", "hey"]:
        print("Bot: Hey! Nice to see you.")
    
    elif user in ["how are you", "how are you doing"]:
        print("Bot: I'm doing great, thanks for asking! How about you?")
    
    elif user in ["what is your name", "who are you"]:
        print("Bot: I'm just a simple chatbot made by a Python programmer.")
    
    elif user in ["tell me a joke", "joke"]:
        print("Bot: Why don't scientists trust atoms? Because they make up everything!")
    
    elif user in ["bye", "exit", "quit"]:
        print("Bot: Bye! Take care and have a wonderful day!")
        break
    
    else:
        print("Bot: Hmm... I didn’t get that. Can you try something else?")
        