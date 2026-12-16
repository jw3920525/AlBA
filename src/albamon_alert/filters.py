import re
from datetime import date, timedelta

from .parsing import period_range


def legal_minimum(config: dict, today: date) -> int:
    wage = config["wage"]
    year = (today + timedelta(days=wage["lookahead_days"])).year
    table = wage["legal_minimum"]
    if year not in table:
        raise ValueError(f"config.yaml의 legal_minimum에 {year}년 값을 추가하세요")
    return table[year]


def wage_ok(hourly: int, config: dict, today: date) -> bool:
    minimum = legal_minimum(config, today)
    if hourly < max(config["wage"]["floor"], minimum):
        return False
    return not (config["wage"]["exclude_exact_minimum"] and hourly == minimum)


def period_status(text: str, config: dict) -> str:
    """fit / partial / unknown / out"""
    low, high = period_range(text)
    start, end = config["period"]["target_months"]
    if low is None and high is None:
        return "unknown"
    if (high is not None and high < start) or (low is not None and low > end):
        return "out"
    if low is not None and high is not None and low >= start and high <= end:
        return "fit"
    return "partial"


def searchable_text(job) -> str:
    """'상하차 없음' 같은 부정 표현은 지우고 키워드를 찾는다."""
    text = " ".join([job.title, job.category, job.description])
    return re.sub(r"[가-힣]+\s*(?:업무\s*)?(?:없음|없는|없어요|X)", " ", text)


def contains(text: str, keyword: str) -> bool:
    return keyword.replace(" ", "") in text.replace(" ", "")
