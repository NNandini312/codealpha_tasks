print("Hello, I am your chatbot.")
name = input("What is your name?")
print("Nice to meet you", name)
print("How can I help you?")
responses = {
    "python": "Python is an amazing programming language!",
    "thanks": "You're welcome!",
    "creator": "My creator is CodeAlpha Intern.",
    "time": "I don't know the time yet.",
    "how are you": "I am doing great! Thanks for asking.",
    "who are you": "I am a simple chatbot built using Python.",
    "your name": "My name is CodeAlpha Bot.",
    "exit": "Goodbye!"
    }

choice = ""
while choice != "exit":

    choice = input("You: ").lower()

    if choice in ["hello", "hi", "hey"]:
        print("Hello", name)
   
    elif choice in ["goodbye", "bye"]:
        print("Goodbye", name)
    
    elif choice == "good morning":
        print("Good morning", name)
    elif choice == "good night":
        print("Good night", name)
    
    elif choice == "help":
        print("You can type:")
        print("hello")
        print("hi")
        print("hey")
        print("time")
        print("creator")
        print("python")
        print("thanks")
        print("how are you")
        print("exit")

    elif choice in responses:
         print(responses[choice])
    else:
        print("I don't understand that.")
        print("Type 'help' to see all available commands.")
    