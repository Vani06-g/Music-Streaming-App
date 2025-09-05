import speech_recognition as sr

print("✅ voice_search.py loaded")

def get_voice_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = recognizer.listen(source)

    try:
        query = recognizer.recognize_google(audio)
        print(f"✅ You said: {query}")
        return query
    except sr.UnknownValueError:
        print("❌ Could not understand audio")
        return "Could not understand audio"
    except sr.RequestError as e:
        print(f"❌ API error: {e}")
        return "API error"