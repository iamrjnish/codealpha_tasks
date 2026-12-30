"""
CodeAlpha Python Programming Internship - Task 4: Basic Chatbot

A simple rule-based console chatbot using functions, if-elif statements,
loops, and basic input/output.
"""

from datetime import datetime


def get_response(user_message):
    """Return a predefined reply based on the user's message."""
    msg = user_message.strip().lower()

    if msg in ("hello", "hi", "hey", "hii", "namaste"):
        return "Hi! Nice to meet you. How can I help you today?"
    elif "how are you" in msg:
        return "I'm fine, thanks! Hope you are doing great too."
    elif "your name" in msg or "who are you" in msg:
        return "I'm AlphaBot, a simple rule-based Python chatbot."
    elif "time" in msg:
        return f"The current time is {datetime.now().strftime('%I:%M %p')}."
    elif "date" in msg or "today" in msg:
        return f"Today's date is {datetime.now().strftime('%d %B %Y')}."
    elif "help" in msg or "what can you do" in msg:
        return (
            "I can respond to greetings ('hello'), ask-backs ('how are you'), "
            "tell you the current time/date, share a quick joke, or say goodbye ('bye')."
        )
    elif "joke" in msg:
        return "Why do Python programmers prefer dark mode? Because light attracts bugs!"
    elif "thank" in msg:
        return "You're welcome! Let me know if you need anything else."
    elif msg in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye! Have a great day!"
    else:
        return "Sorry, I didn't understand that. Type 'help' to see what I can answer."


def run_chatbot():
    """Run the interactive chatbot loop."""
    print("=== AlphaBot - Basic Rule-Based Chatbot ===")
    print("Type 'help' for suggestions or 'bye' to exit.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            print("Bot: Please type a message.\n")
            continue

        reply = get_response(user_input)
        print(f"Bot: {reply}\n")

        if user_input.lower() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    run_chatbot()
