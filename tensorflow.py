import schedule
import time
import random
from plyer import notification
from datetime import datetime

# Define a dictionary to hold times and their respective phrases
reminder_schedule = {
    "10:00 AM": "Feeling snacky? Time for a treat! 🍟",
    "2:00 PM": "Hydration check! Grab a glass of water. 💧",
    ":58 PM": "Don't forget, you're on a roll today! 🚀",
}

# Function to convert user-friendly time to military (24-hour) time
def convert_to_military_time(user_time):
    try:
        # Parse the time using strptime and format it to 24-hour time
        return datetime.strptime(user_time, "%I:%M %p").strftime("%H:%M")
    except ValueError:
        print(f"Invalid time format: {user_time}. Please use the format 'HH:MM AM/PM'.")
        return None

# Function to show a notification
def send_reminder(phrase):
    # Show notification
    notification.notify(
        title="Catchy Reminder Bot 🛎",
        message=phrase,
        app_name="Reminder Bot",
        timeout=10  # Notification timeout in seconds
    )
    print(f"Notification sent: {phrase}")

# Schedule reminders
def setup_reminders():
    for user_time, phrase in reminder_schedule.items():
        military_time = convert_to_military_time(user_time)
        if military_time:
            schedule.every().day.at(military_time).do(send_reminder, phrase)

# Start the scheduler
def start_bot():
    setup_reminders()
    print("Catchy Phrase Reminder Bot is running! Press Ctrl+C to exit.")
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nReminder Bot stopped. See you next time!")

# Run the bot
if __name__ == "__main__":
    start_bot()