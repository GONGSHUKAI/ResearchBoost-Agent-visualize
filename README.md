# README · Results 图改版方案（第六版）

范围：只改 main 分支 README 里 Results 开头的图。合进新 case 时图的高度不变。

## 1 · 仓库 Gallery

每个 case 一张卡片，点卡片直接进对应仓库。默认露出加速比最高的 9 个，其余折叠在下面；新 case 只是多一张卡片，默认高度不变。

<p align="center">
<a href="https://github.com/AI4AI-for-Anything/Faster-Motus"><img src="proposals/figures/gallery/motus.svg" width="32.5%" alt="Faster-Motus: 9.59× on RoboTwin 2.0 fine-tuning, bitwise validation"></a>
<a href="https://github.com/DAGroup-PKU/G-STAR"><img src="proposals/figures/gallery/g-star.svg" width="32.5%" alt="G-STAR: 2.72–6.18× on Text-to-image · merged upstream, statistical validation"></a>
<a href="https://github.com/AI4AI-for-Anything/Faster-RAE"><img src="proposals/figures/gallery/rae.svg" width="32.5%" alt="Faster-RAE: 5.32× on Stage-1 decoder + GAN training, statistical validation"></a>
<a href="https://github.com/JoeyXuquant11/Faster-Wan22-VSA-MUSA"><img src="proposals/figures/gallery/wan2-2-vsa.svg" width="32.5%" alt="Faster-Wan22-VSA-MUSA: 5.28× on Wan2.2-TI2V-5B + VSA fine-tuning, statistical validation"></a>
<a href="https://github.com/JoeyXuquant11/Faster-SANA-WM-MUSA"><img src="proposals/figures/gallery/sana-wm.svg" width="32.5%" alt="Faster-SANA-WM-MUSA: 4.85× on SANA-WM Stage-1 training, statistical validation"></a>
<a href="https://github.com/AI4AI-for-Anything/Faster-RoboTwin"><img src="proposals/figures/gallery/robotwin.svg" width="32.5%" alt="Faster-RoboTwin: ≈4.38× on π0.5 policy evaluation, bitwise validation"></a>
<a href="https://github.com/HaoqinHong/Physics-Informed-Deformable-Gaussian-Splatting-ResearchBoost"><img src="proposals/figures/gallery/pidg-module.svg" width="32.5%" alt="PIDG: 4.17× on Optical-flow module group, task metric validation"></a>
<a href="https://github.com/AI4AI-for-Anything/Faster-FastWAM"><img src="proposals/figures/gallery/fastwam.svg" width="32.5%" alt="Faster-FastWAM: 3.46× on FastWAM-LIBERO training, task metric validation"></a>
<a href="https://github.com/moonight3547/Faster-RF-DETR-Seg-RBA"><img src="proposals/figures/gallery/rf-detr-seg.svg" width="32.5%" alt="Faster-RF-DETR-Seg: 3.16× on Instance-mask training on COCO, bitwise validation"></a>
</p>

<details>
<summary><strong>22 more repositories</strong> · 31 in all, by speedup</summary>

<p align="center">
<a href="https://github.com/moonight3547/Faster-CoTracker3-RBA"><img src="proposals/figures/gallery/cotracker3.svg" width="32.5%" alt="Faster-CoTracker3: 3.07× on Point-tracking training on Kubric, statistical validation"></a>
<a href="https://github.com/EvolvingLMMs-Lab/LLaVA-OneVision-2#training-acceleration"><img src="proposals/figures/gallery/llava-onevision-2.svg" width="32.5%" alt="LLaVA-OneVision-2: 2.2–3.0× on 4B SFT · merged upstream, statistical validation"></a>
<a href="https://github.com/OpenWAM-Official/OpenWAM#training-acceleration"><img src="proposals/figures/gallery/openwam.svg" width="32.5%" alt="OpenWAM: 2.54–2.77× on OpenWAM-α SFT · merged upstream, task metric validation"></a>
<a href="https://github.com/RuiyangSi/Faster-MetaQuery"><img src="proposals/figures/gallery/metaquery.svg" width="32.5%" alt="Faster-MetaQuery: 2.62× on Text-to-image pretraining, statistical validation"></a>
<a href="https://github.com/AI4AI-for-Anything/Faster-LLaVA"><img src="proposals/figures/gallery/llava.svg" width="32.5%" alt="Faster-LLaVA: 2.39× on LLaVA-1.5-7B stage-2 fine-tuning, statistical validation"></a>
<a href="https://github.com/micky-li-hd/Faster-ProteinMPNN"><img src="proposals/figures/gallery/proteinmpnn.svg" width="32.5%" alt="Faster-ProteinMPNN: 2.25× on ProteinMPNN training, exploratory validation"></a>
<a href="https://github.com/SuperFCR/Faster-VGGT"><img src="proposals/figures/gallery/vggt.svg" width="32.5%" alt="Faster-VGGT: 2.19× on VGGT-1B fine-tuning, statistical validation"></a>
<a href="https://github.com/AI4AI-for-Anything/Faster-YOCO"><img src="proposals/figures/gallery/yoco.svg" width="32.5%" alt="Faster-YOCO: 2.12× on YOCO-3B pretraining, statistical validation"></a>
<a href="https://github.com/AI4AI-for-Anything/Faster-SelfForcing"><img src="proposals/figures/gallery/self-forcing.svg" width="32.5%" alt="Faster-SelfForcing: 2.08× on Self-Forcing video DMD training, statistical validation"></a>
<a href="https://github.com/AI4AI-for-Anything/Faster-R3"><img src="proposals/figures/gallery/r3.svg" width="32.5%" alt="Faster-R3: 2.08× on BAGEL 7B-MoT Tree-RL, bitwise validation"></a>
<a href="https://github.com/2018cx/Faster-MiniMax-H3"><img src="proposals/figures/gallery/minimax-h3.svg" width="32.5%" alt="Faster-MiniMax-H3: 1.86× on MiniMax-H3 LoRA fine-tuning, statistical validation"></a>
<a href="https://github.com/AI4AI-for-Anything/Faster-BAGEL"><img src="proposals/figures/gallery/bagel.svg" width="32.5%" alt="Faster-BAGEL: 1.82× on BAGEL 7B-MoT SFT, statistical validation"></a>
<a href="https://github.com/AI4AI-for-Anything/Faster-DMD"><img src="proposals/figures/gallery/dmd2.svg" width="32.5%" alt="Faster-DMD: 1.72× on One-step SD1.5 distillation, statistical validation"></a>
<a href="https://github.com/YHDGD5/Faster-State"><img src="proposals/figures/gallery/state.svg" width="32.5%" alt="Faster-State: 1.68× on State training on Tahoe-100M, statistical validation"></a>
<a href="https://github.com/AI4AI-for-Anything/Faster-LLM2Vec"><img src="proposals/figures/gallery/llm2vec.svg" width="32.5%" alt="Faster-LLM2Vec: 1.60× on Mistral-7B LoRA · MNTP / SimCSE, statistical validation"></a>
<a href="https://github.com/AI4AI-for-Anything/Faster-JiT"><img src="proposals/figures/gallery/jit.svg" width="32.5%" alt="Faster-JiT: 1.56× on JiT-B/16 ImageNet 256 training, statistical validation"></a>
<a href="https://github.com/micky-li-hd/Faster-Protenix"><img src="proposals/figures/gallery/protenix.svg" width="32.5%" alt="Faster-Protenix: 1.55× on Protenix 2.0 training, manual review validation"></a>
<a href="https://github.com/cai114514/Faster-nnUNet"><img src="proposals/figures/gallery/nnu-net.svg" width="32.5%" alt="Faster-nnUNet: 1.42× on 3D medical segmentation training, statistical validation"></a>
<a href="https://github.com/hwbhwbhwb/Faster-SuperMimic"><img src="proposals/figures/gallery/supermimic.svg" width="32.5%" alt="Faster-SuperMimic: 1.38× on World-model + BPTT training, statistical validation"></a>
<a href="https://github.com/sen-ye/faster-ferminet"><img src="proposals/figures/gallery/ferminet.svg" width="32.5%" alt="Faster-FermiNet: 1.25× on All-electron training · KFAC, bitwise validation"></a>
<a href="https://github.com/AI4AI-for-Anything/Faster-NanoChat"><img src="proposals/figures/gallery/nanochat.svg" width="32.5%" alt="Faster-NanoChat: 1.20× on NanoChat D24 FP8 training, statistical validation"></a>
<a href="https://github.com/HaoqinHong/Physics-Informed-Deformable-Gaussian-Splatting-ResearchBoost"><img src="proposals/figures/gallery/3dgs.svg" width="32.5%" alt="Original 3DGS: 1.13× on Mip-NeRF360 full pipelines, task metric validation"></a>
</p>

</details>

[放进 README 看效果 →](proposals/gallery/)

## 2 · 排行榜（自动翻页，上一版方案）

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
python3 proposals/make_proposals.py   # 项目数据来自 docs/figures/make_results_overview.py，仓库链接在 REPOS
```

前几版方案在本仓库的提交历史里。
