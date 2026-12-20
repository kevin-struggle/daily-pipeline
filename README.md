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
- Total check-ins: **6** days
- Current streak: **6** days
- Last run: `2026-12-20 10:55:54` (UTC+8)
<!-- STATS:END -->

## Today's News

<!-- NEWS:START -->
Last updated: `2026-12-20 10:55` (UTC+8), full list in [`news/latest.md`](news/latest.md).

1. [大国元首外交，跨山越海再谱新篇 - 人民网](https://news.google.com/rss/articles/CBMickFVX3lxTFB1WFZOSk96QnZ6bFRWS25KRmpkeEcxYjFwbnh3ODZoX2lOUW9HYUxPWkpaNDNRVXlONVczLUVZRWRyc2R0Rmo5WEZ2a2tTa3JacXJIYzZXZmZiMnZXSHR5dkFxQ0xIMWhudzdKN2RqT3NEUQ?oc=5)
2. [让受灾群众温暖过冬——甘肃会宁地震安置点见闻 - 光明网](https://news.google.com/rss/articles/CBMiYEFVX3lxTE9oTU1VeG4xVV9vZFZrOXBUaEd6bmZ3eW5LSC1SX25TaDN2RjNzaVJmN3dsTlB3UzZRV0FJeVpUUFBmSXByMmxVcUFxcTRnVlhUTGJYeGUtakR1bE5BM0c3Yg?oc=5)
3. [高校新增专业、安防体系加强……2027年研考哪些新变化值得关注？ - 中国新闻网](https://news.google.com/rss/articles/CBMiakFVX3lxTE03bmp3Y0tBcVd1TFEzcEZkQ0YyOV9yYjVSRVpmalVqQjA1LXN3SVhBOFBZOGg0Q0hFcU95NXZyOG5TbTY4dFhDdmtlZFFhOVpYUkxEenA3R3NhdnItU1lkWGl0aUU5N3hwLUE?oc=5)
4. [以实干实绩筑牢根基 推动“三农” 工作再上新台阶—— - 中国青年报](https://news.google.com/rss/articles/CBMibEFVX3lxTFBndk1sOWVZVnZKM0dsRTdUVV8xZ2lMZlNwUjVLTGhHdDUxYXVSQllnaDBSVmlhd3hoZU05MHhKX1RKN3d4UnM3QmRrZVY2RElQMUc5S3dJaWgzTFJhRG00LXF2N21sU2x5anFWMQ?oc=5)
5. [C919首飞澳门 国产大飞机实现港澳全覆盖 - Sohu](https://news.google.com/rss/articles/CBMiiAFBVV95cUxOOEU1cTZWcm5xR3hDbWlPT3MxeFh6bWRKSzlnZDdiVzVoVUY3anZVZDVpaklvZHZXVDhMR2ozbHpOZHdPdG9vN3EwcE52Q1EwdThDUjYtQnV1Um01dlQzQTRGWEtoRWtabE90UndzeUgzMy1JZHRPVDYzMWlSVkRDTDYzdDIxY1Vl?oc=5)
<!-- NEWS:END -->

## Run locally

```bash
python scripts/checkin.py
python scripts/fetch_news.py
```
