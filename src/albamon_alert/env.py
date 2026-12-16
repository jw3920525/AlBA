import os
from pathlib import Path


def load_env(path: str | Path = ".env") -> None:
    """.env를 읽는다. 이미 설정된 환경변수(Secrets 등)가 우선."""
    path = Path(path)
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip("\"'"))
