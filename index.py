import datetime
import webbrowser
import os
import random

def speak(text):
    print("AI:", text)

def run_assistant():
    print("🤖 Assistant started (type your commands)")

    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs.",
        "Why was the computer cold? Because it forgot to close Windows.",
        "I would tell you a coding joke, but it has too many bugs."
    ]

    while True:
        command = input("You: ").lower()

        # Greetings
        if "hello" in command or "hi" in command:
            speak("Hello! How can I help you?")

        elif "how are you" in command:
            speak("I am fine and ready to help you.")

        elif "your name" in command:
            speak("I am your AI assistant.")

        # Time & Date
        elif "time" in command:
            now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {now}")

        elif "date" in command:
            today = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {today}")

        # Websites
        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "open chatgpt" in command:
            speak("Opening ChatGPT")
            webbrowser.open("https://chatgpt.com")

        elif "open instagram" in command:
            speak("Opening Instagram")
            webbrowser.open("https://instagram.com")

        elif "open whatsapp" in command:
            speak("Opening WhatsApp")
            webbrowser.open("https://web.whatsapp.com")

        elif "open facebook" in command:
            speak("Opening Facebook")
            webbrowser.open("https://facebook.com")

        elif "open linkedin" in command:
            speak("Opening LinkedIn")
            webbrowser.open("https://linkedin.com")

        elif "open github" in command:
            speak("Opening GitHub")
            webbrowser.open("https://github.com")

        elif "open my github" in command:
            speak("Opening your GitHub profile")
            webbrowser.open("https://github.com/your-username")

        elif "open leetcode" in command:
            speak("Opening LeetCode")
            webbrowser.open("https://leetcode.com")

        elif "open my leetcode" in command:
            speak("Opening your LeetCode profile")
            webbrowser.open("https://leetcode.com/u/your-username")

        elif "open amazon" in command:
            speak("Opening Amazon")
            webbrowser.open("https://amazon.in")

        elif "open flipkart" in command:
            speak("Opening Flipkart")
            webbrowser.open("https://flipkart.com")

        elif "open netflix" in command:
            speak("Opening Netflix")
            webbrowser.open("https://netflix.com")

        elif "open spotify" in command:
            speak("Opening Spotify")
            webbrowser.open("https://spotify.com")

        elif "open gmail" in command:
            speak("Opening Gmail")
            webbrowser.open("https://mail.google.com")

        elif "open drive" in command:
            speak("Opening Google Drive")
            webbrowser.open("https://drive.google.com")

        elif "open maps" in command:
            speak("Opening Google Maps")
            webbrowser.open("https://maps.google.com")

        elif "open canva" in command:
            speak("Opening Canva")
            webbrowser.open("https://canva.com")

        elif "open geeksforgeeks" in command:
            speak("Opening GeeksforGeeks")
            webbrowser.open("https://geeksforgeeks.org")

        elif "open hackerrank" in command:
            speak("Opening HackerRank")
            webbrowser.open("https://hackerrank.com")

        elif "open codechef" in command:
            speak("Opening CodeChef")
            webbrowser.open("https://codechef.com")

        elif "open stack overflow" in command:
            speak("Opening Stack Overflow")
            webbrowser.open("https://stackoverflow.com")

        elif "open wikipedia" in command:
            speak("Opening Wikipedia")
            webbrowser.open("https://wikipedia.org")

        elif "open telegram" in command:
            speak("Opening Telegram")
            webbrowser.open("https://web.telegram.org")

        # Search & Music
        elif "search" in command:
            search = command.replace("search", "")
            speak(f"Searching for {search}")
            webbrowser.open(f"https://www.google.com/search?q={search}")

        elif "play" in command:
            song = command.replace("play", "")
            speak(f"Searching for {song} on YouTube")
            webbrowser.open(
                f"https://www.youtube.com/results?search_query={song}"
            )

        # Weather & News
        elif "weather" in command:
            city = command.replace("weather", "")
            speak(f"Showing weather for {city}")
            webbrowser.open(
                f"https://www.google.com/search?q=weather+{city}"
            )

        elif "news" in command:
            speak("Opening latest news")
            webbrowser.open("https://news.google.com")

        # Motivation
        elif "sad" in command:
            speak("Stay strong. Better days are coming.")
            webbrowser.open(
                "https://www.google.com/search?q=motivational+quotes"
            )

        elif "motivate me" in command:
            speak("Believe in yourself. You can do amazing things.")

        # Fun
        elif "joke" in command:
            speak(random.choice(jokes))

        # Calculator
        elif "calculate" in command:
            
                expression = command.replace("calculate", "")
                result = eval(expression)
                speak(f"The answer is {result}")
            

        # Open Applications
        elif "open notepad" in command:
            speak("Opening Notepad")
            os.system("notepad")

        elif "open calculator" in command:
            speak("Opening Calculator")
            os.system("calc")

        elif "open paint" in command:
            speak("Opening Paint")
            os.system("mspaint")

        elif "open camera" in command:
            speak("Opening Camera")
            os.system("start microsoft.windows.camera:")

        elif "open vscode" in command:
            speak("Opening Visual Studio Code")
            os.system("code")

        # System Commands
        elif "shutdown" in command:
            speak("Shutting down the computer")
            os.system("shutdown /s /t 5")

        elif "restart" in command:
            speak("Restarting the computer")
            os.system("shutdown /r /t 5")

        elif "lock computer" in command:
            speak("Locking the computer")
            os.system("rundll32.exe user32.dll,LockWorkStation")

        elif "battery" in command:
            speak("Checking battery report")
            os.system("powercfg /batteryreport")

        # Exit
        elif "exit" in command or "stop" in command:
            speak("Goodbye!")
            break

        else:
            speak("I didn't understand. Try again.")
        
if __name__ == "__main__":
    run_assistant()