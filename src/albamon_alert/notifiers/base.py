from abc import ABC, abstractmethod

from ..models import Result


class Notifier(ABC):
    @abstractmethod
    def send(self, result: Result) -> None:
        """실패하면 예외를 던진다. 성공했을 때만 발송 기록을 남기기 위해서."""
