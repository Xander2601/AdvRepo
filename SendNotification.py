from datetime import datetime, timedelta
import time

class Notification:

    priority = ('high', 'nornal')

    def __init__(self, user_id: str, message: str, send_time: datetime):
        self.user_id = user_id
        self.message = message
        self.send_time = send_time

    def send_notification(self):
        return f'INFO: Sending notification to user_id={self.user_id}: {self.message}'

    def time_to_send(self, now: datetime):
        return self.send_time <= now

class Scheduler:

    def __init__(self):
        self.notifications = []

    def schedule(self, notification: Notification):
        self.notifications.append(notification)

    def run_pending(self):
        now = datetime.now()
        due_notifications = [n for n in self.notifications if n.time_to_send(now)]
        self.notifications = [n for n in self.notifications if not n.time_to_send(now)]

        for n in due_notifications:
            print(n.send_notification())

future_time = datetime.now() + timedelta(seconds=2)
notif = Notification(user_id='a1b2-c3d4', message='Ваш вебинар начнется через 15 минут.', send_time=future_time)


scheduler = Scheduler()
scheduler.schedule(notif)

print("Ожидание...")
time.sleep(3)

scheduler.run_pending()