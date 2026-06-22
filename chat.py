import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

chat = client.chats.create(model ="gemini-2.5-flash")


while True:
    user = input("YOU: ")

    if user.lower() == "quit":
        print("Goodbye")
        break
    response = chat.send_message(user)

    print(f"AI: {response.text}\n")

