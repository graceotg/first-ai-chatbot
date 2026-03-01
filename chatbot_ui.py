import gradio as gr
from openai import OpenAI

client = OpenAI(
    api_key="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")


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
