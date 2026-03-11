import speech_recognition as sr
import pyttsx3
import openai
openai.api_key = "YOUR_API_KEY_HERE"
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print("You:", text)
        return text
    except:
        return ""

def ai_reply(user_text):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a friendly talking by Nova."},
            {"role": "user", "content": user_text}
        ]
    )
    return response["choices"][0]["message"]["content"]

speak("Hello, I am Nova, How are you Mohit")

while True:
    user_input = listen()
    
    if user_input.lower() in ["exit", "wait wait wait","stop"]:
        speak("See you Next time!")
        break
    
    if user_input != "":
        reply = ai_reply(user_input)
        print("AI:", reply)

        speak(reply)
