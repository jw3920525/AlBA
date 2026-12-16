"""샘플 점수 확인: python -m albamon_alert
테스트 알림 발송: python -m albamon_alert --test-notify   (PYTHONPATH=src 필요)"""
import os
import sys

from .config import load_config
from .env import load_env
from .models import Job, Result
from .notifiers import create_notifier
from .scoring import evaluate

SAMPLES = [
    Job("1", "스터디카페 총무 (공부 가능)", "", "시급 11,000원", "3개월~6개월"),
    Job("2", "카페 알바", "", "시급 10,700원", "기간협의"),
    Job("3", "물류센터 상하차", "", "시급 13,000원", "3개월~6개월"),
]

config = load_config("config.yaml")

if "--test-notify" in sys.argv:
    load_env()
    test = Job("test", "테스트 알림", "https://www.albamon.com", "시급 11,000원", "3~6개월")
    create_notifier(config, os.environ).send(Result(test, True, 99, ["연결 확인"]))
    sys.exit("테스트 알림을 보냈습니다")

for job in SAMPLES:
    r = evaluate(job, config)
    notify = r.accepted and r.score >= config["scoring"]["notify_threshold"]
    print(f"{'알림' if notify else '제외' if not r.accepted else '보류'} | {r.score:3} | {job.title} | {', '.join(r.reasons)}")
