def save_chat(user_message, ai_message):

    with open("chat_history.txt", "a", encoding="utf-8") as file:

        file.write(f"You: {user_message}\n")
        file.write(f"AI : {ai_message}\n")
        file.write("-" * 50 + "\n")