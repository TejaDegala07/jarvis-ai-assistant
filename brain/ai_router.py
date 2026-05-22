# AI Router - Routes requests to appropriate handlers
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv(
    "OPENROUTER_API_KEY"
)


def ask_ai(prompt):

    url = (
        "https://openrouter.ai/"
        "api/v1/chat/completions"
    )

    headers = {
        "Authorization":
        f"Bearer {API_KEY}",

        "Content-Type":
        "application/json"
    }

    payload = {
        "model":
        "deepseek/deepseek-chat",

        "messages": [
            {
                "role": "system",
                "content": (
                    "You are Jarvis, "
                    "Tony Stark's assistant. "
                    "Speak naturally, "
                    "like a calm human. "
                    "Keep answers short, "
                    "smart and elegant."
                )
            },

            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            json=payload
        )

        result = response.json()

        return result[
            "choices"
        ][0]["message"]["content"]

    except Exception:

        return (
            "I am unable to "
            "think right now, boss."
        )