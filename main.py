import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
import os
from dotenv import load_dotenv
from client import aiProcess

load_dotenv()

newsapi = os.getenv("NEWS_API_KEY")


recognizer = sr.Recognizer()


def speak(text):
    voice = pyttsx3.init('sapi5')
    voice.setProperty('volume', 1.0)
    voice.say(text)
    voice.runAndWait()
    voice.stop()

def processcommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open linkedin" in c.lower():
            webbrowser.open("https://linkedin.com")
    elif "open youtube" in c.lower():
            webbrowser.open("https://youtube.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get(
    "https://newsapi.org/v2/top-headlines",
    params={
        "country": "us",
        "apiKey": newsapi
    }
)

        print(r.status_code)

        data = r.json()

        print(data)

        articles = data.get("articles", [])

        for article in articles[:5]:
         speak(article["title"])

    else :
       
        #let genai handle the request 
        #call the function from client.py
        output = aiProcess(c)
        speak(output)


if __name__ == "__main__":
 speak("Initializing jarvis")

 while True:
   
    # listen to the wake word jarvis 
    #obtain the audio from microphone
    r = sr.Recognizer()
    print("recognizing....")
    try:
        with sr.Microphone() as source:
            print("listning...")
            audio = r.listen(source , timeout=5, phrase_time_limit=5)
        word = r.recognize_google(audio)
        
        if word.lower().strip() == "jarvis":
         speak("am here")
         
         # listen for command
         with sr.Microphone() as source:
                print ("jarvis active...")
                audio = r.listen(source)
                command = r.recognize_google(audio)
                processcommand(command)


    except Exception as e:  
        print("Error:", type(e).__name__, e)
