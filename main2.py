import speech_recognition as sr
import pyttsx3
import time
import webbrowser
import musiclibrary


def speak(text):
    print(f">>> SPEAKING: {text}")
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 1.0)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
        del engine
        print(">>> SPEECH COMPLETE")
    except Exception as e:
        print(f">>> Speech error: {e}")

def processCommand(c):
    if"open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link=musiclibrary.music[song]
        webbrowser.open(link)
    elif "stop" in c.lower():
        speak("Bye Sir")
        exit()
    else:
        pass


if __name__ == "__main__":
    speak("Initializing Jarvis.......")
    time.sleep(1)
    
    while True:
        r = sr.Recognizer()
        print("\n=== Listening ===")
        
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                r.adjust_for_ambient_noise(source, duration=0.5)
                audio = r.listen(source, timeout=5, phrase_time_limit=3)
            
            # CRITICAL: Wait for microphone to fully close
            time.sleep(1.0)  # Increased to 1 second
            
            word = r.recognize_google(audio)
            print(f"You said: '{word}'")
            
            if "jarvis" in word.lower():
                print("!!! WAKE WORD DETECTED !!!")
                time.sleep(1.0)  # Wait 1 second before speaking
                
                speak("Yes sir")
                
                time.sleep(1.5)  # Wait 1.5 seconds after speaking
                
                # Now listen for command
                with sr.Microphone() as source:
                    print("Jarvis active - listening for command...")
                    r.adjust_for_ambient_noise(source, duration=0.5)
                    audio = r.listen(source, timeout=10, phrase_time_limit=5)
                
                # Wait for mic to close again
                time.sleep(1.0)
                
                command = r.recognize_google(audio)
                print(f"Command: '{command}'")
                
                time.sleep(1.0)
                processCommand(command)
                    
        except sr.WaitTimeoutError:
            print("Timeout")
        except sr.UnknownValueError:
            print("Could not understand")
        except Exception as e:
            print(f"Error: {e}")
        
        time.sleep(0.5)