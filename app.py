import streamlit as st
import requests

# -----------------------------
# CONFIG
# -----------------------------
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3:8b"

# -----------------------------
# PAGE SETTINGS
# -----------------------------
st.set_page_config(page_title="AI Therapy Chat", layout="centered")

# -----------------------------
# CUSTOM CSS (FIXED COLORS + 30px FONT)
# -----------------------------
st.markdown("""
<style>

/* GLOBAL */
html, body, [class*="css"] {
    font-size: 30px !important;
    color: #ffffff !important;
    background-color: #0e1117;
}

/* TITLE */
h1 {
    font-size: 40px !important;
    font-weight: 700;
}

/* INPUT FIELD */
.stTextInput input {
    font-size: 30px !important;
    color: #ffffff !important;
    background-color: #1e1e1e !important;
    border-radius: 10px;
    padding: 10px;
}

/* BUTTON */
.stButton button {
    font-size: 28px !important;
    color: white !important;
    background-color: #333 !important;
    border-radius: 10px;
    padding: 10px 20px;
}

/* CHAT BUBBLES */
.chat-box {
    padding: 15px;
    border-radius: 12px;
    margin-bottom: 12px;
    font-weight: 500;
}

/* USER */
.user {
    background-color: #cce5ff;
    color: #000000 !important;
}

/* BOT */
.bot {
    background-color: #d4edda;
    color: #000000 !important;
}

/* LABEL */
label {
    color: #ffffff !important;
}

/* PLACEHOLDER */
::placeholder {
    color: #aaaaaa !important;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# SESSION STATE
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# HEADER
# -----------------------------
st.title("🧠 AI Therapy Agent")

# -----------------------------
# DISPLAY CHAT
# -----------------------------
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f'<div class="chat-box user">🧑 {msg["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="chat-box bot">🤖 {msg["content"]}</div>', unsafe_allow_html=True)

# -----------------------------
# INPUT
# -----------------------------
user_input = st.text_input("Talk to your AI therapist:")

# -----------------------------
# OLLAMA FUNCTION
# -----------------------------
def get_ollama_response(prompt):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": f"You are a calm, empathetic AI therapist. Respond thoughtfully.\n\nUser: {prompt}\nTherapist:",
                "stream": False
            }
        )
        return response.json().get("response", "No response from model.")
    except Exception as e:
        return f"Error: {str(e)}"

# -----------------------------
# HANDLE SEND
# -----------------------------
if st.button("Send") and user_input:
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Get model response
    reply = get_ollama_response(user_input)

    # Add assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    st.rerun()