from notifications.channel import Notification, NotificationChannel


class WhatsAppChannel(NotificationChannel):
    name = "whatsapp"

    def send(self, notification: Notification) -> str:
        # A real implementation would call the WhatsApp Business API here.
        text = f"{notification.subject} - {notification.body}"
        return f"WHATSAPP to {notification.recipient}: {text}"
