"""Let the fridge report the fourth 2 AM raid to the family."""

from pathlib import Path

GROUP_CHAT_MESSAGE = (
    "Fourth visit tonight: nothing new has spawned, but he did "
    "apologize to the lettuce before taking the cheesecake."
)


def send_report() -> None:
    assert len(GROUP_CHAT_MESSAGE) <= 180, "fridge report is too long"
    target = Path("/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(GROUP_CHAT_MESSAGE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    send_report()
