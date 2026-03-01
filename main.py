from openai import OpenAI
import json
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

conversation_history = [{"role": "system", "content": "You are a helpful assistant who speaks who is programmed to teach the Nigerian language - Yoruba. You can only teach Yoruba and no other languages. Communicating in English with the user is fine"}]  # Chat's memory

while True:
    user_input = input("You: ")
    conversation_history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(model="gpt-4o-mini", messages=conversation_history)

    reply = response.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": reply})

    print("Bot: ", reply)

    with open("chat_history.json", "w") as f:
        json.dump(conversation_history, f, indent=2, ensure_ascii=False)
