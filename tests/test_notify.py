from datetime import date
from pathlib import Path

from albamon_alert.config import load_config
from albamon_alert.models import Job
from albamon_alert.notifiers.ntfy import NtfyNotifier
from albamon_alert.pipeline import run
from albamon_alert.scoring import evaluate
from albamon_alert.storage import SentStore

CONFIG = load_config(Path(__file__).parents[1] / "config.yaml")
NOW = date(2026, 10, 1)
JOB = Job("a1", "독서실 총무", "https://example.com/1", "시급 11,000원", "3~6개월")


class Fake:
    def __init__(self, fail=False):
        self.fail, self.count = fail, 0

    def send(self, result):
        if self.fail:
            raise OSError("network")
        self.count += 1


def test_no_duplicate_after_restart(tmp_path):
    notifier = Fake()
    for _ in range(2):
        store = SentStore(tmp_path / "sent.db")
        run([JOB, JOB], CONFIG, notifier, store, NOW)
        store.close()
    assert notifier.count == 1


def test_failed_send_is_retried(tmp_path):
    store = SentStore(tmp_path / "sent.db")
    assert run([JOB], CONFIG, Fake(fail=True), store, NOW) == []
    assert len(run([JOB], CONFIG, Fake(), store, NOW)) == 1
    store.close()


def test_ntfy_payload():
    data = NtfyNotifier("topic").payload(evaluate(JOB, CONFIG, NOW))
    assert data["topic"] == "topic" and data["click"] == JOB.url
    assert "독서실 총무" in data["title"]
