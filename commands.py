import webbrowser
import datetime
import wikipedia
import pywhatkit

def handle_command(command, speak):

    if "open youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")

    elif "open google" in command:
        webbrowser.open("https://google.com")
        speak("Opening Google")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + time)

    elif "search" in command:
        query = command.replace("search", "").strip()
        if query:
            pywhatkit.search(query)
            speak("Searching Google")
        else:
            speak("What should I search?")

    elif "play" in command:
        song = command.replace("play", "").strip()
        if song:
            pywhatkit.playonyt(song)
            speak("Playing " + song)
        else:
            speak("Which song should I play?")

    elif "wikipedia" in command:
        topic = command.replace("wikipedia", "").strip()
        if topic:
            result = wikipedia.summary(topic, sentences=2)
            speak(result)
        else:
            speak("Please say a topic for Wikipedia")

    else:
        speak("Sorry I did not understand the command")