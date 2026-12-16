import logging
from datetime import date

from .models import Job, Result
from .notifiers.base import Notifier
from .scoring import select
from .storage import SentStore


def run(jobs: list[Job], config: dict, notifier: Notifier, store: SentStore,
        today: date | None = None) -> list[Result]:
    """점수순으로 새 공고만 발송하고, 성공한 것만 기록."""
    sent = []
    for result in select(jobs, config, today):
        if len(sent) >= config["notify"]["max_per_run"]:
            break  # 남은 공고는 기록하지 않았으므로 다음 실행 때 발송
        if store.was_sent(result.job.id):
            continue
        try:
            notifier.send(result)
        except Exception:
            logging.exception("알림 실패: %s", result.job.id)
            continue
        store.mark_sent(result.job.id)
        sent.append(result)
    return sent
