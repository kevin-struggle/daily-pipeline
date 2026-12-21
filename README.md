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
- Total check-ins: **7** days
- Current streak: **7** days
- Last run: `2026-12-21 11:15:47` (UTC+8)
<!-- STATS:END -->

## Today's News

<!-- NEWS:START -->
Last updated: `2026-12-21 11:15` (UTC+8), full list in [`news/latest.md`](news/latest.md).

1. [热解读 | G20谋发展：中国方案回应全球南方共同关切 - 中国网新闻中心](https://news.google.com/rss/articles/CBMia0FVX3lxTE0wR1Fja3dMcW1WV1lVc1FUZ2Nubk9pclIwLXYxVDhpU0xZZ1R3S3d1aWg5bWFYRWpyaV9qTHdnYmw4TFV2U2Zxak9DVm5OVVNMd2hqUXM5NUxWdWg5eFJTTEQ1WnRUa1hHOHAw?oc=5)
2. [“让愿担当、敢担当、善担当蔚然成风”（总书记的人民情怀） - 中国共产党新闻网](https://news.google.com/rss/articles/CBMiakFVX3lxTE9sUE85RTZqd1YwSHNMd3RMQUZEMGxRRG5hSUhmRmdfWWlKanZDMnBVb1g1Q3YydFlTeFFLdWtVSkhiMWxsTGcybzBVSWhrLUhHcVFXQy1wdWpIZWlndFJiZk5BalR6U1p5Z0E?oc=5)
3. [本周北京气温先升后降 周一至周三最高气温回升至5℃ - 凤凰网](https://news.google.com/rss/articles/CBMiTEFVX3lxTE1rRnB0eVpkZkwyYmlaX2pURF8wTXhxbEVzX1RXejhfN0hPekFLOW02M1dOTUxLNGVKekFSY3BPd0t5TlYxdGpHdmVxRFc?oc=5)
4. [黎巴嫩总理提议：就解除真主党武装举行全民公投 - 观察者网](https://news.google.com/rss/articles/CBMic0FVX3lxTE5Zbk5Ka3ZfMG5IdE5zV1VsY0k1c011Wm1vZG1kWHVRQkg4SHdUdERVamdKV0VTaVotbExtVHJraVk3SThacnpubTJwMGQ2cnV5NGhsb25VLUFPYS14NXQ3d1A2WF9ScVY1RVVXdms3NnZaSFU?oc=5)
5. [文旅新探｜世遗焕彩 一园千面——颐和园保护性修缮续文脉 - 新华网](https://news.google.com/rss/articles/CBMiggFBVV95cUxOcHB1bF9pUHlHLS1tRFFoSnQtcG5kZG81dW9NcVJBaXlicnB6bm5vUUtOMlZCNTZqOFhZSjJkeGp5SS1EVC1aWUJDdl9ZbWZZWjVKWnlYV1pfQWNyNWkzRThnRzBMLTJwMEVubXMwTGw1ejdsd3BUVl9FZUNNQ1RVVGdB?oc=5)
<!-- NEWS:END -->

## Run locally

```bash
python scripts/checkin.py
python scripts/fetch_news.py
```
