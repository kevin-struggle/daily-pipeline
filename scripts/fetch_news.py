#!/usr/bin/env python3
"""Fetch Google News RSS, write today's headlines to news/, and refresh the README news section."""
from __future__ import annotations

import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEWS_DIR = ROOT / "news"
README = ROOT / "README.md"
TZ = timezone(timedelta(hours=8))  # Beijing time

RSS_URL = "https://news.google.com/rss?hl=zh-CN&gl=CN&ceid=CN:zh-Hans"
MAX_ITEMS = 10  # max items written to news files
README_ITEMS = 5  # items mirrored into README
USER_AGENT = "Mozilla/5.0 (compatible; daily-pipeline/1.0)"


def fetch_rss() -> bytes:
    req = urllib.request.Request(RSS_URL, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def parse_items(xml_bytes: bytes) -> list[dict]:
    root = ET.fromstring(xml_bytes)
    items: list[dict] = []
    for item in root.iter("item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        source = (item.findtext("source") or "").strip()
        pub_raw = (item.findtext("pubDate") or "").strip()
        pub = None
        if pub_raw:
            try:
                pub = parsedate_to_datetime(pub_raw).astimezone(TZ)
            except (TypeError, ValueError):
                pub = None
        if title and link:
            items.append({"title": title, "link": link, "source": source, "time": pub})
        if len(items) >= MAX_ITEMS:
            break
    return items


def render_markdown(items: list[dict], now: datetime) -> str:
    lines = [f"# Google News Daily ({now:%Y-%m-%d})", ""]
    for i, it in enumerate(items, 1):
        meta = " · ".join(
            x
            for x in [
                it["source"],
                it["time"].strftime("%m-%d %H:%M") if it["time"] else "",
            ]
            if x
        )
        lines.append(f"{i}. [{it['title']}]({it['link']})")
        if meta:
            lines.append(f"   - {meta}")
    lines.append("")
    return "\n".join(lines)


def update_readme(items: list[dict], now: datetime) -> None:
    if not README.exists():
        return
    lines = [f"Last updated: `{now:%Y-%m-%d %H:%M}` (UTC+8), full list in [`news/latest.md`](news/latest.md).", ""]
    for i, it in enumerate(items[:README_ITEMS], 1):
        lines.append(f"{i}. [{it['title']}]({it['link']})")
    block = "\n".join(lines)
    text = README.read_text(encoding="utf-8")
    new_text = re.sub(
        r"(<!-- NEWS:START -->\n).*?(\n<!-- NEWS:END -->)",
        lambda m: m.group(1) + block + m.group(2),
        text,
        flags=re.S,
    )
    if new_text != text:
        README.write_text(new_text, encoding="utf-8")


def main() -> int:
    now = datetime.now(TZ)
    try:
        items = parse_items(fetch_rss())
    except Exception as exc:  # network/parse errors must not break the other steps
        print(f"Failed to fetch Google News RSS: {exc}", file=sys.stderr)
        return 1
    if not items:
        print("No items parsed from RSS, skipping.")
        return 0

    NEWS_DIR.mkdir(exist_ok=True)
    body = render_markdown(items, now)
    (NEWS_DIR / "latest.md").write_text(body, encoding="utf-8")
    (NEWS_DIR / f"{now:%Y-%m-%d}.md").write_text(body, encoding="utf-8")
    update_readme(items, now)
    print(f"Wrote {len(items)} items to news/ and refreshed README.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
