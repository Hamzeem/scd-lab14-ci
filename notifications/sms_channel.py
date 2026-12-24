from notifications.channel import Notification, NotificationChannel


class SMSChannel(NotificationChannel):
    name = "sms"

    def send(self, notification: Notification) -> str:
        # SMS has no subject line, so only the first 160 characters of the body go out.
        return f"SMS to {notification.recipient}: {notification.body[:160]}"
