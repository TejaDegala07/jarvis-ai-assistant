# Speech to Text - Converts audio to text
import speech_recognition as sr


recognizer = sr.Recognizer()


def listen():

    with sr.Microphone() as source:

        recognizer.adjust_for_ambient_noise(
            source,
            duration=1
        )

        print("Listening...")

        try:

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=6
            )

            text = recognizer.recognize_google(audio)

            print("You said:", text)

            return text.lower()

        except:
            return ""