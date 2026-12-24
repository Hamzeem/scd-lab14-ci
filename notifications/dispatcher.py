import logging
from collections.abc import Iterable

from notifications.channel import Notification, NotificationChannel

logger = logging.getLogger(__name__)


class NotificationDispatcher:
    """Fans one notification out to every configured channel.

    A channel that raises is logged and reported as FAILED; the others still run.
    """

    def __init__(self, channels: Iterable[NotificationChannel]) -> None:
        self._channels = list(channels)
        if not self._channels:
            raise ValueError("at least one channel is required")
        names = [channel.name for channel in self._channels]
        if len(names) != len(set(names)):
            raise ValueError(f"channel names must be unique: {names}")

    def notify(self, notification: Notification) -> dict[str, str]:
        results = {}
        for channel in self._channels:
            try:
                results[channel.name] = channel.send(notification)
            except Exception as exc:  # isolation between channels is intended
                logger.exception("channel %s failed", channel.name)
                # Type name only: provider messages can carry tokens or personal data.
                results[channel.name] = f"FAILED: {type(exc).__name__}"
        return results
