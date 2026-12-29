
print("=" * 50)
print("       WELCOME TO SMART GREETING BOT")
print("=" * 50)

print("\nHello! 👋 I am your personal Greeting Assistant.")
print("I am here to chat with you and make your day better!")

# Get user's details
name = input("\nFirst, may I know your name? ")

print(f"\nNice to meet you, {name}! 😊")
print(f"Welcome, {name}! I am happy to talk with you.")

# Ask about the user's day
mood = input("\nHow are you feeling today? ")

if mood.lower().strip() in ["good", "happy", "great", "fine", "awesome"]:
    print("That's wonderful! Keep smiling and enjoy your day! 🌟")

elif mood.lower().strip() in ["sad", "bad", "upset", "tired"]:
    print("Oh! I hope your day gets better.")
    print("Remember, every new day brings a new opportunity. ❤️")

else:
    print("Thank you for sharing your feelings with me!")

# Main conversation
print("\n" + "=" * 50)
print("             LET'S START CHATTING!")
print("=" * 50)

print("\nYou can talk about:")
print("1. Hello")
print("2. How are you")
print("3. Your name")
print("4. Tell me a joke")
print("5. Motivation")
print("6. Bye")

while True:

    message = input(f"\n{name}: ").lower().strip()

    if message in ["bye", "exit", "quit"]:
        print(f"\nBot: Goodbye, {name}! 👋")
        print("It was lovely talking with you.")
        print("Stay happy, keep learning and have a wonderful day!")
        break

    elif "hello" in message or "hi" in message:
        print(f"Bot: Hello again, {name}! How can I help you today?")

    elif "how are you" in message:
        print("Bot: I am doing great! Thank you for asking.")
        print("Bot: How about you?")

    elif "your name" in message or "who are you" in message:
        print("Bot: I am Smart Greeting Bot!")
        print("Bot: Your friendly Python-based virtual assistant.")

    elif "joke" in message:
        print("Bot: Why do programmers prefer dark mode?")
        print("Bot: Because light attracts bugs! 😂")

    elif "motivation" in message or "motivational" in message:
        print("Bot: Believe in yourself!")
        print("Bot: Small steps every day lead to big achievements.")
        print("Bot: Never stop learning and growing! 🚀")

    elif "thank" in message:
        print(f"Bot: You are most welcome, {name}!")

    elif "good morning" in message:
        print(f"Bot: Good morning, {name}! Have a successful day!")

    elif "good night" in message:
        print(f"Bot: Good night, {name}! Sweet dreams! 🌙")

    elif "help" in message:
        print("Bot: I can greet you, tell jokes, motivate you,")
        print("and have a simple conversation with you.")

    else:
        print("Bot: That's interesting!")
        print("Bot: Tell me more. I am listening! 😊")

print("\n" + "=" * 50)
print("        THANK YOU FOR USING OUR BOT!")
print("=" * 50)
