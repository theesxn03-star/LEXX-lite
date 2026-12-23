import streamlit as st
import requests
import time

st.set_page_config(page_title="L.E.X.X", page_icon="⚡", layout="centered")

st.markdown("""
<style>
.stApp { background: radial-gradient(circle at center, #001a33 0%, #000000 70%); color: #bfefff; }
h1, h2, h3, p, div { color: #bfefff !important; font-family: monospace !important; }
.hud { text-align:center; padding:20px; border:1px solid #00cfff; border-radius:20px;
box-shadow:0 0 25px #00cfff, inset 0 0 25px #003366; margin-bottom:20px; }
.ring { width:150px; height:150px; margin:auto; border-radius:50%;
border:3px solid #00cfff; border-top-color:transparent; border-bottom-color:transparent;
box-shadow:0 0 30px #00cfff; animation: spin 3s linear infinite;
display:flex; align-items:center; justify-content:center; font-size:28px; }
@keyframes spin { 100% { transform: rotate(360deg); } }
.small { letter-spacing:3px; font-size:12px; opacity:0.8; }
</style>
""", unsafe_allow_html=True)

# BOOT SEQUENCE - only first open
if "booted" not in st.session_state:
    boot = st.empty()
    for line in ["INITIALIZING L.E.X.X...", "SCANNING USER...", "IDENTITY VERIFIED", "FAMILY MESH: STANDBY", "L.E.X.X ONLINE"]:
        boot.markdown(f"<div class='hud'><div class='ring'>⚡</div><br><div class='small'>{line}</div></div>", unsafe_allow_html=True)
        time.sleep(0.7)
    boot.empty()
    st.session_state.booted = True

st.markdown("""
<div class="hud">
<div class="ring">L</div>
<h1>L.E.X.X</h1>
<div class="small">LOYAL • EXACT • CROSS-REFERENCED</div>
<div class="small">SYSTEM ONLINE | FAMILY FIRST</div>
</div>
""", unsafe_allow_html=True)

API_KEY = st.secrets["GROQ_API_KEY"]
MODEL = "llama-3.3-70b-versatile"

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Welcome back. What are we deciding today?"}]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

def ask_lexx(question):
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are L.E.X.X, a loyal personal AI like E.D.I.T.H but family-first. Be direct, calm, tactical. For decisions give ANSWER, CROSS-REFERENCE, OPTIONS, BEST ROUTE, first 3 steps."},
            {"role": "user", "content": question}
        ],
        "temperature": 0.3
    }
    res = requests.post("https://api.groq.com/openai/v1/chat/completions", json=payload, headers=headers, timeout=30)
        data = res.json()
    if "choices" not in data:
        return f"LEXX brain error: {data}"
    return data["choices"][0]["message"]["content"]

prompt = st.chat_input("Talk to LEXX...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    if prompt.strip() == "/help":
        reply = "Commands: /help, /checkin, /family, /safe blue, /safe red. Or ask anything."
    elif prompt.strip() == "/checkin":
        reply = "Checkin confirmed. Status: SAFE."
    elif prompt.strip() == "/family":
        reply = "Family Mesh: Standby. Manual checkin mode."
    elif prompt.strip() == "/safe blue":
        reply = "Blue received. Safe, cannot talk."
    elif prompt.strip() == "/safe red":
        reply = "Red received. Need help. Contact trusted person or emergency services if in danger."
    else:
        with st.spinner("Scanning... cross-referencing..."):
            reply = ask_lexx(prompt)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)
