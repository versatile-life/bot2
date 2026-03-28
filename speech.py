import pyttsx3

engine = pyttsx3.init()

def speak(text, lang):
    engine.say(text)
    engine.runAndWait()

def listen(lang):
    # Simplified (replace with Vosk)
    return input("Speak (type instead): ")