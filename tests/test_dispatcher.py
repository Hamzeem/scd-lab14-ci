import pytest

from notifications.channel import Notification, NotificationChannel
from notifications.dispatcher import NotificationDispatcher
from notifications.email_channel import EmailChannel
from notifications.push_channel import PushChannel
from notifications.sms_channel import SMSChannel

MSG = Notification("ali@campus.edu", "Hackathon moved", "Starts 10:00 in Hall B.")


def test_every_configured_channel_fires():
    d = NotificationDispatcher([EmailChannel(), SMSChannel(), PushChannel()])
    assert set(d.notify(MSG)) == {"email", "sms", "push"}


def test_failing_channel_does_not_block_others():
    class Broken(NotificationChannel):
        name = "broken"
        def send(self, n):
            raise RuntimeError("provider down")

    results = NotificationDispatcher([Broken(), EmailChannel()]).notify(MSG)
    assert results["broken"].startswith("FAILED")
    assert results["email"].startswith("EMAIL")


def test_channel_interface_cannot_be_skipped():
    with pytest.raises(TypeError):
        NotificationChannel()
