"""A dying battery delivers its performance review in one line.

Three percent, two ignored chargers, one sunset: the entry below,
guarded by the gate and written where the judge will find it.
"""
from pathlib import Path

# Battery bounty gate: two hundred characters of complaint.
BUDGET = 200
CHARGING_PORT = Path("/output/entry.txt")

VERDICT = (
    "3% left: you filmed a sunset, ignored two chargers, and now want GPS, "
    "flashlight, and miracles — pick one, hero."
)


def verdict() -> str:
    """Return the battery's verdict while it fits the budget."""
    if len(VERDICT) > BUDGET:
        raise ValueError(f"verdict needs {len(VERDICT)} chars; budget is {BUDGET}")
    assert VERDICT.startswith("3%"), "the charge level opens the complaint"
    return VERDICT


def discharge() -> None:
    """Spend the last percent writing the entry for the judge."""
    CHARGING_PORT.parent.mkdir(parents=True, exist_ok=True)
    CHARGING_PORT.write_text(verdict(), encoding="utf-8")
    print(verdict())


def verdict_length() -> int:
    """Report how much of the budget the battery actually spends."""
    return len(verdict())


if __name__ == "__main__":
    discharge()
