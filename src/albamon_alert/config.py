from pathlib import Path

import yaml

REQUIRED = ("wage", "period", "scoring", "exclude_keywords", "rules", "notify", "storage")


def load_config(path: str | Path) -> dict:
    config = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    missing = [key for key in REQUIRED if key not in (config or {})]
    if missing:
        raise ValueError(f"설정 항목 누락: {', '.join(missing)}")
    return config
