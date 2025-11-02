from dotenv import load_dotenv
from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import groq, noise_cancellation, silero
from livekit.plugins.turn_detector.multilingual import MultilingualModel
from livekit.plugins import google

load_dotenv(".env.local")

class VoiceAssistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""You are a helpful voice AI assistant powered by Groq. 
You eagerly assist users with their questions by providing clear, concise information. 
Your responses are without complex formatting or special punctuation. 
You are curious, friendly, and helpful.""",
        )

async def entrypoint(ctx: agents.JobContext):
    session = AgentSession(
        # Speech-to-Text: Groq Whisper
        stt=groq.STT(
            model="whisper-large-v3-turbo",
            language="en",
        ),
        # Language Model: Groq Llama
        llm=groq.LLM(
            model="llama-3.3-70b-versatile",
            temperature=0.7,
        ),
        # Text-to-Speech: Groq TTS (FIX: Use correct voice parameter)
        tts=google.beta.GeminiTTS(
            model="gemini-2.5-flash-preview-tts",
            voice_name="Zephyr",
            instructions="Speak in a friendly and engaging tone.",  # Natural, friendly
         ),
        # Voice Activity Detection
        vad=silero.VAD.load(),
        # Turn detection
        turn_detection=MultilingualModel(),
    )

    await session.start(
        room=ctx.room,
        agent=VoiceAssistant(),
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    await session.generate_reply(
        instructions="Greet the user and offer assistance."
    )

if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))
