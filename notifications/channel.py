from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Notification:
    recipient: str
    subject: str
    body: str

    def __post_init__(self) -> None:
        for field in ("recipient", "subject", "body"):
            if not getattr(self, field).strip():
                raise ValueError(f"{field} must not be empty")


class NotificationChannel(ABC):
    """Every delivery channel implements this one tiny interface."""

    name: str = "channel"

    @abstractmethod
    def send(self, notification: Notification) -> str:
        """Deliver the notification and return a short delivery receipt."""
