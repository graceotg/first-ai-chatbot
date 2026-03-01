from openai import OpenAI
import json

client = OpenAI(
    api_key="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")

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
