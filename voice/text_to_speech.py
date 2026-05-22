import asyncio
import edge_tts
from playsound import playsound
import tempfile
import os


VOICE = "en-GB-RyanNeural"


async def _speak(text):

    temp_file = tempfile.mktemp(
        suffix=".mp3"
    )

    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE,
        rate="-15%",
        pitch="-5Hz"
    )

    await communicate.save(temp_file)

    playsound(temp_file)

    os.remove(temp_file)


def speak(text):

    print(f"Jarvis: {text}")

    asyncio.run(_speak(text))