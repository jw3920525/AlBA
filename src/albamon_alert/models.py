from dataclasses import dataclass, field


@dataclass
class Job:
    """수집기가 무엇이든 이 형태로 변환해서 넘긴다. 원문 문자열을 그대로 보관."""
    id: str
    title: str
    url: str
    wage_text: str
    period_text: str = ""
    category: str = ""
    description: str = ""
    weekly_hours: float | None = None


@dataclass
class Result:
    job: Job
    accepted: bool
    score: int = 0
    reasons: list[str] = field(default_factory=list)
