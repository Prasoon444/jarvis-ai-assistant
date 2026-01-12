import speech_recognition as sr
import webbrowser as wb
import pyttsx3
import music_library
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os 


r = sr.Recognizer()
newsapi = "d093053d72bc40248998159804e0e67d"


def speak_old(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def speak(text):
    tts = gTTS(text)
    tts.save("temp.mp3")
    pygame.mixer.init()
    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove("temp.mp3")



def aiProcess(c):
    client = OpenAI(
    api_key="api key")

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {"role": "system", "content": "You are a virtual assistant named Jarvis, skilled in general tasks like Alexa and Google Cloud. Give short responses"},
            {"role": "user", "content": c}
        ]
    )

    return (response.output_text)

def processCommand(c):
    if ("open google" in c.lower()):
        wb.open("https://google.com")
    elif ("open youtube" in c.lower()):
        wb.open("https://youtube.com")
    elif ("open instagram" in c.lower()):
        wb.open("https://instagram.com")
    elif ("open spotify" in c.lower()):
        wb.open("https://spotify.com")
    elif (c.lower().startswith("play")):
        song = c.lower().split(" ")[1]
        link = music_library.music[song]
        wb.open(link)
    elif ("news" in c.lower()):
        speak("Fetching latest news sir")
        req = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
        if req.status_code == 200:
            data = req.json()
            articles = data.get('articles',[])
            for article in articles:
                speak(article['title'])
    else:
        output = aiProcess(command)
        speak(output)


if (__name__) == "__main__":
    speak("Jarvis at your service sir")
    #Listen for the wake word Jarvis
    while True :
        r = sr.Recognizer()
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source,timeout=2,phrase_time_limit=1)
            word = r.recognize_google(audio)
            print(word)
            if ("jarvis" in word.lower()):
                speak("Yes sir")
                #Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    print(command)
                    processCommand(command)

        except Exception as e:
            print(f"Error ; {e}")

