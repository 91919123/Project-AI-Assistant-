from openai import OpenAI
from apikey import api_data
import os
import speech_recognition as sr
import pyttsx3
import webbrowser 

Model = "gpt-5.1"
client = OpenAI(api_key=api_data)

def Reply(question):
    completion = client.chat.completions.create(
        model=Model,
        messages=[
            {"role": "user", "content": question},
            {"role": "system", "content": "You are a helpful assistant."}
        ],
       max_completion_tokens = 1024

    )
    answer = completion.choices[0].message.content
    return answer

#Text to Speech
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)


def speak(command):
    engine.say(command)
    engine.runAndWait()

speak("Hello, I am your AI assistant. How can I help you today?")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print("User said: {}\n".format(query))

    except Exception as e:
        print("Say that again please...")
        return "None"
    return query    

if __name__ == "__main__":
    while True:
        query = takeCommand().lower()
        if query == "none":
            continue

        ans = Reply(query)
        print(ans)
        speak(ans)
        
        if 'open youtube' in query:
            webbrowser.open("http://www.youtube.com")
        if 'open google' in query:
            webbrowser.open("http://www.google.com")
        if "goodbye" in query or "exit" in query or "stop" in query:
            speak("Goodbye! Have a great day.")
            break