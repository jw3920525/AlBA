from datetime import date
from pathlib import Path

import pytest

from albamon_alert.config import load_config
from albamon_alert.filters import period_status, wage_ok
from albamon_alert.models import Job
from albamon_alert.parsing import hourly_wage
from albamon_alert.scoring import evaluate

CONFIG = load_config(Path(__file__).parents[1] / "config.yaml")
NOW = date(2026, 10, 1)


@pytest.mark.parametrize("amount,today,expected", [
    (10320, NOW, False), (10321, NOW, True),
    (10699, date(2026, 11, 1), True), (10699, date(2027, 1, 2), False),
])
def test_wage(amount, today, expected):
    assert wage_ok(amount, CONFIG, today) is expected


@pytest.mark.parametrize("text,expected", [
    ("3개월~6개월", "fit"), ("3~6개월", "fit"), ("3개월 이상", "partial"),
    ("1개월~3개월", "partial"), ("6개월~1년", "partial"), ("기간협의", "unknown"),
    ("", "unknown"), ("1주일~1개월", "out"), ("1년 이상", "out"),
])
def test_period(text, expected):
    assert period_status(text, CONFIG) == expected


def test_monthly_wage():
    assert hourly_wage("월급 2,156,880원", 40) == 10341
    assert hourly_wage("월급 2,156,880원") is None


def test_negated_keyword_is_not_excluded():
    job = Job("1", "사무보조 (상하차 없음)", "", "시급 11,000원", "3~6개월")
    assert evaluate(job, CONFIG, NOW).accepted
