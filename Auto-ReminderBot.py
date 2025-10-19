import time
from datetime import datetime
from winotify import Notification, audio

def load_reminders(file_path="reminders.txt"):
    reminders = []
    with open(file_path, "r") as f:
        for line in f:
            line = line.strip()
            if "|" in line:
                dt_str, msg = line.split("|", 1)
                dt = datetime.strptime(dt_str.strip(), "%Y-%m-%d %H:%M:%S")
                reminders.append((dt, msg.strip()))
    return reminders

def check_reminders(reminders):
    now = datetime.now()
    for reminder in reminders:
        dt, msg = reminder
        if now >= dt:
            toast = Notification(
                app_id="AutoReminderBot",
                title="Reminder!",
                msg=msg,
                duration="short"
            )
            toast.set_audio(audio.Default, loop=False)
            toast.show()
            reminders.remove(reminder)  # Remove after showing

def main():
    reminders = load_reminders()
    while reminders:
        check_reminders(reminders)
        time.sleep(30)  # Check every 30 seconds

if __name__ == "__main__":
    main()
