# README · Results 图改版方案（第二版）

范围：只改 main 分支 README 里 Results 开头的图。目标：合进新 case 时图的高度不变，同时体现 case、领域和硬件三方面的增长。

GitHub README 不能运行脚本，图片也不响应鼠标，所以 README 里能做的交互只有三种：动画 SVG（自动翻页）、`<details>` 点击展开，以及点击图片跳到主页 [#research](https://ai4ai-for-anything.github.io/#research)（主页上可以按领域筛选）。两个方案都用到这三种。

| | Results 开头放什么 | 合进一个 case | 高度 |
|---|---|---|---:|
| 现状 | 全量排行榜 | +1 行（+32 px） | 1,278 px |
| 方案甲 | 增长图 + 排行榜（10 行窗口，自动翻页）+ 点开看全部 | 曲线升高，排行榜多翻一点 | 586 + 612 px |
| 方案乙 | 增长图 + 排行榜前 10 + 点开看全部 | 曲线升高，「+N more」加一 | 586 + 612 px |

## 1 · 增长图（两个方案共用）

case、领域、硬件画在一张图里：高度是项目数，每种颜色是一个领域，色带从该领域第一个项目那天开始；黑色小旗是新支持的硬件平台。

<img src="proposals/figures/growth.svg" width="100%">

## 2 · 排行榜

和现在一样，每行有项目、加速比和验证方式，只是固定成 10 行高。

### 方案甲 · 自动翻页

每页停 4.5 秒，依次显示 1–10 → 8–17 → 15–24 → 22–31，右下角显示当前页码。系统开启「减少动态效果」时只显示第一页。

<img src="proposals/figures/leaderboard-pages.svg" width="100%">

[放进 README 看效果 →](proposals/pages/)

### 方案乙 · 前 10 + 点开看全部

<img src="proposals/figures/leaderboard-top10.svg" width="100%">

<details>
<summary>All 31 projects in one list</summary>

<img src="docs/figures/results-overview.svg" width="100%">

</details>

[放进 README 看效果 →](proposals/top10/)

## 数据和重画

三张图都从 [`make_results_overview.py`](docs/figures/make_results_overview.py) 的 `PROJECTS` 读数据，加新 case 的流程不变。增长图额外需要每个项目进 README 的日期（来自 `git log -S`）和硬件平台列表，这两项写在 [`proposals/make_proposals.py`](proposals/make_proposals.py) 开头。

```bash
python3 proposals/make_proposals.py   # 重画 proposals/figures/*.svg
```

原 README 在 [DAGroup-PKU/ResearchBoost-Agent](https://github.com/DAGroup-PKU/ResearchBoost-Agent)；第一版的 A–D 四个方案在本仓库的提交历史里。
