# daily-pipeline

A daily automation pipeline: GitHub Actions runs once a day to append a check-in record, fetch top stories from Google News RSS, and commit the results back to this repository.

## How it works

- **Schedule**: every day at 00:00 UTC (08:00 Beijing time), configured in [`.github/workflows/daily-checkin.yml`](.github/workflows/daily-checkin.yml)
- **Manual trigger**: go to the Actions tab, select `Daily Check-in` → `Run workflow`
- **Check-in**: runs `python3 scripts/checkin.py`, appends today's date to [`activity.log`](activity.log) and refreshes the stats below
- **News**: runs `python3 scripts/fetch_news.py`, fetches headlines from [Google News RSS](https://news.google.com/rss?hl=zh-CN&gl=CN&ceid=CN:zh-Hans), writes them to [`news/latest.md`](news/latest.md) and `news/YYYY-MM-DD.md`, and refreshes the "Today's News" section below
- **Auto commit**: after all steps, the workflow commits and pushes the changes
- **Idempotent**: running multiple times on the same day only refreshes stats and news, without duplicating the check-in record

## Stats

<!-- STATS:START -->
- Total check-ins: **5** days
- Current streak: **5** days
- Last run: `2026-12-19 11:13:29` (UTC+8)
<!-- STATS:END -->

## Today's News

<!-- NEWS:START -->
Last updated: `2026-12-19 11:13` (UTC+8), full list in [`news/latest.md`](news/latest.md).

1. [中央农村工作会议在京召开 - 中国共产党新闻网](https://news.google.com/rss/articles/CBMiakFVX3lxTFBUTkNWdlByYzIzNUI0UVY3TmxzeVJDWkdXQWFTU0d2b0hrdUs4TzM5V1ByRGxtZ0RqellwYl9zWlA0ZkREVnN1d1hIdFNlQ0Roaml2c0lJTkxPdTVadkRWcUNsdXNwUkIzcGc?oc=5)
2. [习近平主席出席二十国集团领导人迈阿密峰会纪实 - 新华网](https://news.google.com/rss/articles/CBMif0FVX3lxTE9jdTB4bXNrVWVsaklEMFVqMGc0WjhWQ0pmMVFtQjZVZ2F4RkdfU1NZLUlJa244TWNCUkNxTE1Ocjh0TVJvR3V1elVxeGpsVDNiOVlQeU5ILVk4WTRPSGR2NlNWLWlfSHRtY2IyQjZnQUhRN3U3OE1qa08zNEExQ2M?oc=5)
3. [封关一年，海南国际旅游消费中心建设加速推进 - 中国日报网](https://news.google.com/rss/articles/CBMifEFVX3lxTFBCNVd6MWE1QW1EdEtfWjFjOERfRFhncV94Rm1KZDN1THN4amQ3UzlvMk5KNmJSRE9QLW5xLTJxTDhKblJWdm1seWd1ZHdGNzU2RGlhNjVndUtnOGVxVkRtNGhKN3JzUUh4aFo3R0FWaUE2amk0RTMxOW1CMkM?oc=5)
4. [2027年总台春晚主题、主标识发布 - 中国经济网](https://news.google.com/rss/articles/CBMib0FVX3lxTE5CYnBqNE1RYWZ1aDhtRzY5bEJJeENLYXI4elJpNF9wanVmai1CNEt2eFZyeGNxa2dNMUxoVEoxVlRPQWtXV3ZwaDFRTC1SXzhkNlZhaVkzQktMLVJKN0t6SnBqVDNIUjQ0dTZsdWI2cw?oc=5)
5. [甘肃会宁地震灾后重建：一本连环画讲清避险常识 过渡安置板房稳住人心 - 中国之声](https://news.google.com/rss/articles/CBMibEFVX3lxTE9ZcEU0YU4wZ0ZVcjlxZW41bFFuUHV6NFpDaWo4Vm5Ka084RGU4SkJyel8yRFJCN0ZqU0FBNFFiMXZWY3VDeHBxYTVhZ1BmekJ0ZmlTVHBlaUEyN2RxQnd6TEh3X3RaOS1LZVA5UA?oc=5)
<!-- NEWS:END -->

## Run locally

```bash
python scripts/checkin.py
python scripts/fetch_news.py
```
