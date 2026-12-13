# README · Results 图改版方案（第三版）

范围：只改 main 分支 README 里 Results 开头的图。合进新 case 时图的高度不变。

[放进 README 看效果 →](proposals/domains/)

## 1 · 增长图

高度 = 项目数，每种颜色是一个领域，黑色小旗 = 新支持的硬件平台。

<img src="proposals/figures/growth.svg" width="100%">

## 2 · 按领域分卡片

每个领域一张卡片，固定显示该领域加速比最高的 3 个项目，右上角是项目总数，所以卡片高度一致、对得齐。合进一个 case：只有它进了本领域前 3 才会换一行，否则只是项目数 +1；新增一个领域：多一张卡片。全部项目放在下面的「点开看全部」里。

<img src="proposals/figures/domains.svg" width="100%">

<details>
<summary>All 31 projects in one list</summary>

<img src="docs/figures/results-overview.svg" width="100%">

</details>

## 数据和重画

两张图都从 [`make_results_overview.py`](docs/figures/make_results_overview.py) 的 `PROJECTS` 读数据，加新 case 的流程不变。增长图额外需要每个项目进 README 的日期和硬件平台列表，写在 [`proposals/make_proposals.py`](proposals/make_proposals.py) 开头；每个领域显示几个项目由 `domain_grid(K=3)` 决定。

```bash
python3 proposals/make_proposals.py   # 重画 proposals/figures/*.svg
```

原 README 在 [DAGroup-PKU/ResearchBoost-Agent](https://github.com/DAGroup-PKU/ResearchBoost-Agent)；前两版方案（A–D、自动翻页、前 10）在本仓库的提交历史里。
