from notifications.channel import Notification, NotificationChannel


class PushChannel(NotificationChannel):
    name = "push"

    def send(self, notification: Notification) -> str:
        # A real implementation would call FCM / APNs here.
        return f"PUSH to {notification.recipient}: {notification.subject}"
