import streamlit as st
import asyncio
from livekit import api
from livekit.api import AccessToken, VideoGrant
import os
from dotenv import load_dotenv

load_dotenv(".env.local")
import sys
print('Python exec:', sys.executable)

# Page configuration
st.set_page_config(
    page_title="🎤 Voice AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
</style>
""", unsafe_allow_html=True)

# Get credentials from environment
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
LIVEKIT_URL = os.getenv("LIVEKIT_URL")

def get_access_token(room_name: str, participant_name: str) -> str:
    """Generate LiveKit access token for frontend to connect"""
    token = AccessToken(
        api_key=LIVEKIT_API_KEY,
        api_secret=LIVEKIT_API_SECRET,
        identity=participant_name,
        name=participant_name,
    )
    token.add_grant(VideoGrant(room_join=True, room=room_name))
    return token.to_jwt()


# Main app layout
st.title("🎤 Voice AI Assistant")
st.subheader("Talk to your AI-powered voice agent!")

# Sidebar configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    room_name = st.text_input(
        "Room Name",
        value="voice-agent-demo",
        help="Name of the LiveKit room to join"
    )
    
    participant_name = st.text_input(
        "Your Name",
        value="User",
        help="Your participant name"
    )
    
    st.divider()
    st.info(f"""
    📡 **Connection Details:**
    - Server: {LIVEKIT_URL}
    - Room: {room_name}
    - Participant: {participant_name}
    """)

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    ### 🎯 How to Use:
    
    1. **Enter a room name** and your name in the sidebar
    2. **Click "Start Agent Session"** to connect
    3. **Speak clearly** - the agent will listen and respond
    4. **Wait for the agent to reply** in a natural voice
    5. **Continue the conversation** naturally
    
    ### ✨ Features:
    - 🎧 Real-time speech recognition (Groq Whisper)
    - 🧠 Intelligent responses (Groq Llama)
    - 🔊 Natural text-to-speech (Google Gemini)
    - 🎙️ Noise cancellation for clear audio
    - 💬 Multilingual turn detection
    """)

with col2:
    st.markdown("""
    ### 📊 Current Status
    
    **Agent:** ✅ Running  
    **STT:** Groq Whisper  
    **LLM:** Groq Llama 3.3  
    **TTS:** Google Gemini  
    
    ---
    
    ### 🚀 Technology Stack
    - LiveKit: WebRTC
    - Speech: Groq API
    - Frontend: Streamlit
    """)

st.divider()

# Connection instructions
st.markdown("### 🔗 Frontend Connection")

col1, col2 = st.columns(2)

with col1:
    if st.button("🎬 Start Agent Session", use_container_width=True, type="primary"):
        try:
            token = get_access_token(room_name, participant_name)
            st.success(f"✅ Connected to room: **{room_name}**")
            
            st.markdown("""
            ### 📱 Join the call:
            
            Your agent is now ready! To see the video interface:
            
            **Option 1: Use LiveKit Playground**
            1. Go to: https://agents-demo.livekit.io
            2. Enter your LiveKit URL
            3. Enter room name: `{}`
            4. Click Join
            
            **Option 2: Use Web Component** (See code below)
            """.format(room_name))
            
            st.code(token, language="text")
            
        except Exception as e:
            st.error(f"❌ Connection error: {str(e)}")

with col2:
    st.markdown("""
    ### 💡 Tips:
    
    - **Clear audio** leads to better recognition
    - **Speak naturally** - no need to be robotic
    - **Wait for VAD** (Voice Activity Detection) to trigger
    - **Agent uses multilingual** detection
    - **Be patient** while LLM generates response
    """)

st.divider()

# HTML/JavaScript for embedded interface
st.markdown("### 🌐 Browser-Based Interface (Alternative)")

html_code = """
<!DOCTYPE html>
<html>
<head>
    <title>Voice AI Assistant</title>
    <script src="https://cdn.jsdelivr.net/npm/livekit-client@latest/dist/livekit.umd.js"></script>
</head>
<body style="font-family: Arial; margin: 20px;">
    <h2>🎤 Voice AI Assistant</h2>
    <div id="video-container" style="width: 100%; max-width: 600px; margin: 20px 0; border: 2px solid #667eea; border-radius: 10px; background: black; aspect-ratio: 16/9;">
    </div>
    
    <div style="margin: 20px 0;">
        <input type="text" id="url" placeholder="LiveKit Server URL" value="{livekit_url}">
        <input type="text" id="token" placeholder="Access Token" style="width: 100%; margin: 10px 0;">
        <input type="text" id="room" placeholder="Room Name" value="{room_name}">
        <button onclick="connect()" style="padding: 10px 20px; background: #667eea; color: white; border: none; border-radius: 5px; cursor: pointer;">
            Connect
        </button>
    </div>
    
    <div id="status" style="padding: 10px; background: #f0f0f0; border-radius: 5px;"></div>

    <script>
        const LiveKit = window.LivekitClient;

        async function connect() {{
            const url = document.getElementById('url').value;
            const token = document.getElementById('token').value;
            const room = document.getElementById('room').value;
            
            try {{
                const room_obj = new LiveKit.Room();
                const container = document.getElementById('video-container');
                
                room_obj.on(LiveKit.RoomEvent.ParticipantConnected, (participant) => {{
                    console.log('Participant connected:', participant.identity);
                    document.getElementById('status').innerText = '✅ Connected! Agent: ' + participant.identity;
                }});
                
                room_obj.on(LiveKit.RoomEvent.AudioPlaybackStarted, () => {{
                    document.getElementById('status').innerText = '🔊 Audio playing...';
                }});
                
                room_obj.on(LiveKit.RoomEvent.Disconnected, () => {{
                    document.getElementById('status').innerText = '❌ Disconnected';
                }});
                
                await room_obj.connect(url, token, {{ autoSubscribe: true }});
                await room_obj.localParticipant.enableAudio();
                await room_obj.localParticipant.enableVideo();
                
                LiveKit.participantAudioTracks(room_obj.participants).forEach(track => {{
                    const audio = new Audio();
                    audio.srcObject = new MediaStream([track.track]);
                    audio.play();
                }});
                
                document.getElementById('status').innerText = '✅ Connected to ' + room + '!';
            }} catch (error) {{
                document.getElementById('status').innerText = '❌ Error: ' + error.message;
            }}
        }}
    </script>
</body>
</html>
"""

with st.expander("📟 See HTML/JavaScript Code"):
    st.code(html_code.format(
        livekit_url=LIVEKIT_URL,
        room_name=room_name
    ), language="html")

st.divider()

# Instructions
st.markdown("""
## 🚀 Full Setup Guide

### Step 1: Ensure Agent is Running
```bash
uv run agent.py dev
```
This starts your agent in development mode.

### Step 2: Run Streamlit Frontend
```bash
streamlit run streamlit_app.py
```

### Step 3: Connect via Browser
- Open the Streamlit app (usually http://localhost:8501)
- Enter room name and your name
- Click "Start Agent Session"
- Use LiveKit Playground or embedded interface to call

### Step 4: Talk to Your Agent!
- Speak clearly into microphone
- Agent will listen and respond
- Conversation continues naturally

## 📊 Architecture

```
┌─────────────┐
│ Your Voice  │
│ (Browser)   │
└──────┬──────┘
       │
    WebRTC
       │
┌──────▼──────────────────┐
│   LiveKit Signaling     │
│   (Connection Hub)      │
└──────┬───────────────┬──┘
       │               │
       │               │
┌──────▼──┐    ┌──────▼─────────┐
│  Your   │    │  Voice Agent   │
│Frontend │    │  (Backend)     │
│         │    │ STT→LLM→TTS   │
└─────────┘    └────────────────┘
```

## 🎓 For Students

This setup is perfect because:
- ✅ **Free TTS** (Google Gemini)
- ✅ **Free STT** (Groq Whisper)
- ✅ **Free LLM** (Groq Llama)
- ✅ **Easy frontend** (Streamlit)
- ✅ **Professional quality** (production-ready)
""")

# Footer
st.divider()
st.caption("🎤 Voice AI Assistant ,powered by google(x)groq")