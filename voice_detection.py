import speech_recognition as sr


def listen_to_user():

    recognizer = sr.Recognizer()

    # Use the microphone
    with sr.Microphone() as source:

        print("\n🎤 Listening...")
        print("Please speak now...")

        # Adjust for background noise
        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:

            # Listen to the user
            audio = recognizer.listen(source)

            print("🔄 Converting your voice to text...")

            # Convert speech to text
            text = recognizer.recognize_google(audio)

            return text

        except sr.UnknownValueError:

            print("❌ Sorry, I could not understand your voice.")
            return ""

        except sr.RequestError as error:

            print("❌ Speech recognition service error:")
            print(error)
            return ""