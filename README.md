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
- Total check-ins: **2** days
- Current streak: **2** days
- Last run: `2026-12-16 18:38:39` (UTC+8)
<!-- STATS:END -->

## Today's News

<!-- NEWS:START -->
Last updated: `2026-12-16 18:38` (UTC+8), full list in [`news/latest.md`](news/latest.md).

1. [时政新闻眼丨G20峰会首日，习近平为“全球增长”开良方 - 中国日报网](https://news.google.com/rss/articles/CBMifEFVX3lxTE9uSDBPaXA3OUZua1VFbTBfc2hTbnZWRU1SLVdDS2FPTURtNGthQlNjcW5QbGg1N3pTRkw0aVJCQm9ocWwtMFpLTUFiSUMtTDBzOUNvZ2lDUC1nZ3Ftc3VYdElxS1VqTWhxb2F0VnYyX1czNnF2aGdoWmxyMTI?oc=5)
2. [习近平出席美国总统特朗普举行的晚宴 - 新华网](https://news.google.com/rss/articles/CBMif0FVX3lxTFBzNG0ya2tQaExhX1lYcHVVcXRaWDRDYzVKQlI1UnBUeENFajhGQmx5c0NiVjRVNzAzYUh2elV4Rml5emVtcVdQQmx1YU84MTJONHY2LThzZm1mWVZ1NDJ2dllzRVBkT28zNjdwOHhHTExncHdnVFJQN0RBQlJfZDQ?oc=5)
3. [高市G20被冷落和受宠都是以偏概全 日本外交的惨痛教训 - 中华军事](https://news.google.com/rss/articles/CBMicEFVX3lxTE10ZE5OUTh5V0VoWElCanRMREtFZEVhVXJLaHpzOXF2WElFdmtvOWFRZHJEdmZoRTlBLXpfVVlldDN3eExYazlSNUhfX0FGMVlmS1ltWHRhYTN1bEY4VExLajNJVnA2ZGN6T1M0bjFieXI?oc=5)
4. [特朗普：普京和谈意愿比泽连斯基强烈 - 中财网](https://news.google.com/rss/articles/CBMiVkFVX3lxTE5FTGNZVEpLM2RZZWNNUkRkay14RmFGdGVXcXlabVVYN0tyempVNTN2eFJaY3NpR2E4b1NGZEJVTEJFVlpXQmk1djJJSkNDVHlVNHRzTlpR?oc=5)
5. [中国红十字会总会向甘肃地震灾区追加调拨救灾物资 派出救援队伍 - 经济观察网](https://news.google.com/rss/articles/CBMiWEFVX3lxTE1ybXAtaHNaU09wZTFnel9KNVdRZHVnX1g1MG1CS0JpM3dPUGlxZkhwT2wyRWZHMkhyWnJtV2JJdjN3TWY3VC1JcTQxMkEtSGN6Wk5VSjd3ZHE?oc=5)
<!-- NEWS:END -->

## Run locally

```bash
python scripts/checkin.py
python scripts/fetch_news.py
```
