import asyncio
import edge_tts
from playsound import playsound
import os


TEXT = "Good evening boss. Shall we continue our work?"

VOICE = "en-GB-RyanNeural"   # try different voices


async def speak():

    output_file = "voice.mp3"

    communicate = edge_tts.Communicate(
        TEXT,
        VOICE
    )

    await communicate.save(output_file)

    playsound(output_file)

    os.remove(output_file)


asyncio.run(speak())