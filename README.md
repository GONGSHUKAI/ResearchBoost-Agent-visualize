# README · Results 图改版方案（第五版）

范围：只改 main 分支 README 里 Results 开头的图。合进新 case 时图的高度不变。

## 1 · 增长图

纵轴是项目数，每条色带是一个领域，上方标签是新支持的硬件平台。新配色同时用在下面两个排行榜里。

<img src="proposals/figures/growth.svg" width="100%">

## 2 · 排行榜（自动翻页）

### 乙 · 按领域翻页

每页一个领域，上方的领域标签跟着当前页高亮；窗口固定 5 行（最大的领域有 5 个项目），项目少的领域下方留空。`#` 是在全部 31 个项目里的排名。

<img src="proposals/figures/domain-pages.svg" width="100%">

[放进 README 看效果 →](proposals/by-domain/)

### 甲 · 按排名翻页（上一版的动画）

10 行窗口，1–10 → 8–17 → 15–24 → 22–31。

<img src="proposals/figures/leaderboard-pages.svg" width="100%">

[放进 README 看效果 →](proposals/by-rank/)

两个方案下面都保留「All 31 projects in one list」折叠的完整列表。

## 重画

```bash
python3 proposals/make_proposals.py   # 数据来自 docs/figures/make_results_overview.py 的 PROJECTS
```

前几版方案在本仓库的提交历史里。
