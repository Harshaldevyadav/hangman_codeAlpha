def chatbot():
    print("AlphaBot: Hello! I am AlphaBot. ")
    while True:
        user = input("you: ").lower()

        if user == "hello":
            print("AlphaBot: Hello! How are you?")
        elif user == "how are you":
            print("AlphaBot: I am doing great!")
        elif user == "bye":
            print("AlphaBot: Goodbye!")
        elif user == "hi":
            print("AlphaBot: hi! What's Your name.")
            name = input("you: ")
            print("AlphaBot: Nice to meet You",name)
        elif user == "bye":
            print("AlphaBot: Good bye")
            break
        else:
            print("AlphaBot: Sorry, I don't understand.")
        
chatbot()