"""Create:
- A parent class Notification with send() printing "Sending generic notification".
- A child class EmailNotification overriding send().
- A child class SMSNotification overriding send().
- A child class PushNotification overriding send().
Then:
1. Create one object of each class.
2. Put them into a single list.
3. Iterate through the list and call send() on every object.
4. Write a separate function send_notification(notification) that accepts any one of these objects and calls its send() method."""

class Notification:
    def send(self):
        print("Sending generic notification")
class EmailNotification(Notification):
    def send(self):
        print("Sending Email notification")
class SMSNotification(Notification):
    def send(self):
        print("Sending SMS notification")
class PushNotification(Notification):
    def send(self):
        print("Sending Push notification")

def send_notification(notification):
    notification.send()

list1 = [Notification(), EmailNotification(), SMSNotification(), PushNotification()]
for notify in list1:
    notify.send()
send_notification(list1[0])