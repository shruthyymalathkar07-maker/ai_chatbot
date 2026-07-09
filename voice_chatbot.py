import re
import speech_recognition as sr
import pyttsx3
from chatbot_ml import get_response

engine = pyttsx3.init()
engine.setProperty("rate", 150)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        return r.recognize_google(audio)
    except:
        return ""

speak("Welcome to Dhanalakshmi College of Engineering admission assistant.")

while True:
    user_input = listen()

    if user_input == "":
        continue

    print("User:", user_input)

    response = get_response(user_input)
print("Bot:", response)

# Clean HTML tags before speaking
clean_response = re.sub("<.*?>", "", response)

speak(clean_response)