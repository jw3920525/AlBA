import re

WEEKS_PER_MONTH = 4.345
_MONTHS = {"일": 1 / 30, "주": 0.25, "주일": 0.25, "개월": 1, "달": 1, "년": 12}


def hourly_wage(text: str, weekly_hours: float | None = None) -> int | None:
    """시급(원). 월급은 주 근무시간이 있으면 주휴 포함 시간으로 환산. 모르면 None."""
    match = re.search(r"(시급|월급)\D{0,5}?(\d[\d,]*)", text)
    if not match:
        return None
    kind, amount = match.group(1), int(match.group(2).replace(",", ""))
    if kind == "시급":
        return amount
    if not weekly_hours:
        return None
    holiday = min(weekly_hours, 40) / 5 if weekly_hours >= 15 else 0
    return int(amount / ((weekly_hours + holiday) * WEEKS_PER_MONTH))


def period_range(text: str) -> tuple[float | None, float | None]:
    """(최소 개월, 최대 개월). None은 제한 없음 또는 알 수 없음."""
    t = text.replace(" ", "")
    # "3~6개월"처럼 앞 숫자에 단위가 없는 표기를 보정
    t = re.sub(r"(\d+)[~\-](\d+)(개월|달|년|주일|주|일)", r"\1\3~\2\3", t)
    values = [int(n) * _MONTHS[u] for n, u in re.findall(r"(\d+)(개월|달|년|주일|주|일)", t)]
    if len(values) >= 2:
        return min(values), max(values)
    if values:
        value = values[0]
        if "이상" in t:
            return value, None
        if "이하" in t or "미만" in t:
            return None, value
        return value, value
    if "장기" in t:
        return 6, None
    return None, None
