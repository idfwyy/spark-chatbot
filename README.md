# ✨ Spark — Witty AI Chatbot

An interactive AI chatbot with personality, built with Google Gemini and Streamlit. Spark answers questions helpfully — with a bit of wit and charm.

**👉 Live demo:** https://spark-chatbot.streamlit.app/

## Features
- Conversational AI with memory (remembers context within a chat)
- Custom personality via system prompt
- Clear-chat button to reset the conversation
- Clean chat interface

## Tech Stack
- Python
- Google Gemini API (google-genai)
- Streamlit

## How it works
The app uses Google's Gemini model via API, with a system prompt that defines Spark's witty personality. Conversation memory is maintained using Streamlit's session state, and the full chat history is sent with each request so the AI can respond in context.

## Run locally
```bash
git clone https://github.com/idfwyy/spark-chatbot.git
cd [repo-name]
pip install -r requirements.txt
# Add your Gemini API key to a .env file: GEMINI_API_KEY=your_key
streamlit run app.py
```

---
