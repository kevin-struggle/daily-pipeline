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
- Total check-ins: **4** days
- Current streak: **4** days
- Last run: `2026-12-18 11:19:38` (UTC+8)
<!-- STATS:END -->

## Today's News

<!-- NEWS:START -->
Last updated: `2026-12-18 11:19` (UTC+8), full list in [`news/latest.md`](news/latest.md).

1. [共商全球治理 共谋发展合作 - 中国共产党新闻网](https://news.google.com/rss/articles/CBMiakFVX3lxTE4walBNYkhnU2U5WlBFZEx0NFZZZWFrQVdXQlFIWEptRVVYcGJzTjBvSHVNQXFMdkNoOVBlTnRpano0UF82ZldxMXo1X3JPRDY3NDc3M2tGcEpVdzBHazBoc2hqV3E3U05xSGc?oc=5)
2. [甘肃会宁5.8级地震烈度图发布 地震最高烈度为Ⅷ度 - 中国科技网](https://news.google.com/rss/articles/CBMicEFVX3lxTE9UbnRnX0hkM3I1Q2hnRUJiOEk3ZUVkeGF5Umc3dUtVdEpycC1LMEg0V2phMGx0X3VyOTJPRkVjQzRhNXVrOVVnQ3JmVXh6em8wd0tSZjk0cnZSTDRocGNTdk1Ia3JYVFlyYUFPYkdxRzA?oc=5)
3. [沃野千里产业兴 - 求是](https://news.google.com/rss/articles/CBMifEFVX3lxTFA5ODJ4MWIwWWpLYUxPOTI3R082QVBHVEN3dE81ZXhGVEp5SWg3VXBON1dlVzJMaEZYZEEwelBHYjc4SkVpbXR6TTlUaFVkeDA2TjhTQ2s1MHBHYjlDVlFTdi1lQTR1bVIzWmlQQUFFb1UzeWZrNHFqbmFkQjY?oc=5)
4. [中方谴责以军炮击致联合国维和人员死亡 - 新华网](https://news.google.com/rss/articles/CBMif0FVX3lxTE10a1I0dncxSHNoTEhNSjlSTHV6ZE9fXzhGSV85MmxZd3RKR2V6TlhZQkU5VXM2dnkwQzRjNTlUTmFubU1RdUU1S2dZVFVMTlYyNldMNmJ3T1MweWhtS1htOWVJV0FXdlAzU0xVS1JVU19DLXNTNDhkZWNXeHhEMDQ?oc=5)
5. [东南大学师生热议习近平总书记对高校思想政治工作作出的重要指示精神 - 东大新闻网](https://news.google.com/rss/articles/CBMiZ0FVX3lxTE5OZU5wNUNiOWphRWwzNzFzbFFZTzVzOEROR3d4a09oNlM0NkVCTEJPMWZJdFNuZWlyVUdwUC1VNm9JQ1RwTFB5eG9kWVVRVUJ1dVFxS1VRWnhxTGJSQTZmSXk1VlRGMjQ?oc=5)
<!-- NEWS:END -->

## Run locally

```bash
python scripts/checkin.py
python scripts/fetch_news.py
```
