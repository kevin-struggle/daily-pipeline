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
- Total check-ins: **11** days
- Current streak: **11** days
- Last run: `2026-12-25 11:56:26` (UTC+8)
<!-- STATS:END -->

## Today's News

<!-- NEWS:START -->
Last updated: `2026-12-25 11:56` (UTC+8), full list in [`news/latest.md`](news/latest.md).

1. [京冀首条跨省域城市轨道交通线路12月26日开通 - 新华网](https://news.google.com/rss/articles/CBMihwFBVV95cUxOZHRpWXp6akhUU2NOYkg4LWExTXZkMTBfQ0lRdWRWQ1pHRUxFMlBoVzB3a2pOdFl2SkJZb1VXeFFhbUoyVi1GcDVsWld3b19lTzVobmYxMC03U2xSTG5sUUZXdGtTdmtCR3lFeVNDMkRPT0JIRWlWVnNzeHgwM1NlU2s5ZWYtSlE?oc=5)
2. [它来啦，2026年度最大满月 - 四川新闻](https://news.google.com/rss/articles/CBMiY0FVX3lxTFBvanMtTDdNVnFrZlk0ZnZ6c0pwanFJRHpIMGRudEV3UjdVMUV5OHRLbFdrWVpVRGV2cFVHYlQxbmczSVFMVVB4TFZJZC15U0pqSXh3WU4tUHpqU285cUVvTUdxYw?oc=5)
3. [平陆运河通航百日 货运量超500万吨 - 中国共产党新闻网](https://news.google.com/rss/articles/CBMiakFVX3lxTE1LTkR0clJnd0FrU0VMblpESFNDM3pkbXotcTF0bm1GeGVveUJaQndkRkM1QmJxTzBWaGxsd3JjXzFKSDJ2VVRFaWE1WjdpcnlpR3RJRHFrbDZmaDA1MktmaE9IR3QxRGE5bHc?oc=5)
4. [【新思想引领新征程】富民产业托起乡村幸福生活 - 人民网](https://news.google.com/rss/articles/CBMickFVX3lxTE1FTGpWTVNXWXBhY1NaZHhwSEdFMExRV0VYOFc0bmJGZlFRTVJCYmFxaVBLS2ZqU1l0cGhjcUwwdXV1UUFqYjNTNnZrX1dFSGw2N1ZNclRoeGMwb2Rham1BM0RDaTNTNThPNUl0R0djYUZidw?oc=5)
5. [礼县苹果35.71亿元品牌价值背后的产业密码_陇南 - 中国甘肃网](https://news.google.com/rss/articles/CBMia0FVX3lxTFBXQ3dHV3JRU0YtdUhUQ0JuYkoyT1BVVk5jNjM0cGZ1el9YZHRLaXY5NnR0Q0Fqc05OTjRSX2hIWkwyS0xBMUVuX2xtRkZmMklLUWYwNWtuR3pzZjF4MzI3bWJIWUlOaG5teEtZ?oc=5)
<!-- NEWS:END -->

## Run locally

```bash
python scripts/checkin.py
python scripts/fetch_news.py
```
