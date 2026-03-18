import schedule
import time
import random
from plyer import notification
from datetime import datetime
import speech_recognition as sr
import pyttsx3 as p

# Initialize Text-to-Speech Engine
engine = p.init()
engine.setProperty("rate", 160)
engine.setProperty("voice", p.init().getProperty("voices")[1].id)

# Function to speak text
def speak(audio):
    engine.say(audio)
    engine.runAndWait()

# Function to recognize speech input
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        return recognizer.recognize_google(audio, language="en-in").lower()
    except Exception as e:
        print(f"Error recognizing speech: {str(e)}")
        return ""

# Dictionaries for schedule and task phrases
time_schedule = {}
task_phrases = {
    "food": ["Feeling snacky? Time for a treat! 🍟", "Fuel up for greatness! Grab a quick bite. 🍎", "Lunch break! Your energy needs a boost. 🍴"],
    "hydration": ["Hydration check! Grab a glass of water. 💧", "Don't forget to stay hydrated! 🥤", "Water is life! Time for a sip. 🌊"],
    "study": ["Don't forget, you're on a roll today! 🚀", "Time to focus and conquer your goals! 📚", "Learning never stops. Keep it up! 💡"],
    "exercise": ["Stretch it out! Your body deserves it. 🏋", "Time for a walk or some exercise! 🚶", "A healthy mind needs a healthy body. Move it! 🏃"]
}

# Function to convert user-friendly time to military (24-hour) time
def convert_to_military_time(user_time):
    try:
        military_time = datetime.strptime(user_time, "%I:%M %p").strftime("%H:%M")
        print(f"Converted {user_time} to {military_time}")
        return military_time
    except ValueError:
        print(f"Invalid time format: {user_time}")
        return None

# Function to show a notification
def send_reminder(category):
    phrase = random.choice(task_phrases.get(category, ["Don't forget to check this reminder! 🛎"]))
    notification.notify(
        title="Catchy Reminder Bot 🛎",
        message=phrase,
        app_name="Reminder Bot",
        timeout=10
    )
    print(f"Notification sent: {phrase}")

# Schedule reminders
def setup_reminders():
    for user_time, category in time_schedule.items():
        military_time = convert_to_military_time(user_time)
        if military_time:
            schedule.every().day.at(military_time).do(send_reminder, category)

# Assistant to add new reminders dynamically
def add_reminder():
    valid_time = False
    while not valid_time:
        speak("Please tell me the time for the reminder, in the format HH:MM AM or PM.")
        user_time = listen()
        if convert_to_military_time(user_time):
            valid_time = True
        else:
            speak("The time format is invalid. Please try again.")
    
    speak("Now tell me the category, like food, hydration, study, or exercise.")
    category = listen()
    if category not in task_phrases:
        speak(f"I don't have phrases for {category}. Adding a generic reminder.")
        category = "general"
        task_phrases[category] = ["Don't forget to check this reminder! 🛎"]

    time_schedule[user_time] = category
    speak(f"Reminder set for {user_time} in the category {category}.")
    print(f"Reminder added: {user_time} -> {category}")

# Start the scheduler
def start_bot():
    speak("Hello! I am your reminder assistant. Would you like to add a reminder?")
    while True:
        speak("Say 'add' to add a new reminder, or 'start' to begin scheduling.")
        command = listen()
        if "add" in command:
            add_reminder()
        elif "start" in command:
            setup_reminders()
            print("Catchy Phrase Reminder Bot is running! Press Ctrl+C to exit.")
            speak("Reminders are now active. I will notify you at the scheduled times.")
            try:
                while True:
                    schedule.run_pending()
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\nReminder Bot stopped. See you next time!")
                speak("Reminder bot has stopped. Goodbye!")
                break
        else:
            speak("I didn't understand that. Please say 'add' or 'start'.")

# Run the bot
if __name__ == "__main__":
    start_bot()
