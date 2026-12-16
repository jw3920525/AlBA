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

## 알림 설정 (ntfy)
1. 휴대폰에 ntfy 앱을 설치하고, 남이 추측하기 어려운 긴 토픽 이름을 구독
2. 로컬: `.env.example`을 `.env`로 복사하고 `NTFY_TOPIC` 입력
3. `PYTHONPATH=src python -m albamon_alert --test-notify`

## 다음 단계
3. 수집기 (이용약관·robots.txt 확인 후)
4. 주기 실행 (Secrets 연결, 발송 기록 유지)
