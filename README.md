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
- Total check-ins: **8** days
- Current streak: **8** days
- Last run: `2026-12-22 12:56:34` (UTC+8)
<!-- STATS:END -->

## Today's News

<!-- NEWS:START -->
Last updated: `2026-12-22 12:56` (UTC+8), full list in [`news/latest.md`](news/latest.md).

1. [吕建中：“能源富足”为什么成为G20迈阿密峰会优先议程 - 搜狐网](https://news.google.com/rss/articles/CBMiiAFBVV95cUxOMGtIa09OellzeU5xbkRodDVxN3lkV2l5dDlkTEZ2WUxTVkt5emJsaGJLcmw1VkYwM3oxdTdTT0ZwbUpOQW1Md0g0SkxOTXc3NHVtQVJCN2Z6bmp2MkZNc0VMZS1uUjk5R1E1RXExZ2N1amR5Q3BhR0ZhT0p2eXAxbDZiaFhmSWdV?oc=5)
2. [习近平听取岑浩辉述职报告 - 中国共产党新闻网](https://news.google.com/rss/articles/CBMia0FVX3lxTE1mc1AwX0JpTjFUMTVWRDlSZzd0aHNZQ1E5N1RLRi1IWVBXV1BZLWQ2bGhtaXg1dFRNM2pGT1V0eVNzcVV6S2JkT0ZQN3Y5MXVGY0tZZG9BelUyNHZNckY0dFFxeVFtckpaYmJV?oc=5)
3. [武切维奇被捕，武契奇召开紧急记者会：这是政治迫害 - 红歌会网](https://news.google.com/rss/articles/CBMicEFVX3lxTE9NdVIzR1dHV21zMG9GeVliWUNvVEVwTWZ6RjhGdGpEcUFnai1sUjJXWlVoczFncElrUnVmRklUaHJtajd2Z0trLVpwdV9UQ01qZi1iUUFCZGZpMDdfenJ3eHdQLUhFWE80aTRKZG1zUGo?oc=5)
4. [今明天我国大部短暂升温 新一股寒潮明起影响我国 - 央视网](https://news.google.com/rss/articles/CBMieEFVX3lxTE92Q203RW03SE16UjVYdVJiSmNobTNzdHRFdzZncnhTX1ZlcUF5dHZib2F6QkczNEZkMzFLVWRnX0V4ZjVFcm5Ndlh4bVh2THZsLUFkSjdiQms3bU5WcldDNkg5NE90azU0THBmUGxfNnBsQS1wM25ROA?oc=5)
5. [上海网约车新规首日合规司机日入破千 出租车生意好转 - 中华网](https://news.google.com/rss/articles/CBMicEFVX3lxTE9xVTRDM2JKNGk3UzVHMmdnVTZ3ZTFUeVp1SXotVDZ2Z2RXMlc5RTVDWmcxYlFxdUJ4VHBSZ2xqV1NGUkU1bl9QZzRVa3FkcFdwSEw4WGc2QnBES3hiN2JCaEU2TDlPNFZCZC1VM2NBbkw?oc=5)
<!-- NEWS:END -->

## Run locally

```bash
python scripts/checkin.py
python scripts/fetch_news.py
```
