import pytest

from notifications.channel import Notification, NotificationChannel
from notifications.dispatcher import NotificationDispatcher
from notifications.email_channel import EmailChannel


def test_duplicate_channel_names_rejected():
    with pytest.raises(ValueError, match="unique"):
        NotificationDispatcher([EmailChannel(), EmailChannel()])


def test_empty_channel_list_rejected():
    with pytest.raises(ValueError, match="at least one"):
        NotificationDispatcher([])


@pytest.mark.parametrize("fields", [("", "s", "b"), ("r", " ", "b"), ("r", "s", "")])
def test_blank_fields_rejected(fields):
    with pytest.raises(ValueError, match="must not be empty"):
        Notification(*fields)


def test_failure_is_logged_and_result_hides_message(caplog):
    class Leaky(NotificationChannel):
        name = "leaky"

        def send(self, notification):
            raise RuntimeError("token=abc123")

    result = NotificationDispatcher([Leaky()]).notify(Notification("r", "s", "b"))
    assert result == {"leaky": "FAILED: RuntimeError"}
    assert "channel leaky failed" in caplog.text
