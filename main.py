from speech_engine import speak
from listener import listen
from commands import handle_command

def main():

    speak("Hello Manya. Your voice assistant is ready.")

    while True:

        command = listen()

        if command == "exit":
            speak("Goodbye")
            break

        handle_command(command, speak)


if __name__ == "__main__":
    main()