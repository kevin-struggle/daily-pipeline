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
- Total check-ins: **1** days
- Current streak: **1** days
- Last run: `2026-12-15 09:04:46` (UTC+8)
<!-- STATS:END -->

## Today's News

<!-- NEWS:START -->
Last updated: `2026-12-15 09:04` (UTC+8), full list in [`news/latest.md`](news/latest.md).

1. [习近平在二十国集团领导人迈阿密峰会第一阶段会议关于“增长和去监管”议题的讲话（全文） - 求是](https://news.google.com/rss/articles/CBMifEFVX3lxTE1uQkNNVjlJRmdmaHQ5OHRRS0dzdHYwUlJuYmk0MDA2TkVuS2xScUhXYjB5NHhEaEh1SjJ0bDhhcU1yRmhONXd6R3lTOEd0YzF0V2x3TVZXMVRnVERLQTBjcFVhYTgzTmZVLVYzOWUwYWNSTHJHY1ZDQnUwcjE?oc=5)
2. [解放军和武警部队官兵、民兵紧急投入抗震救灾 - 中华人民共和国国防部](https://news.google.com/rss/articles/CBMiWEFVX3lxTFB1TDBwSXYzRFNPSjE5bnIyUkpaeU8yZDRuR1dSZ2JRdnlrcVJVc2tOclY2cURwM29pVVdFTmpMRGJkTm1VN3NhSWh3WTBLeVRUVklxdm1YeHg?oc=5)
3. [习近平会见欧洲理事会主席科斯塔、欧盟委员会主席冯德莱恩 - 人民网](https://news.google.com/rss/articles/CBMib0FVX3lxTE5Qd0F0RHNoXzJuVlNqV3hZeHVNaWxXamlROUQweHJ5NEZtYzJLQjZmYTR4SFY1VFFjTktVUXpUOGZfM192ejZaT0g5TFY1UHpQdkNqRXBlaUtoNk9SXzNPS0YweURuWFZWMGFoY0podw?oc=5)
4. [帧藏盛会，回顾第十六届中国航展 - 中国科技网](https://news.google.com/rss/articles/CBMicEFVX3lxTFBZQlhFM1BwR0VUb0k5ZzZRQmx5VF9QaW5LdGVUa2t4cFBpYzZnLUNhWVBrdmNaZEFtUmxVclFDbkhPV1o5bllnRElMM01jNkhvQmtFODRxZFplQzNEblhTZ09XQXJkYWpTcGh6RXY2aHE?oc=5)
5. [谢春涛：持之以恒推进全面从严治党是全党的共同政治责任 - 新华网](https://news.google.com/rss/articles/CBMigwFBVV95cUxPLXBMWU1ZdFlsQVU0SnB3UXRYV3VvRkN4Nl9ZdzVkMjk3T2xwRXYzOHUzbmJvbUF5Q0F0LUFrYnFzc19xSExHdi1fYUY1ZlE4Nk44Z29JNEdsNlZ6MGYwVUNOSVlOVEJPdzBrb3hIbFVLVGxKYmJfRU5WVWhiTmszS1plbw?oc=5)
<!-- NEWS:END -->

## Run locally

```bash
python scripts/checkin.py
python scripts/fetch_news.py
```
