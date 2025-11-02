# 🎤 LIVE-KIT Voice AI Assistant 🤖

A production-ready, real-time voice AI assistant powered by Groq, Google Gemini, and LiveKit.  
Talk to your agent using natural speech—get instant, intelligent responses with a beautiful Streamlit frontend.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?logo=python" />
  <img src="https://img.shields.io/badge/Streamlit-1.51.0-ff4b4b?logo=streamlit" />
  <img src="https://img.shields.io/badge/LiveKit-1.0.17-764ba2?logo=webrtc" />
  <img src="https://img.shields.io/badge/Groq-Whisper%20%7C%20Llama-3.3-70b-versatile-00bfae?logo=groq" />
  <img src="https://img.shields.io/badge/Google-Gemini%20TTS-4285f4?logo=google" />
</p>

---

## ✨ Features

- 🎧 Real-time speech recognition (Groq Whisper)
- 🧠 Intelligent responses (Groq Llama 3.3)
- 🔊 Natural text-to-speech (Google Gemini)
- 🎙️ Noise cancellation for clear audio
- 💬 Multilingual turn detection
- 🌐 WebRTC audio/video via LiveKit
- 🖥️ Modern Streamlit frontend

---

## 🚀 Quickstart

### 1. Clone & Install

```bash
git clone https://github.com/sanhariharan/livekit-voice-agent.git
cd livekit-voice-agent/livekit-groq-agent
pip install -r requirements.txt
```

### 2. Set Environment Variables

Create a `.env.local` file (not tracked by git):

```
LIVEKIT_API_KEY=your_key
LIVEKIT_API_SECRET=your_secret
LIVEKIT_URL=https://your.livekit.server
```

### 3. Start the Agent

```bash
uv run agent.py dev
```

### 4. Launch the Frontend

```bash
streamlit run streamlit_app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## 🖥️ Usage

1. Enter a room name and your name in the sidebar.
2. Click **Start Agent Session**.
3. Speak clearly—your agent will listen and reply in a natural voice.
4. Use the LiveKit Playground or the embedded web interface to join the call.

---

## 🛠️ Technology Stack

- **Python 3.13+**
- **Streamlit** (UI)
- **LiveKit** (WebRTC backend)
- **Groq Whisper** (Speech-to-Text)
- **Groq Llama 3.3** (LLM)
- **Google Gemini TTS** (Text-to-Speech)
- **Noise Cancellation** (BVC)
- **Multilingual Turn Detection** (Silero)

---

## 🏗️ Architecture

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
│Frontend │    │  Voice Agent   │
│         │    │  (Backend)     │
│         │    │ STT→LLM→TTS   │
└─────────┘    └────────────────┘
```

---

## 📄 License

MIT

---

## 🙏 Acknowledgements

- [LiveKit](https://livekit.io/)
- [Groq](https://groq.com/)
- [Google Gemini](https://ai.google.dev/gemini-api/docs/tts)
- [Streamlit](https://streamlit.io/)

---
