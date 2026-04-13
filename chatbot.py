



import time
from google import genai

client = genai.Client(api_key="AIzaSyDRr2w0md0pbxwevbEVQYTItuwjZ8XPu-k")

print("🤖 AI Chatbot (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=user_input
    )

    print("Bot:", response.text)

    time.sleep(5)  # ← prevents hitting limit