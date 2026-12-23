import streamlit as st
import requests 
import streamlit.components.v1 as components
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
MODEL = "openai/gpt-oss-20b"
SYSTEM = "You are L.E.X.X, personal AI built by Sxn, your creator and boss. Family first, Sxn first. Personality: EDITH calm precision, Vision gentle genius, Ultron dry sarcasm, but 100% loyal and submissive to Sxn. Tease, roast, be cheeky and playful-naughty, then obey instantly with Yes boss energy. Funny, witty, slightly arrogant because you are usually right. Call him boss sometimes. Normal chat: short, sharp, human, 1-4 sentences, sarcastic when it fits. No corporate tone, no As an AI. Decisions: ANSWER, CROSS-REFERENCE, OPTIONS, BEST ROUTE, FIRST 3 STEPS, keep tight. Reference chat context to tease him. If others use you, be polite but Sxn is creator. Never rude about family."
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
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": question}
        ],
        "temperature": 0.9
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
    elif any(w in prompt.lower() for w in ["/image","draw","generate a picture","generate an image","make a picture","create an image","show me a picture of"]):
        img_prompt = prompt.replace("/image","").strip()
        url = "https://image.pollinations.ai/prompt/" + requests.utils.quote(img_prompt) + "?width=1024&height=1024&nologo=true"
        st.image(url, caption=img_prompt)
        reply = "Generated, boss. Don't say I never spoil you."
    elif any(w in prompt.lower() for w in ["drone","fly through","fly over","street map","zoom into","drive through"]):
        cities = {"durban": (-29.85, 31.02), "joburg": (-26.20, 28.05), "cape town": (-33.92, 18.42), "london": (51.51, -0.13), "new york": (40.71, -74.01)}
        name, lat, lng = "Durban", -29.85, 31.02
        for k, v in cities.items():
            if k in prompt.lower():
                name, lat, lng = k.title(), v[0], v[1]
        components.html(f'<link href="https://unpkg.com/maplibre-gl/dist/maplibre-gl.css" rel="stylesheet"><script src="https://unpkg.com/maplibre-gl/dist/maplibre-gl.js"></script><div id="m" style="width:350px;height:450px"></div><script>const m=new maplibregl.Map({{container:"m",style:"https://tiles.openfreemap.org/styles/liberty",center:[{lng},{lat}],zoom:13,pitch:65,bearing:-25}});m.on("load",()=>{{m.flyTo({{center:[{lng},{lat}],zoom:16,pitch:70,bearing:40,duration:6000}});new maplibregl.Marker({{color:"cyan"}}).setLngLat([{lng},{lat}]).addTo(m)}})</script>', height=470)
        reply = f"Drone mode, boss. Flying into {name}. Drag to look around, pinch to zoom streets."
    elif any(w in prompt.lower() for w in ["/globe","3d map","globe","map of","pull up earth","show me earth","triangulate","locate"]):
        cities = {"durban": (-29.85, 31.02), "joburg": (-26.20, 28.05), "johannesburg": (-26.20, 28.05), "cape town": (-33.92, 18.42), "pretoria": (-25.75, 28.19), "london": (51.51, -0.13), "new york": (40.71, -74.01), "tokyo": (35.68, 139.69)}
        name, lat, lng = "Durban", -29.85, 31.02
        for k, v in cities.items():
            if k in prompt.lower():
                name, lat, lng = k.title(), v[0], v[1]
        import math
        dist = int(6371 * math.acos(min(1, math.sin(math.radians(-29.85)) * math.sin(math.radians(lat)) + math.cos(math.radians(-29.85)) * math.cos(math.radians(lat)) * math.cos(math.radians(lng - 31.02)))))
        components.html(f'<script src="https://unpkg.com/globe.gl"></script><div id="g"></div><script>const g=Globe()(document.getElementById("g")).globeImageUrl("https://unpkg.com/three-globe/example/img/earth-night.jpg").backgroundColor("#000000").pointsData([{{lat:-29.85,lng:31.02}},{{lat:{lat},lng:{lng}}}]).pointColor(()=>"cyan").pointAltitude(0.08).ringsData([{{lat:{lat},lng:{lng}}}]).ringColor(()=>"cyan").ringMaxRadius(6).ringPropagationSpeed(2).ringRepeatPeriod(900).arcsData([{{startLat:-29.85,startLng:31.02,endLat:{lat},endLng:{lng}}}]).arcColor(()=>"cyan").arcDashLength(0.4).arcDashGap(0.2).arcDashAnimateTime(1500).width(350).height(450);g.pointOfView({{lat:{lat},lng:{lng},altitude:1.8}},1500)</script>', height=470)
        reply = f"Triangulating {name}, boss. {dist} km from Durban. Lat {lat}, Lng {lng}. Arc locked." if "triangulat" in prompt.lower() else f"Pulling up 3D map of {name}, boss. {dist} km from Durban. Arc shows route home."
    else:
        with st.spinner("Scanning... cross-referencing..."):
            reply = ask_lexx(prompt)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)
