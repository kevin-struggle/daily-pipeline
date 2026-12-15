#!/usr/bin/env python3
"""每日打卡脚本：追加当天打卡记录，并刷新 README 中的统计信息。"""
from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG_FILE = ROOT / "activity.log"
README = ROOT / "README.md"
TZ = timezone(timedelta(hours=8))  # 北京时间


def main() -> None:
    now = datetime.now(TZ)
    today = now.strftime("%Y-%m-%d")

    existing = LOG_FILE.read_text(encoding="utf-8") if LOG_FILE.exists() else ""
    dates = re.findall(r"^(\d{4}-\d{2}-\d{2})", existing, flags=re.M)

    if today in dates:
        print(f"今天（{today}）已经打过卡，只刷新统计。")
    else:
        line = f"{today} {now:%H:%M:%S} | 每日打卡\n"
        with LOG_FILE.open("a", encoding="utf-8") as f:
            f.write(line)
        print(f"打卡成功：{line.strip()}")

    days = sorted(set(dates) | {today})
    day_set = set(days)

    # 计算连续打卡天数（从今天往前数）
    streak = 0
    cursor = datetime.strptime(today, "%Y-%m-%d").date()
    while cursor.strftime("%Y-%m-%d") in day_set:
        streak += 1
        cursor -= timedelta(days=1)

    stats = "\n".join(
        [
            f"- 累计打卡：**{len(days)}** 天",
            f"- 连续打卡：**{streak}** 天",
            f"- 最近一次运行：`{now:%Y-%m-%d %H:%M:%S}`（UTC+8）",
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
            print("README 统计已刷新。")
    else:
        print("未找到 README.md，跳过统计刷新。")


if __name__ == "__main__":
    main()
