"""
CODSOFT AI Internship - Task 1
Rule-Based Chatbot

Run:
    python chatbot.py
"""

from datetime import datetime
import random
import re


def get_response(message, user_name):
    """Return a response using simple predefined rules."""
    text = message.lower().strip()
    text = re.sub(r"[^\w\s']", " ", text)
    text = re.sub(r"\s+", " ", text)

    if not text:
        return "Please type something so I can help."

    # Exit rules
    if text in {"bye", "goodbye", "exit", "quit", "see you"}:
        return "Goodbye! It was nice talking to you. Have a great day!"

    # Greeting rules
    if re.search(r"\b(hello|hi|hey|namaste)\b", text):
        return random.choice([
            f"Hello {user_name}! How can I help you?",
            f"Hi {user_name}! What would you like to know?",
            "Hey! Nice to meet you. How can I assist?"
        ])

    # Identity rules
    if "your name" in text or "who are you" in text:
        return "I am CODSOFT Bot, a simple rule-based chatbot created using Python."

    if "my name" in text or "what is my name" in text:
        return f"Your name is {user_name}."

    # Help rules
    if "help" in text or "what can you do" in text:
        return (
            "I can respond to greetings, tell you the time and date, "
            "share basic information about Python and AI, and answer simple questions. "
            "Try: 'hello', 'what time is it?', or 'what is AI?'"
        )

    # Time and date rules
    if "time" in text:
        return "The current time is " + datetime.now().strftime("%I:%M %p") + "."

    if "date" in text or "today" in text:
        return "Today's date is " + datetime.now().strftime("%d-%m-%Y") + "."

    # Topic rules
    if "artificial intelligence" in text or text == "what is ai" or "what is ai" in text:
        return (
            "Artificial Intelligence (AI) is a branch of computer science "
            "that enables machines to perform tasks that normally require human intelligence."
        )

    if "python" in text:
        return (
            "Python is a popular, beginner-friendly programming language. "
            "It is used in web development, automation, data science and AI."
        )

    if "internship" in text or "codsoft" in text:
        return (
            "This chatbot is made for Task 1 of the CODSOFT Artificial Intelligence internship."
        )

    if re.search(r"\b(thank you|thanks|thank)\b", text):
        return "You're welcome! I am happy to help."

    if re.search(r"\b(how are you|how r u)\b", text):
        return "I am working properly. Thank you for asking!"

    # Default response when no rule matches
    return (
        "Sorry, I did not understand that. Please try asking in a different way, "
        "or type 'help' to see what I can do."
    )


def main():
    print("=" * 55)
    print("             CODSOFT RULE-BASED CHATBOT")
    print("=" * 55)
    user_name = input("Bot: Hello! What is your name? ").strip()
    if not user_name:
        user_name = "Friend"

    print(f"Bot: Nice to meet you, {user_name}!")
    print("Bot: Type 'help' for options or 'bye' to end the chat.")
    print("-" * 55)

    while True:
        user_message = input(f"{user_name}: ")
        response = get_response(user_message, user_name)
        print("Bot:", response)

        cleaned = user_message.lower().strip()
        if cleaned in {"bye", "goodbye", "exit", "quit", "see you"}:
            break


if __name__ == "__main__":
    main()
