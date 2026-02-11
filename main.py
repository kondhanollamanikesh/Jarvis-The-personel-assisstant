import speech_recognition as sr
import sounddevice as sd
from scipy.io.wavfile import write
import pyttsx3
import webbrowser
import numpy as np
import musicLibrary
import requests
import time
from sambanova import SambaNova
# ------------------ TTS ENGINE FIX ------------------
engine = pyttsx3.init(driverName='sapi5')
engine.setProperty('rate', 170)
engine.setProperty('volume', 60.0)

recognizer = sr.Recognizer()
newsapi = "770d08225f1f42ffb70da69a1bf6d11d"

# ------------------ SPEAK FUNCTION ------------------
def speak(text):
    engine.stop()
    engine.say(text)
    engine.runAndWait()

# ------------------ RECORD AUDIO (PCM WAV FIXED) ------------------
def record_audio(filename="input.wav", duration=5, fs=16000):
    print("Listening...")

    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='float32')
    sd.wait()
    sd.stop()   # Release microphone so speaker can work

    audio = np.squeeze(audio)
    audio = (audio * 32767).astype(np.int16)

    write(filename, fs, audio)

# ------------------ SPEECH RECOGNITION ------------------
def recognize_speech():
    record_audio()
    with sr.AudioFile("input.wav") as source:
        audio = recognizer.record(source)
    return recognizer.recognize_google(audio)
def aiprocess(c):
    client = SambaNova(
    api_key="59b640f1-85dd-4105-96e4-85fe0b52efaf",
    base_url="https://api.sambanova.ai/v1",
    )

    response = client.chat.completions.create(
        model="ALLaM-7B-Instruct-preview",
        messages=[{"role":"system","content":"You are a virtual assistant named jarvis skilled in general tasks like alexa and presize information(complete the sentence)"},{"role":"user","content":command}],
        temperature=0.1,
        top_p=0.1
    )

    return response.choices[0].message.content
# ------------------ MAIN LOOP ------------------
if __name__ == "__main__":
    speak("Initializing Jarvis")

    while True:
        try:
            command = recognize_speech().lower()
            print("You said:", command)

            if "jarvis" in command:
                engine.say("Yes, how can I help you")

            elif "open google" in command:
                engine.say("Opening Google")
                webbrowser.open("https://www.google.com")

            elif "open youtube" in command:
                engine.say("Opening YouTube")
                webbrowser.open("https://www.youtube.com")

            elif "open facebook" in command:
                engine.say("Opening Facebook")
                webbrowser.open("https://www.facebook.com")

            elif command.startswith("play"):
                song = command.replace("play", "").strip()
                if song in musicLibrary.music:
                    engine.say(f"Playing {song}")
                    webbrowser.open(musicLibrary.music[song])
                else:
                    engine.say("Song not found")

            elif "news" in command:
                engine.say("Reading top headlines")
                r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")

                if r.status_code == 200:
                    data = r.json()
                    articles = data.get("articles", [])[:5]

                    for article in articles:
                        engine.say(article["description"])
                        time.sleep(0.5)
                else:
                    engine.say("Unable to fetch news")
            

            elif "exit" in command or "stop" in command:
                engine.say("Goodbye")
                break
            else:
                output=aiprocess(command)
                engine.say(output)

        except Exception as e:
            print("Error:", e)
            speak("I didn't understand. Please repeat.")
