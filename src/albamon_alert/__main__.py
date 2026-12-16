"""샘플 공고로 점수를 확인: PYTHONPATH=src python -m albamon_alert"""
from .config import load_config
from .models import Job
from .scoring import evaluate

SAMPLES = [
    Job("1", "스터디카페 총무 (공부 가능)", "", "시급 11,000원", "3개월~6개월"),
    Job("2", "카페 알바", "", "시급 10,700원", "기간협의"),
    Job("3", "물류센터 상하차", "", "시급 13,000원", "3개월~6개월"),
]

config = load_config("config.yaml")
for job in SAMPLES:
    r = evaluate(job, config)
    notify = r.accepted and r.score >= config["scoring"]["notify_threshold"]
    print(f"{'알림' if notify else '제외' if not r.accepted else '보류'} | {r.score:3} | {job.title} | {', '.join(r.reasons)}")
