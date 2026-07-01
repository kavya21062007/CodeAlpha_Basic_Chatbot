import random
import datetime

print("=" * 60)
print("🤖        WELCOME TO CODEALPHA BASIC CHATBOT        🤖")
print("=" * 60)
print("Hello! I am your friendly chatbot.")
name = input("👤 Enter your name: ")

print(f"\n😊 Nice to meet you, {name}!")
print("Type 'help' to see available commands.")
print("Type 'bye' anytime to exit.\n")

jokes = [
    "😂 Why did the computer get cold? Because it forgot to close Windows!",
    "😂 Python programmers don't byte, they only hiss!",
    "😂 Why do programmers prefer dark mode? Because light attracts bugs!"
]

quotes = [
    "🌟 Believe in yourself and all that you are.",
    "💪 Success comes to those who never give up.",
    "🚀 Every expert was once a beginner."
]

while True:
    user = input(f"\n{name}: ").lower()

    if user == "hello" or user == "hi":
        print("🤖 Hello! Hope you're having a wonderful day!")

    elif "how are you" in user:
        print("🤖 I'm doing great! Thanks for asking. 😊")

    elif "your name" in user:
        print("🤖 I'm CodeAlpha Basic Chatbot.")

    elif "time" in user:
        current_time = datetime.datetime.now().strftime("%I:%M:%S %p")
        print("🕒 Current Time:", current_time)

    elif "date" in user:
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        print("📅 Today's Date:", current_date)

    elif "joke" in user:
        print(random.choice(jokes))

    elif "quote" in user:
        print(random.choice(quotes))

    elif "python" in user:
        print("🐍 Python is a powerful and beginner-friendly programming language.")

    elif "codealpha" in user:
        print("🎯 CodeAlpha provides internship opportunities to improve coding skills.")

    elif user == "help":
        print("\n📋 Available Commands")
        print("- hello / hi")
        print("- how are you")
        print("- your name")
        print("- time")
        print("- date")
        print("- joke")
        print("- quote")
        print("- python")
        print("- codealpha")
        print("- bye")

    elif user == "bye":
        print(f"👋 Goodbye, {name}! Have a wonderful day!")
        break

    else:
        print("🤔 Sorry, I didn't understand that.")
        print("💡 Type 'help' to see available commands.")

print("\n" + "=" * 60)
print("❤️ Thank you for using CodeAlpha Basic Chatbot!")
print("=" * 60)
