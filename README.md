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
- Total check-ins: **9** days
- Current streak: **9** days
- Last run: `2026-12-23 12:07:31` (UTC+8)
<!-- STATS:END -->

## Today's News

<!-- NEWS:START -->
Last updated: `2026-12-23 12:07` (UTC+8), full list in [`news/latest.md`](news/latest.md).

1. [中共中央政治局常务委员会召开会议研究部署甘肃会宁抗震救灾工作中共中央总书记习近平主持会议 - 山东省工业和信息化厅](https://news.google.com/rss/articles/CBMic0FVX3lxTE9fVUsyRG1FVkllUk5WRUVuRzhFbm1FeEJiVTd3S1BuMjBrMmtKd1ZrSWg1dmRETVFRU1o4NVUydGFMYnhqeG9VUVNTWWZPbUw5VTVNdEl6NmhsdHJrclFGazRPcXRoeGVSUEVhdVJ5Sm83N2c?oc=5)
2. [特朗普总统会晤以色列新总理 伊朗与加沙成重点 - 美国之音](https://news.google.com/rss/articles/CBMihAFBVV95cUxPeWtCWUFxY2JWa2pkV0dFTERGUHp4bjJ6REhEbzFWcV9HdTdHVnRmbFhwOGppcDVNcUdFeDd3THNORklNUzREYVpJblBLdGFBWlBzNXQtX0ZLeGpyV0RITXBaay13Zzd6VmEydUgwTHhDalhoeEx1ZEk1MHhVZDdaeGdlczjSAYcBQVVfeXFMT2NsbEI4UEdkQWNEb2JtY0R2NlFwU2dCWTRNaklFcDhSMWlPQS1hSE1VLU9YMjRJQUQ2aWpPeV85ZnF1ZHhSaUVuTHRacDFHTnlFRHFFbzlweURqQ0ZUcnVuWFJ2bEREakRDd01qMEV2RGljRmt4bEVPSnRQaU1FVDNiSVBiczh3?oc=5)
3. [寒潮预警：中东部大部气温将下降6至8℃ 东北局地降幅超14℃ - 新华网](https://news.google.com/rss/articles/CBMigwFBVV95cUxPM2lGeXdlMUxvT3dqdXJXY004dDZ2al9UZWJRUkdRb0pHSnZSRTBXUzdPcExja2lmaHd5SUNZSkRBRWI2dDU4c3Y5TlJMVkpGWXR2QzF6Z00xOXEzU0F0a1NYX0tDWjBxU1VQbVNfMW1HRXhSTlJnSzVJT0o1eTZ6NUdTTQ?oc=5)
4. [古特雷斯联合国秘书长任期结束 新人选尚未能确定 安理会提名临时秘书长 - dw.com](https://news.google.com/rss/articles/CBMi0AJBVV95cUxOdGYtVzBkdi0zeGVxNFR4NzFEMFZfZDFhaXhxalJBWHRYOGdOWWRKQjFHV0dRcFJkTTZNMzQ4aGFZR3JEM0pGRXpkOXRQNXF5WGtOZFh6cWFiUGVWdXpJcFRWTWdYLXZqQy1VSTc5ajhDMDRPYTloS3ZibU5veFJpQm9vUDgzVjI2ODFVOWhpY0piMWZ2MXJuMlVTb25NV0hDZmNUamRCTkc0bF81TFZVcFJWUXZtb09CTEZpN2szZUw1aC13ZVNNank4bjVwSnRzMDdlR2R6Q2VJMko5SFZySU4xTXJ5RDFQUDktdktySEdSRlZWSDBla1BLblY0Q0R1bXRJNUp0aFF6aERFUW5Za1JxTFlQRFJsSnVnNmJxY1R2WjF3cktLT3lGVXh4LWl2U2JIVWphQVk3eXJtOFdVdEFLTWRjZDktTkhIa0EyMVTSAdACQVVfeXFMTmdJaGphWTJGbVRiMjFhZ0o1dE53dTNLRXl1NTJDaU1BUXY4d1FRMDBtU25aODBmdE9acF9mYmlINTJFQ1FQZmNUNUU2ZDVvQ3BSNDV5MEtZZzJ2STJkLVpLTHFCT1NuRFpvQmhkMTNGMy12VzZkem5xRzI5WkxhaXJZTVlBR0xXX05pTVdQcmNQM2trMFpveDJGWmFGclNZU01zVVBNWWtMM3dkaUtXX3NIaXd2aERQQnB5ZDdld3BWdXFqYURTMWxDcFlZTjZ0dkw1VGtpM3ZiSjdxa2k2YVBmTGVlWkRqMG1YODBiZTN3ZzEyVm40MGtJSk5JbTlfaUV2cXpsN2tGUklfbFU0OTh3bUM5X2dzTGhyVmRZZ1Y4Sl9Pb2g1VXV4WVNZTDd5dms0c2oyVk1pS2MtM2R1SW43WWI0WWVXd1Nwd09UTWsy?oc=5)
5. [一见·听取述职报告，习近平主席牵挂港澳发展 - 新湖南](https://news.google.com/rss/articles/CBMiX0FVX3lxTE1sNGtkUkJLc0RoWlprQTRyaFdBcDVZSXJzWWJGQVMtWVVYWXVZVUVpVU16cVAzb29GM3V1YTFrVmVpQmU0UGZnWms5THFWNXRjOXc0Njl4M2tYWks2bHdr?oc=5)
<!-- NEWS:END -->

## Run locally

```bash
python scripts/checkin.py
python scripts/fetch_news.py
```
