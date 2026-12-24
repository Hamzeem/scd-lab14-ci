from notifications.channel import Notification
from notifications.dispatcher import NotificationDispatcher
from notifications.email_channel import EmailChannel
from notifications.push_channel import PushChannel
from notifications.sms_channel import SMSChannel
from notifications.whatsapp_channel import WhatsAppChannel

# Composition root: the only place that decides which channels are active.
dispatcher = NotificationDispatcher([EmailChannel(), SMSChannel(), PushChannel(), WhatsAppChannel()])

if __name__ == "__main__":
    msg = Notification("ali@campus.edu", "Hackathon moved", "The hackathon now starts at 10:00 in Hall B.")
    for channel, receipt in dispatcher.notify(msg).items():
        print(f"{channel:>8} -> {receipt}")
