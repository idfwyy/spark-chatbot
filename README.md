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

## Run Locally

1. Clone the repository:
```bash
   git clone https://github.com/idfwyy/spark-chatbot.git
   cd spark-chatbot
```

2. Install the dependencies:
```bash
   pip install -r requirements.txt
```

3. Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com).

4. Create a `.env` file in the project folder and add your key:
```
   GEMINI_API_KEY=your_api_key_here
```

5. Run the app:
```bash
   streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.
