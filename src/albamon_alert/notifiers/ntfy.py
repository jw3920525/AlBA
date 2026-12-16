import json
import urllib.request

from ..models import Result
from .base import Notifier


class NtfyNotifier(Notifier):
    def __init__(self, topic: str, server: str = "https://ntfy.sh", token: str | None = None):
        self.topic = topic
        self.server = server.rstrip("/")
        self.token = token

    def payload(self, result: Result) -> dict:
        job = result.job
        lines = [job.wage_text, job.period_text or "기간 미표기", ", ".join(result.reasons)]
        data = {
            "topic": self.topic,
            "title": f"[{result.score}점] {job.title}",
            "message": "\n".join(lines),
            "tags": ["briefcase"],
        }
        if job.url:
            data["click"] = job.url  # 알림을 누르면 공고로 이동
        return data

    def send(self, result: Result) -> None:
        headers = {"Content-Type": "application/json"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        # 한글 제목이 깨지지 않도록 HTTP 헤더 대신 JSON 본문으로 발행
        request = urllib.request.Request(
            self.server,
            data=json.dumps(self.payload(result)).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=10):
            pass  # 4xx/5xx는 urlopen이 예외를 던짐
