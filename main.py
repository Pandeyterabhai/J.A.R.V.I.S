import speech_recognition as sr
import webbrowser
import pyttsx3 
import subprocess
import musicLibrary

recognizer = sr.Recognizer()
engine = pyttsx3.init()


def speak(text):
    safe_text = text.replace("'", "''")
    ps = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        f"$s.Speak('{safe_text}'); "
        "$s.Dispose()"
    )
    subprocess.run(
        ["powershell.exe", "-NoProfile", "-STA", "-Command", ps],
        timeout=10,
        check=False,
        creationflags=subprocess.CREATE_NO_WINDOW,
    ) 
    


def processCommand(command):
    if "open youtube" in command.lower():
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open google" in command.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "open facebook" in command.lower():
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
    elif "open instagram" in command.lower():
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")
    elif "open twitter" in command.lower():
        speak("Opening Twitter")
        webbrowser.open("https://www.twitter.com")
    elif "open gmail" in command.lower():
        speak("Opening Gmail")
        webbrowser.open("https://mail.google.com")
    elif "open pw" in command.lower():
        speak("Opening PW")
        webbrowser.open("https://www.pw.live")
    elif "open linkedin" in command.lower():
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com") 
    
    elif command.lower().startswith("play"):
        parts = command.lower().split(maxsplit=1)

        if len(parts) < 2:
            speak("Please specify a song name.")
        else:
            song = parts[1].strip()
            link = musicLibrary.music.get(song)

            if link:
                speak(f"Playing {song}")
                webbrowser.open(link)
            else:
                speak("Sorry, I couldn't find that song.")

    else:
        speak("Sorry, I didn't understand that command.")
    

if __name__ == "__main__":
    speak("Initializing JARVIS...")
    

      #listen for Wake word 

    r=sr.Recognizer()
   
    
   
while True: 
    try:
        with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source,timeout=5,phrase_time_limit=10)
        command = r.recognize_google(audio)
        print("recognizing...")
    
        if command.lower() == "jarvis":
             speak("Yes Sir")
            #listen for command 
             with sr.Microphone() as source:
                        print("J.A.R.V.I.S is listening...")
                        audio = r.listen(source,timeout=5,phrase_time_limit=10 )
                        command = r.recognize_google(audio)
                        print("recognizing...")
                        print("You said: " + command)

                        processCommand(command)
                        
    except Exception as e:
        print("error ; {0}".format(e))
