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
- Total check-ins: **12** days
- Current streak: **12** days
- Last run: `2026-12-26 11:54:42` (UTC+8)
<!-- STATS:END -->

## Today's News

<!-- NEWS:START -->
Last updated: `2026-12-26 11:54` (UTC+8), full list in [`news/latest.md`](news/latest.md).

1. [习近平：中共领导干部要模范贯彻执行民主集中制 - 联合早报](https://news.google.com/rss/articles/CBMia0FVX3lxTE1Dai1xODd2b1lOb1pMMHM5QVpaaVFxT2t5QlJVV25QSXQ0TDhkaW9qYTdscVNpSnRPOHRydUYzMENvdHZLbTRRcUhJVU44eGh2VDRwcjNOT1VZWFlJUDJabUxsSV9URFpJaGpJ?oc=5)
2. [时政微观察丨“老百姓的事就是大事” - 央视网](https://news.google.com/rss/articles/CBMieEFVX3lxTFBKaE80VUtDM0JWMlNETlBLdjJEYzhuRFRMZ2YydlAxa0VwcTZCQUJyNExoZk9SbWltYXU4bVZ0WGFEZzNKaW1JYXpiYzlMMjM0Tjd3TmllcGxtTmZCY3hnc0RUVnNmX2oweENsTWZwLWFrUUh4cHlVRA?oc=5)
3. [【国际3分钟】名为“安保”，实为扩军：日本新版“安保三文件”扯下了谁的遮羞布？ - 中国新闻网](https://news.google.com/rss/articles/CBMiaEFVX3lxTE0zbmN1SnYtQzI5MnZ1X192THpfajI0bXpLMGZQTjg1Q2s1VlEya1l5ZmpSWTRfMFdzMG5GWkpKUkV5OTBpTUY5VTVQZEdFUHFTdE04b2FYblV0RnhGeEl2cEdEaS1zN3Fh?oc=5)
4. [京冀首条跨省域地铁北京地铁 22 号线正式通车，串联北京、河北燕郊 - IT之家](https://news.google.com/rss/articles/CBMiTEFVX3lxTE9iNEx3WkwwWEQ3WlhNdVN4MXpjdmJnQ0dPd0dGU1lFWUVNbUlHVW9RdDFhUDN0T2FGUnd2TVo5cnh2M3RfNVR2TDh0c00?oc=5)
5. [伊朗称在美国封锁下仍允许中国船只通过霍尔木兹海峡 - RFI](https://news.google.com/rss/articles/CBMi_wJBVV95cUxNeWFoNnpXTjgyc0xOcEdjYURMUXhkdkx5VHBGaHlsT2QtM192NmU5d3ljeUZBeTBWMkJMZkZ1cHl6Snd1MWhETEVwV1IwTFVsZ252ZEF2aDJBcDVNa2lVRXBwWkxvUGFBaGhDT3BxTVRUMmRkVTZjVFJaOGgzTWw4UmNTLUxHREYxVVNIOXFrc1h0dDdGQTV0bG5FV0Vvb3I0dzh4aXRqaTR6MkNlalZQVk0tQUc1UXNRblhtQWJfazktQmxRYlFkQXc1VVhoMnl6dlJuZjl2T1N1dVUwallzbU9CeXVYNmZDSTlORkVRRnN2UGRsTjZ6azFtTjItQzc0UTlOMEI5eVVSRW90cmNlb3puLVlrWjFyblFXbjJyNDNaOFlmSU9ZQU55ZmF4c1lNZjBmSjNmbXhVdGVpaTVZeUJNVHk0OTl4OXVPTzZ2M3hsZnVYQmx6b0Q3cUplRlU2RlFheDVyRnI4dUc2ZlE1R2N4aHdUQlNsQTJ2d1pwaw?oc=5)
<!-- NEWS:END -->

## Run locally

```bash
python scripts/checkin.py
python scripts/fetch_news.py
```
