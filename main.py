import streamlit as st
import requests

# --- UI SETTINGS ---
st.set_page_config(page_title="AlphaGen Nexus", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #0e1117; color: white; }
    [data-testid="stSidebar"] { background-color: #161b22; }
    footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# --- BACKEND ---
API_KEY = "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"

if 'limit' not in st.session_state: st.session_state.limit = 0
if 'history' not in st.session_state: st.session_state.history = []

# --- SIDEBAR ---
with st.sidebar:
    st.title("☰ AlphaGen Menu")
    st.markdown("---")
    st.markdown("### 📁 Project Files")
    st.caption("📄 main.py")
    st.divider()
    st.write(f"Apps Today: {st.session_state.limit}/10")

# --- MAIN EDITOR ---
st.title("🚀 AlphaGen Professional Builder")
user_prompt = st.chat_input("Apni app ka idea likhen...")

if user_prompt:
    if st.session_state.limit >= 10:
        st.error("Daily limit khatam!")
    else:
        with st.spinner("AI is building your app..."):
            url = "https://api.groq.com/openai/v1/chat/completions"
            headers = {"Authorization": f"Bearer {API_KEY}"}
            payload = {
                "model": "llama3-8b-8192",
                "messages": [{"role": "user", "content": f"Create Streamlit code for: {user_prompt}"}]
            }
            res = requests.post(url, json=payload, headers=headers)
            code = res.json()['choices'][0]['message']['content']
            st.session_state.limit += 1
            st.session_state.history.append(user_prompt[:20])
            st.code(code, language="python")

