import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import wikipedia
import pyjokes


# Initialize speech engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        speak("I am listening")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"You said: {query}\n")
        return query.lower()

    except Exception:
        speak("Sorry, I didn't understand. Please say again.")
        return None

# Main program
speak("Hello! I am your voice assistant. How can I help you?")

while True:
    query = take_command()

    if query is None:
        continue

    # Wikipedia Search
    if "wikipedia" in query:
        speak("Searching Wikipedia...")
        query = query.replace("wikipedia", "")
        result = wikipedia.summary(query, sentences=2)
        speak("According to Wikipedia")
        speak(result)

    # Open Google
    elif "open google" in query:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    # Tell Time
    elif "time" in query:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time}")

    #Tell Joke
    elif "tell me a joke" in query or "joke" in query:
        joke = pyjokes.get_joke()
        print(f"Assistant: {joke}")
        speak(joke)

    # Stop Command
    elif "stop" in query or "bye" in query:
        speak("Goodbye, have a great day!")
        break

    


