# My First AI Chatbot 🤖

A simple AI chatbot built with Python and the OpenAI API.

## Files
- `main.py` — early learning code (basic API call, interactive chat, memory, personality)
- `chatbot_ui.py` — main chatbot with a browser UI and chat history saving
- `chat_history.json` — auto-generated file that saves each conversation (only for main.py)

## Features
- Conversational memory
- Custom personality via system message
- Browser-based UI (Gradio)
- Chat history saved to JSON

## Setup

1. Install dependencies:
```
   pip install openai gradio
```

2. Add your OpenAI API key in the code:
```python
   client = OpenAI(api_key="your-api-key-here")
```

3. Run the chatbot:
```
   - Chatbot without UI: python main.py
   - Chatbot with UI: python chatbot_ui.py  
```

## Model
Uses `gpt-4o-mini` — fast and cost-effective for learning projects.

## Notes
- Never share or commit your API key
- Chat history is overwritten each session
- Press `Ctrl + C` to stop the terminal version