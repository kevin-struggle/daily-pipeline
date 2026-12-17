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
- Total check-ins: **3** days
- Current streak: **3** days
- Last run: `2026-12-17 11:58:19` (UTC+8)
<!-- STATS:END -->

## Today's News

<!-- NEWS:START -->
Last updated: `2026-12-17 11:58` (UTC+8), full list in [`news/latest.md`](news/latest.md).

1. [北京对“习特会”高度评价，但现实情况更为复杂 - 纽约时报中文网](https://news.google.com/rss/articles/CBMickFVX3lxTFBhY3JiU0M0Z0xCT3prLUxtVUdjN1hVdnlQMjM5aFdlVTBWSDAwaHoyOC1VaFVGVDc5cmduel84dzBJdW81NXA5bzFrQkg2Q185NGJHVlVLcnNMZUM0NlMxVkd2V1kzY0pORU9aQ3hNT1ladw?oc=5)
2. [习近平继续出席二十国集团领导人第二十一次峰会 - 国家体育总局](https://news.google.com/rss/articles/CBMiZEFVX3lxTE56SFh6bjBRLTIxQl9ZQkZlUzloSGVxTE5waTI2Z0dTX21IdnhNS2Y3aXJ3QXpvSjYxU0VabjFMNlFNS3gyRklmTHdrZlVNTjdmSjd0Tjh1MVVab0szb012T2xPNGo?oc=5)
3. [三部门向甘肃增调1000套救灾板房 - 新浪财经_金融信息服务商](https://news.google.com/rss/articles/CBMickFVX3lxTE5UbEt4SDlkMlc1MVhJblJIZEtaLTRsdV9GTHNrVld6QnV3WmdRbDJKR3FZS2tsUXVaUDZ1YV82cjJ4a3FneDM1WFdISXBoU0pjQ3BxWkVTSl84WVRBc0s4d3k3czdLb1pGS3JFbU1iQWpTdw?oc=5)
4. [2026中国新媒体大会综述：潮领变革 媒启新篇 - 潮新闻客户端](https://news.google.com/rss/articles/CBMingFBVV95cUxQVGlZSEM5ODdnSEdLWmlmSlN3R3g2SEF2bkpHa2VpUW94MWVGTVVzRWxsQzAxYUdRMGZzWFFndi1RVGIta24wNFhOTVR6UnJ4QnZWbG1XSEIxbmRaeWdyME9ubTlwTDdxZlJ1TndqTFBkM3Z1NllfWkx5emprTUVNNExjOFRLMFZ4LWl5ckhyODBCVEJ6dDc5ek9ySWFNdw?oc=5)
5. [火箭为什么要换地方发射 海上发射优势多 - 中华军事](https://news.google.com/rss/articles/CBMicEFVX3lxTE55aUVtRFJsT3lGQm1KMGJSY3ZVY28xejVucHZKMno5NmRvZkJSSVNsaDJyNlp5a1haT29tbURoT21SYmRyNEp6MWJ3Ym51YjdwSkh1NzFjblVsOTFHQ0ZQbzZ0RUtTMlFCTnZCZFpac0c?oc=5)
<!-- NEWS:END -->

## Run locally

```bash
python scripts/checkin.py
python scripts/fetch_news.py
```
