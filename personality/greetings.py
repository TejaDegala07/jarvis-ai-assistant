import random
from datetime import datetime


def get_greeting():

    hour = datetime.now().hour

    greetings = {

        "morning": [
            "Good morning boss.",
            "Morning sir.",
            "Hope you are ready for a productive day."
        ],

        "afternoon": [
            "Good afternoon boss.",
            "Hello sir.",
            "Hope your work is going well."
        ],

        "evening": [
            "Good evening boss.",
            "Working late again, sir?",
            "Ready to continue?"
        ]
    }

    if 5 <= hour < 12:
        return random.choice(
            greetings["morning"]
        )

    elif 12 <= hour < 18:
        return random.choice(
            greetings["afternoon"]
        )

    return random.choice(
        greetings["evening"]
    )