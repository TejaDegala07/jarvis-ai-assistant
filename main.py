from voice.text_to_speech import speak
from voice.speech_to_text import listen

from personality.greetings import (
    get_greeting
)

from brain.intent_engine import (
    process_command
)
def confirm_action():

    speak(
        "Boss, should I continue?"
    )

    answer = listen()

    if (
        "yes" in answer
        or "continue" in answer
    ):

        return True

    speak(
        "Action cancelled."
    )

    return False


def main():

    # Startup greeting
    speak(get_greeting())

    while True:

        # Listen continuously
        command = listen()

        if not command:
            continue

        print(f"Detected: {command}")

        # Wake word
        if "jarvis" in command:

            # Remove wake word
            command = (
                command
                .replace("jarvis", "")
                .strip()
            )

            # Only "Jarvis"
            if not command:

                speak(
                    "Yes boss?"
                )

                continue

            # Stop Jarvis
            if (
                "stop" in command
                or "exit" in command
                or "shutdown yourself"
                in command
            ):

                speak(
                    "Goodbye boss."
                )

                break

            # Process command
            result = process_command(
                command
            )

            # Speak response
            speak(result)


if __name__ == "__main__":
    main()