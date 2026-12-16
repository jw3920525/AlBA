from abc import ABC, abstractmethod

from ..models import Job


class Collector(ABC):
    @abstractmethod
    def fetch(self) -> list[Job]:
        """공고 목록을 가져와 Job으로 변환."""
