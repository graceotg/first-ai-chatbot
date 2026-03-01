from openai import OpenAI
from dotenv import load_dotenv
import gradio as gr
import os
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def chat(user_input, history):
    messages = [{"role": "system", "content": "You are a helpful and friendly assistant."}]

    for message in history:
        messages.append({"role": message["role"], "content": message["content"]})

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    return response.choices[0].message.content


gr.ChatInterface(fn=chat, title="My Chatbot").launch()
