
import tkinter as tk
from tkinter import messagebox
import schedule
import time
import random
from plyer import notification
import pyttsx3 as p
from datetime import datetime
import threading

# Initialize Text-to-Speech Engine
engine = p.init()
engine.setProperty("rate", 160)
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)

# Function to speak text
def speak(audio):
    engine.say(audio)
    engine.runAndWait()

# Dictionary to hold times and their respective categories
time_schedule = {}

# Dictionary to hold categories and their catchy phrases
task_phrases = {
    "food": [
        "Feeling snacky? Time for a treat! 🍟",
        "Fuel up for greatness! Grab a quick bite. 🍎",
        "Lunch break! Your energy needs a boost. 🍴"
    ],
    "hydration": [
        "Hydration check! Grab a glass of water. 💧",
        "Don't forget to stay hydrated! 🥤",
        "Water is life! Time for a sip. 🌊"
    ],
    "study": [
        "Don't forget, you're on a roll today! 🚀",
        "Time to focus and conquer your goals! 📚",
        "Learning never stops. Keep it up! 💡"
    ],
    "exercise": [
        "Stretch it out! Your body deserves it. 🏋",
        "Time for a walk or some exercise! 🚶",
        "A healthy mind needs a healthy body. Move it! 🏃"
    ]
}

# Function to convert user-friendly time to military (24-hour) time
def convert_to_military_time(user_time, am_pm):
    try:
        # 12-hour to 24-hour conversion
        time_str = f"{user_time} {am_pm}"
        return datetime.strptime(time_str, "%I:%M %p").strftime("%H:%M")
    except ValueError:
        print(f"Invalid time format: {user_time}. Please use the format 'HH:MM' in 12-hour format.")
        return None

# Function to show a notification in the system tray
def send_reminder(category):
    if category in task_phrases:
        phrase = random.choice(task_phrases[category])
        notification.notify(
            title="Catchy Reminder Bot 🛎",
            message=phrase,
            app_name="Reminder Bot",
            timeout=10
        )
        print(f"Notification sent: {phrase}")
        speak(phrase)
    else:
        print(f"No phrases available for category: {category}")

# Schedule reminders
def setup_reminders():
    for user_time, category in time_schedule.items():
        military_time = convert_to_military_time(*user_time)
        if military_time:
            schedule.every().day.at(military_time).do(send_reminder, category)

# Assistant to add new reminders dynamically
def add_reminder_gui(user_time, am_pm, category):
    if not convert_to_military_time(user_time, am_pm):
        speak("The time format is invalid. Please try again.")
        return

    if category not in task_phrases:
        speak(f"I don't have phrases for {category}. Adding a generic reminder.")
        category = "general"
        task_phrases[category] = ["Don't forget to check this reminder! 🛎"]

    time_schedule[user_time, am_pm] = category
    speak(f"Reminder set for {user_time} {am_pm} in the category {category}.")
    print(f"Reminder added: {user_time} {am_pm} -> {category}")

# Function to handle the starting of the bot in a separate thread
def start_reminder_bot():
    setup_reminders()
    print("Reminder Bot is running! Press Ctrl+C to exit.")
    while True:
        schedule.run_pending()
        time.sleep(1)

# GUI Code using Tkinter
class ReminderBotGUI:
    def __init__(self, master):
        self.master = master
        self.master.title("Reminder Bot")
        self.master.geometry("400x300")

        self.label = tk.Label(self.master, text="Reminder Bot", font=("Arial", 24))
        self.label.pack(pady=20)

        self.add_button = tk.Button(self.master, text="Add Reminder", width=20, command=self.add_reminder_gui)
        self.add_button.pack(pady=10)

        self.start_button = tk.Button(self.master, text="Start Bot", width=20, command=self.start_bot_gui)
        self.start_button.pack(pady=10)

    def add_reminder_gui(self):
        # Create input fields
        self.input_window = tk.Toplevel(self.master)
        self.input_window.title("Set Reminder")

        self.time_label = tk.Label(self.input_window, text="Enter Time (HH:MM):")
        self.time_label.grid(row=0, column=0, padx=10, pady=10)

        self.time_entry = tk.Entry(self.input_window)
        self.time_entry.grid(row=0, column=1, padx=10, pady=10)

        self.am_pm_label = tk.Label(self.input_window, text="AM/PM:")
        self.am_pm_label.grid(row=1, column=0, padx=10, pady=10)

        self.am_pm_var = tk.StringVar()
        self.am_pm_dropdown = tk.OptionMenu(self.input_window, self.am_pm_var, "AM", "PM")
        self.am_pm_dropdown.grid(row=1, column=1, padx=10, pady=10)

        self.category_label = tk.Label(self.input_window, text="Category (food, hydration, study, exercise):")
        self.category_label.grid(row=2, column=0, padx=10, pady=10)

        self.category_entry = tk.Entry(self.input_window)
        self.category_entry.grid(row=2, column=1, padx=10, pady=10)

        self.submit_button = tk.Button(self.input_window, text="Set Reminder", command=self.submit_reminder)
        self.submit_button.grid(row=3, column=0, columnspan=2, pady=10)

    def submit_reminder(self):
        user_time = self.time_entry.get()
        am_pm = self.am_pm_var.get()
        category = self.category_entry.get().lower()

        # Add reminder
        add_reminder_gui(user_time, am_pm, category)
        messagebox.showinfo("Reminder Added", f"Reminder set for {user_time} {am_pm} in the category {category}.")
        self.input_window.destroy()

    def start_bot_gui(self):
        # Start the reminder bot in a separate thread so it doesn't block the GUI
        threading.Thread(target=start_reminder_bot, daemon=True).start()
        messagebox.showinfo("Reminder Bot Started", "The reminder bot is now running!")

# Create the Tkinter window
root = tk.Tk()
app = ReminderBotGUI(root)

root.mainloop()
