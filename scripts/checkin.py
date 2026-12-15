#!/usr/bin/env python3
"""Daily check-in script: append today's record and refresh the stats in README."""
from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG_FILE = ROOT / "activity.log"
README = ROOT / "README.md"
TZ = timezone(timedelta(hours=8))  # Beijing time


def main() -> None:
    now = datetime.now(TZ)
    today = now.strftime("%Y-%m-%d")

    existing = LOG_FILE.read_text(encoding="utf-8") if LOG_FILE.exists() else ""
    dates = re.findall(r"^(\d{4}-\d{2}-\d{2})", existing, flags=re.M)

    if today in dates:
        print(f"Already checked in today ({today}), refreshing stats only.")
    else:
        line = f"{today} {now:%H:%M:%S} | daily check-in\n"
        with LOG_FILE.open("a", encoding="utf-8") as f:
            f.write(line)
        print(f"Check-in recorded: {line.strip()}")

    days = sorted(set(dates) | {today})
    day_set = set(days)

    # Count the current streak backwards starting from today
    streak = 0
    cursor = datetime.strptime(today, "%Y-%m-%d").date()
    while cursor.strftime("%Y-%m-%d") in day_set:
        streak += 1
        cursor -= timedelta(days=1)

    stats = "\n".join(
        [
            f"- Total check-ins: **{len(days)}** days",
            f"- Current streak: **{streak}** days",
            f"- Last run: `{now:%Y-%m-%d %H:%M:%S}` (UTC+8)",
        ]
    )

    if README.exists():
        text = README.read_text(encoding="utf-8")
        new_text = re.sub(
            r"(<!-- STATS:START -->\n).*?(\n<!-- STATS:END -->)",
            lambda m: m.group(1) + stats + m.group(2),
            text,
            flags=re.S,
        )
        if new_text != text:
            README.write_text(new_text, encoding="utf-8")
            print("README stats refreshed.")
    else:
        print("README.md not found, skipping stats update.")


if __name__ == "__main__":
    main()
