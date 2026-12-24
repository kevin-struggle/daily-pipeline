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
- Total check-ins: **10** days
- Current streak: **10** days
- Last run: `2026-12-24 12:14:40` (UTC+8)
<!-- STATS:END -->

## Today's News

<!-- NEWS:START -->
Last updated: `2026-12-24 12:14` (UTC+8), full list in [`news/latest.md`](news/latest.md).

1. [全国老干部工作先进集体名单 - 人民网](https://news.google.com/rss/articles/CBMiakFVX3lxTFB4LUt3ZTk1QmVjNnhWcVBhU3RhQ3NlejVGamhPLTdZZTJMTnBBeTYwM3hYWjFvWjRJNFlNaDFqMzh0U1B3OVBpcC16SExCYVhBNy05NFg0bV9QcTc5eHRTQVh1YWgtbXVkNkE?oc=5)
2. [新闻8点见丨山西运城新绛一化工厂爆炸；汽车强制性国家标准发布 - 新京报](https://news.google.com/rss/articles/CBMiZEFVX3lxTFAya1ZtQU8wWkhGRER0dUJSOEp3ZkIyOERCbTZjdFIyZWIteDEyRDZFUG5vQjVEaXBfUEE4TmdGX1RfRTdJMTluNG1GdGZqTVd0NGNqSjJySVplek52ZlRrUlNVMFc?oc=5)
3. [特朗普当面说以色列不缺钱，新总理转头找前任问个明白 - 观察者网](https://news.google.com/rss/articles/CBMic0FVX3lxTE9FOTRnSlQ0QzJ6cXRrUmFDTFI2Y2ZSV2tkcEZ6U3NrdXlXWWJfdThmQnBYZEVzWXg3OVlDd0NwSXlLbWZPdkpnNUdNRU9ZUTBpaFBPN01ub19mUEdOMGtHMnN1TXVHWGV5aWlqX0VuaHpvdEU?oc=5)
4. [北京高校摩洛哥籍教师撰文：中国在全球治理中的重要作用持续提升 - 中阿合作论坛](https://news.google.com/rss/articles/CBMidEFVX3lxTE9IcnRWMXJCc1g0R0JiWG0zdDNoT3ZwLVRzZlBHcmVsQnU2d2VKQUtnZXRhTERNaV8tS2VBdnMzQjBybnBVeTM0NXYyV0pyZDVOOUswWU56NHhWWVpTMGVXV2s0UWJpT3h0cHEtUklxU3VGVDlj?oc=5)
5. [近观2026｜枝叶关情 - 人民网](https://news.google.com/rss/articles/CBMickFVX3lxTFBPbHVzWkk2U1dYQWx4MGRrSTR2RGMyakNhTVpHS3dJY1VicU5OVlVaSFhVS3k1UG5zaHhVVEZQeTBLcHhfY3ZJSTg5cU1mZHFmc1hyMk5Mc3B1QUtvN042Um9yLWJSQmlBTzNKalo2LUFJQQ?oc=5)
<!-- NEWS:END -->

## Run locally

```bash
python scripts/checkin.py
python scripts/fetch_news.py
```
