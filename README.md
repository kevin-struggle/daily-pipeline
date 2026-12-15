# daily-pipeline

每日自动打卡流水线：每天由 GitHub Actions 定时自动追加一条打卡记录并提交到仓库。

## 工作方式

- **定时触发**：每天 UTC 00:00（北京时间 08:00），配置见 [`.github/workflows/daily-checkin.yml`](.github/workflows/daily-checkin.yml)
- **手动触发**：在仓库的 Actions 页面选择 `Daily Check-in` → `Run workflow`
- **执行逻辑**：运行 `python3 scripts/checkin.py`，把当天日期追加到 [`activity.log`](activity.log)，并刷新下方统计；随后由 workflow 自动 commit & push
- **防重复**：同一天多次运行只会刷新统计，不会重复写入打卡记录

## 打卡统计

<!-- STATS:START -->
- 累计打卡：**1** 天
- 连续打卡：**1** 天
- 最近一次运行：`2026-12-15 08:59:10`（UTC+8）
<!-- STATS:END -->

## 本地运行

```bash
python scripts/checkin.py
```
