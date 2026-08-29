# ==========================================
# CODEALPHA - TASK 4
# BASIC CHATBOT
# ==========================================

def chatbot_response(user_input):
    """
    This function takes the user's input
    and returns a predefined response.
    """

    # Convert input to lowercase
    user_input = user_input.lower().strip()

    # Greetings
    if user_input == "hello" or user_input == "hi":
        return "Hi! 👋 How can I help you?"

    # How are you
    elif user_input == "how are you":
        return "I'm fine, thanks! 😊 How are you?"

    # User says they are fine
    elif user_input == "i am fine" or user_input == "i'm fine":
        return "That's great to hear! 👍"

    # User asks chatbot's name
    elif user_input == "what is your name" or user_input == "your name":
        return "I'm a simple rule-based chatbot created using Python."

    # User asks what chatbot can do
    elif user_input == "what can you do":
        return "I can respond to simple messages like hello, how are you, and bye."

    # Thanks
    elif user_input == "thanks" or user_input == "thank you":
        return "You're welcome! 😊"

    # Goodbye
    elif user_input == "bye" or user_input == "goodbye":
        return "Goodbye! 👋 Have a nice day!"

    # Unknown input
    else:
        return "Sorry, I don't understand that. 😕 Please try another message."


def start_chatbot():
    """
    This function starts the chatbot
    and keeps it running until the user says bye.
    """

    print("=" * 50)
    print("          BASIC CHATBOT")
    print("=" * 50)

    print("\nBot: Hello! 👋")
    print("Bot: I am a simple rule-based chatbot.")
    print("Bot: Type 'bye' to exit the chatbot.")

    # Infinite loop
    while True:

        # Get input from user
        user_input = input("\nYou: ")

        # Get chatbot response
        response = chatbot_response(user_input)

        # Display response
        print("Bot:", response)

        # Stop chatbot when user says bye
        if user_input.lower().strip() in ["bye", "goodbye"]:
            break

    print("\nChatbot session ended.")
    print("=" * 50)


# Start the chatbot
start_chatbot()