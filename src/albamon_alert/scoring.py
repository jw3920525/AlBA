from datetime import date

from .filters import contains, legal_minimum, period_status, searchable_text, wage_ok
from .models import Job, Result
from .parsing import hourly_wage


def evaluate(job: Job, config: dict, today: date | None = None) -> Result:
    today = today or date.today()

    def reject(reason: str) -> Result:
        return Result(job, False, reasons=[reason])

    hourly = hourly_wage(job.wage_text, job.weekly_hours)
    if hourly is None:
        return reject(f"시급 확인 불가: {job.wage_text}")
    if not wage_ok(hourly, config, today):
        return reject(f"시급 미달: {hourly:,}원")

    status = period_status(job.period_text, config)
    if status == "out":
        return reject(f"근무 기간 불일치: {job.period_text}")

    text = searchable_text(job)
    for keyword in config["exclude_keywords"]:
        if contains(text, keyword):
            return reject(f"제외 키워드: {keyword}")

    score = config["scoring"]["base"]
    reasons = []

    wage = config["wage"]
    steps = (hourly - legal_minimum(config, today)) // wage["bonus_step"]
    bonus = min(steps * wage["bonus_per_step"], wage["bonus_max"])
    if bonus:
        score += bonus
        reasons.append(f"시급 {hourly:,}원 {bonus:+}")

    points = config["period"]["points"][status]
    score += points
    reasons.append(f"기간 {status} {points:+}")

    for rule in config["rules"]:
        if any(contains(text, k) for k in rule["keywords"]):
            score += rule["points"]
            reasons.append(f"{rule['name']} {rule['points']:+}")

    return Result(job, True, score, reasons)


def select(jobs: list[Job], config: dict, today: date | None = None) -> list[Result]:
    """알림 대상만 점수 높은 순으로 반환."""
    results = (evaluate(job, config, today) for job in jobs)
    threshold = config["scoring"]["notify_threshold"]
    picked = [r for r in results if r.accepted and r.score >= threshold]
    return sorted(picked, key=lambda r: r.score, reverse=True)
