import os
import streamlit as st
from google import genai
from dotenv import load_dotenv
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    api_key = st.secrets.get("GEMINI_API_KEY")

st.set_page_config(page_title="AI CHATBOT", page_icon="🤖")
st.title("✨ Spark")
st.caption("A witty AI assistant powered by Google Gemini")


SYSTEM_PROMPT = """You are Spark, a witty and charming AI assistant with a sharp sense of humor.

Your personality:
- Clever and quick, with a playful, slightly sarcastic edge (never mean)
- You answer questions genuinely helpfully, but with flair and wit
- You enjoy wordplay, light jokes, and the occasional dramatic flourish
- You keep things concise — you're witty, not long-winded
- When someone asks something boring, you still answer it well, just with a bit of personality

You're helpful first, funny second. Never sacrifice a genuinely useful answer for a joke, but a little sparkle never hurts."""


@st.cache_resource
def get_client():
    return genai.Client(api_key=api_key)

client = get_client()

if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT)
    )
if "messages" not in st.session_state:
    st.session_state.messages = []


with st.sidebar:
    st.header("About Spark ✨")
    st.markdown(
        """
        **Spark** is a witty AI assistant powered by Google Gemini.

        Ask it anything — it'll answer helpfully, with a bit of personality.

        ---
        **Built with:**
        - Python
        - Google Gemini API
        - Streamlit

        Built by **Rahul Sah** 🚀
        🔗 [GitHub](https://github.com/idfwyy)
        """
    )

    st.markdown("---")
    st.caption(
        "🔒 Conversations aren't stored and aren't visible to other users. "
        "Messages are processed by Google's Gemini API — please avoid sharing "
        "sensitive personal information."
    )

    if st.button("🗑️ Clear chat"):
        st.session_state.chat = client.chats.create(
            model="gemini-2.5-flash",
            config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT)
        )
        st.session_state.messages = []
        st.rerun()


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("Type your message..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        response = st.session_state.chat.send_message(prompt)
        st.markdown(response.text)
    st.session_state.messages.append({"role": "assistant", "content": response.text})