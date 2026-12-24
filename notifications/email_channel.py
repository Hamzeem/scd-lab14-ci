from notifications.channel import Notification, NotificationChannel


class EmailChannel(NotificationChannel):
    name = "email"

    def send(self, notification: Notification) -> str:
        # A real implementation would call an SMTP server / email API here.
        return f"EMAIL to {notification.recipient}: {notification.subject}"
