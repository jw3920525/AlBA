from .base import Notifier
from .ntfy import NtfyNotifier


def create_notifier(config: dict, env: dict) -> Notifier:
    """새 알림 수단은 여기에 분기를 추가."""
    kind = config["notify"]["type"]
    if kind == "ntfy":
        topic = env.get("NTFY_TOPIC")
        if not topic:
            raise ValueError("NTFY_TOPIC이 없습니다. .env 또는 GitHub Secrets에 넣어주세요")
        return NtfyNotifier(
            topic, env.get("NTFY_SERVER") or "https://ntfy.sh", env.get("NTFY_TOKEN") or None
        )
    raise ValueError(f"지원하지 않는 알림 방식: {kind}")
