# albamon-alert

## 구조
```
config.yaml               점수·필터 설정
src/albamon_alert/
  models.py  config.py    데이터 형식, 설정 로드
  parsing.py              급여·기간 문자열 해석
  filters.py scoring.py   필수 조건, 점수 계산
  collectors/             공고 수집 (현재 인터페이스만)
  notifiers/              알림 (현재 인터페이스만)
tests/
```

## 실행
```
pip install -r requirements.txt -r requirements-dev.txt
pytest
PYTHONPATH=src python -m albamon_alert
```

## 다음 단계
2. 발송 기록(SQLite) + ntfy/Telegram 알림
3. 수집기 (이용약관·robots.txt 확인 후)
4. 주기 실행
