# README · Results 图改版方案

范围：只改 main 分支 README 里 Results 的第一张图（现在是 [`results-overview.svg`](docs/figures/results-overview.svg)，每个 case 一行）。目标：合进新 case 时图不再变长，图本身能体现可拓展性。

| 方案 | 合进一个 case | 新增一个领域 | 现在的高度 |
|---|---|---|---:|
| 现状 · 全量排行榜 | +1 行（+32 px） | 图例 +1 项 | 1,278 px |
| A · 增长曲线 | 曲线升高，图不变 | 领域条 +1 行（+19 px） | 823 px |
| B · 领域点阵 | 多一个点，图不变 | +1 行（+60 px） | 820 px |
| C · 领域 × 阶段覆盖 | 格子里多一个点，图不变 | +1 行（+46 px） | 664 px |
| D · Top 5 + 全部名单 | 名单大约每 5 个 case 多一行 | +1 行 | 742 px |

每个方案下面的「放进 README 看效果」是完整 README，只换了这一张图。

## A · 增长曲线

累计项目数随时间的变化（社区 vs 核心团队），下面是每个领域、每个硬件平台第一个 case 出现的时间。

<img src="proposals/figures/a-growth.svg" width="100%">

[放进 README 看效果 →](proposals/a-growth/)

## B · 领域点阵

每个领域一行，每个项目一个点（实心 = 核心团队，空心 = 社区），右边是该领域最高加速比；最后一行虚线留给下一个领域。

<img src="proposals/figures/b-domains.svg" width="100%">

[放进 README 看效果 →](proposals/b-domains/)

## C · 领域 × 阶段覆盖

领域 × 加速的是哪类任务（训练 / 微调 / RL 与蒸馏 / 推理与评测）。虚线格 = 还没有 case。

<img src="proposals/figures/c-coverage.svg" width="100%">

[放进 README 看效果 →](proposals/c-coverage/)

## D · Top 5 + 全部名单

改动最小：保留排行榜，只画前 5 名，其余按领域列出名字和加速比。

<img src="proposals/figures/d-top5.svg" width="100%">

[放进 README 看效果 →](proposals/d-top5/)

## 现状

<details>
<summary>展开现在的 results-overview.svg（31 行）</summary>

<img src="docs/figures/results-overview.svg" width="100%">

</details>

## 数据和重画

四张图都从 [`make_results_overview.py`](docs/figures/make_results_overview.py) 的 `PROJECTS` 读数据，加新 case 的流程不变。A 额外用到每个项目进 README 的日期（`git log -S`），C 额外用到每个项目的任务类型；这两项在 [`proposals/make_proposals.py`](proposals/make_proposals.py) 里各一张表。

```bash
python3 proposals/make_proposals.py   # 重画 proposals/figures/*.svg
```

原 README 在 [DAGroup-PKU/ResearchBoost-Agent](https://github.com/DAGroup-PKU/ResearchBoost-Agent)。
