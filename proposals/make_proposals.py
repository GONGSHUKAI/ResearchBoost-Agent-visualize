"""Draw the candidate replacements for docs/figures/results-overview.svg (README › Results).

figures/gallery/*.svg: one card per repository (domain, contributor, workload, speedup, validation);
    the README shows them three to a row, each linked to its repository, the first nine by speedup
    and the rest behind one <details>.
leaderboard-pages.svg: the ranked list in a fixed 10-row window that pages through every project.
domain-pages.svg: one domain per page in a fixed K-row window, with a tab bar showing which domain is on.
Both pagers are CSS animations, so they play in a GitHub README.
Project data comes from docs/figures/make_results_overview.py (PROJECTS, DOMAINS, COMMUNITY);
this file adds each project's repository and a one-line workload (REPOS).

    python3 proposals/make_proposals.py
"""
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = ROOT / "docs/figures/make_results_overview.py"
ns = {"__file__": str(SRC)}
exec(SRC.read_text(encoding="utf-8").split("\nfor lang, suffix in")[0], ns)  # everything but the file writes
PROJECTS, DOMAINS, COMMUNITY = ns["PROJECTS"], ns["DOMAINS"], ns["COMMUNITY"]
INK, INK2, MUTED, ACCENT, GRAY_BAR = ns["INK"], ns["INK2"], ns["MUTED"], ns["ACCENT"], ns["GRAY_BAR"]
GRID, STRIPE, SURFACE, BORDER, FONT, W = ns["GRID"], ns["STRIPE"], ns["SURFACE"], ns["BORDER"], ns["FONT"], ns["W"]
bar_path, hatch, people = ns["bar_path"], ns["hatch"], ns["people"]


N = len(PROJECTS)
DOMS_USED = [k for k in DOMAINS if any(p[1] == k for p in PROJECTS)]
hi_of = lambda v: v[1] if isinstance(v, tuple) else v
lo_of = lambda v: v[0] if isinstance(v, tuple) else v
CSS = (
    f"text{{font-family:{FONT}}}"
    f".title{{font-size:26px;font-weight:700;fill:{INK}}}.sub{{font-size:15px;fill:{MUTED}}}"
    f".col{{font-size:12.5px;font-weight:600;fill:{MUTED};letter-spacing:.04em}}"
    f".name{{font-size:15.5px;font-weight:600;fill:{INK}}}.dom{{font-size:13px;fill:{MUTED}}}"
    f".val{{font-size:15.5px;font-weight:700;fill:{INK};font-variant-numeric:tabular-nums}}"
    f".leg{{font-size:13px;fill:{INK2}}}.tick{{font-size:12px;fill:{MUTED};font-variant-numeric:tabular-nums}}"
    f".foot{{font-size:12.5px;fill:{MUTED}}}"
    f".axis{{font-size:13px;font-weight:600;fill:{MUTED};letter-spacing:.01em}}"
    f".chip{{font-size:13.5px;font-weight:600;fill:{INK2}}}"
    f".kpi{{font-size:34px;font-weight:800;fill:{INK};font-variant-numeric:tabular-nums}}"
    f".kpil{{font-size:13.5px;fill:{MUTED}}}"
    f".lab{{font-size:14px;fill:{INK}}}.labb{{font-size:14px;font-weight:700;fill:{INK};font-variant-numeric:tabular-nums}}"
    f".row{{font-size:14px;fill:{INK2}}}.rowb{{font-size:14px;font-weight:700;fill:{INK};font-variant-numeric:tabular-nums}}"
)


esc = lambda s: str(s).replace("&", "&amp;").replace("<", "&lt;")


def svg(H, title, desc, body, defs=""):
    return "\n".join([
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
        f'<title id="t">{esc(title)}</title>', f'<desc id="d">{esc(desc)}</desc>',
        f'<defs>{defs}<style>{CSS}</style></defs>',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="{SURFACE}" stroke="{BORDER}"/>',
        *body, '</svg>', ''])


def text_w(s, size=14.0):
    # rough advance width of a system sans at `size` px
    w = 0.0
    for ch in s:
        if ord(ch) > 0x2E80:
            w += 1.0
        elif ch in "il.,:;|!'·":
            w += 0.28
        elif ch in "fjrt-() ":
            w += 0.36
        elif ch in "mwMW":
            w += 0.86
        elif ch.isupper() or ch.isdigit() or ch == "×":
            w += 0.64
        else:
            w += 0.55
    return w * size


# Domain colours: adjacent pairs in the order below pass the dataviz palette validator (CVD and normal-vision
# separation); the old colours were fully saturated, with near-black for 3D reconstruction.
PALETTE = {"mllm": "#62bb78", "img": "#c06240", "llm": "#467cc0", "vid": "#deaf56",
           "emb": "#7b62b8", "sci": "#e695b4", "3d": "#9c4246", "cv": "#4cb3d4"}
for _k, _c in PALETTE.items():
    DOMAINS[_k] = (_c, *DOMAINS[_k][1:])


# ───────────────────────────── shared by the two pagers ─────────────────────────────
VALID = {"bitwise": "Bitwise", "stat": "Statistical", "task": "Task metric", "explore": "Exploratory", "manual": "Manual review"}
CHIP = {"bitwise": ("#FBEAEA", "#E7C2C2", ACCENT), "stat": ("#F3F0F0", "#E4DCDC", INK2),
        "task": ("#EEF4FA", "#D3E2F0", "#2F5F8A"), "explore": ("#FFFFFF", "#D9CFCF", MUTED),
        "manual": ("#F8F1EA", "#E6D5C3", "#7A5634")}
# Short domain names, as on the README's results card (card-results-en.png).
SHORT = {"img": "Image gen", "vid": "Video gen", "3d": "3D recon", "cv": "Vision"}
short = lambda k: SHORT.get(k, DOMAINS[k][1])
PAD = 36
X_RANK, X_NAME, X0, PLOT_W, X_VAL, X_CHIP = PAD + 14, PAD + 46, 290, 390, 776, 808
sx10 = lambda v: X0 + v / 10.0 * PLOT_W


def paging_css(shifts, wrap, HOLD, MOVE):
    """Keyframes that hold each page for HOLD s and slide to the next in MOVE s.
    .pages moves by shifts[j] px; .p{j} is visible while page j is on. After the last page the rows slide
    on to `wrap`, where a copy of the first page is drawn, so the loop restarts without scrolling back."""
    P = len(shifts)
    T = P * (HOLD + MOVE)
    pct = lambda sec: sec / T * 100
    kf = [f"{pct(j * (HOLD + MOVE)):.2f}%,{pct(j * (HOLD + MOVE) + HOLD):.2f}%{{transform:translateY({-sh:.1f}px)}}"
          for j, sh in enumerate(shifts)]
    css = "@keyframes pg{" + "".join(kf) + f"100%{{transform:translateY({-wrap:.1f}px)}}}}"
    css += f".pages{{animation:pg {T:.1f}s ease-in-out infinite}}"
    half = MOVE / 2
    for j in range(P):
        on, off = pct(j * (HOLD + MOVE) - half), pct(j * (HOLD + MOVE) + HOLD + half)
        if j == 0:
            css += (f"@keyframes p0{{0%,{off:.2f}%{{opacity:1}}{off + .01:.2f}%,{pct(T - half):.2f}%{{opacity:0}}"
                    f"{pct(T - half) + .01:.2f}%,100%{{opacity:1}}}}")
        else:
            css += f"@keyframes p{j}{{0%,{on:.2f}%{{opacity:0}}{on + .01:.2f}%,{off:.2f}%{{opacity:1}}{off + .01:.2f}%,100%{{opacity:0}}}}"
        css += f".p{j}{{animation:p{j} {T:.1f}s step-end infinite}}"
    css += "@media (prefers-reduced-motion:reduce){.pages,.pg{animation:none}}"
    return f"<style>{css}</style>"


def page_vis(j):
    # first frame for renderers without animation: page 0 on, the rest off
    return f' class="pg p{j}" style="opacity:{1 if j == 0 else 0}"'


def table_frame(a, TOP, rows, ROW_H, stripes=True):
    cols = ns["TEXT"]["en"]["cols"]
    a(f'<text x="{X_RANK}" y="{TOP - 14}" class="col" text-anchor="middle">{cols[0]}</text>')
    a(f'<text x="{X_NAME}" y="{TOP - 14}" class="col">{cols[1]}</text>')
    a(f'<text x="{X_VAL}" y="{TOP - 14}" class="col" text-anchor="end">{cols[2]}</text>')
    a(f'<text x="{X_CHIP}" y="{TOP - 14}" class="col">{cols[3]}</text>')
    bottom = TOP + rows * ROW_H
    for i in range(rows if stripes else 0):
        if i % 2 == 0:
            a(f'<rect x="{PAD - 8}" y="{TOP + i * ROW_H}" width="{W - 2 * PAD + 16}" height="{ROW_H}" rx="6" fill="{STRIPE}"/>')
    for v in (0, 2, 4, 6, 8, 10):
        a(f'<line x1="{sx10(v):.1f}" y1="{TOP}" x2="{sx10(v):.1f}" y2="{bottom}" stroke="{GRID}"/>')
        a(f'<text x="{sx10(v):.1f}" y="{bottom + 18}" class="tick" text-anchor="middle">{v}×</text>')
    a(f'<line x1="{sx10(1):.1f}" y1="{TOP - 6}" x2="{sx10(1):.1f}" y2="{bottom}" stroke="{ACCENT}" stroke-dasharray="3 3"/>')
    a(f'<text x="{sx10(1) + 5:.1f}" y="{TOP - 14}" class="tick" style="fill:{ACCENT}">1× baseline</text>')
    return bottom


def project_row(a, rank, proj, cy, BAR_H=14):
    name, d, v, label, est, val = proj
    color = DOMAINS[d][0]
    a(f'<text x="{X_RANK}" y="{cy + 4.5:.1f}" class="tick" style="font-size:13px" text-anchor="middle">{rank}</text>')
    a(f'<circle cx="{X_NAME + 5}" cy="{cy:.1f}" r="5" fill="{color}"/>')
    a(f'<text x="{X_NAME + 18}" y="{cy + 5:.1f}" class="name">{esc(name)}</text>')
    if name in COMMUNITY:
        a(people(X0 - 26, cy, MUTED))
    lo, hi = lo_of(v), hi_of(v)
    if hi > lo:
        a(f'<path d="{bar_path(X0, cy - BAR_H / 2, sx10(hi), BAR_H)}" fill="{color}" fill-opacity=".35"/>')
    a(f'<path d="{bar_path(X0, cy - BAR_H / 2, sx10(lo), BAR_H, 0 if hi > lo else 4)}" fill="{color}"/>')
    a(f'<text x="{X_VAL}" y="{cy + 5:.1f}" class="val" text-anchor="end">{"≈" if est else ""}{label}</text>')
    fill, stroke, ink = CHIP[val]
    cw = len(VALID[val]) * 7.4 + 20
    dash = ' stroke-dasharray="3 2"' if val == "explore" else ""
    a(f'<rect x="{X_CHIP}" y="{cy - 11:.1f}" width="{cw:.0f}" height="22" rx="11" fill="{fill}" stroke="{stroke}"{dash}/>')
    a(f'<text x="{X_CHIP + cw / 2:.1f}" y="{cy + 4.5:.1f}" style="font-size:12.5px;font-weight:600;fill:{ink}" text-anchor="middle">{VALID[val]}</text>')


def community_key(a, x, y):
    a(people(x, y - 5, MUTED))
    a(f'<text x="{x + 20}" y="{y}" class="leg">community case</text>')


def rows_desc():
    return "; ".join(f"{i + 1}. {p[0]} ({DOMAINS[p[1]][1]}) {p[3]}, {VALID[p[5]]}"
                     f"{', community case' if p[0] in COMMUNITY else ''}" for i, p in enumerate(PROJECTS))


# ───────────────────────────── 甲: ranked list, 10-row window ─────────────────────────────
def leaderboard_pages(WIN=10, HOLD=4.5, MOVE=0.8):
    ROW_H = 32
    TOP = 186
    tw = lambda label: text_w(label, 13)
    o = []
    a = o.append
    a(f'<text x="{PAD}" y="56" class="title">Speedup over each project\'s own baseline</text>')
    a(f'<text x="{PAD}" y="84" class="sub">{N} projects · {len(DOMS_USED)} research domains · higher is faster</text>')
    x, y = PAD, 122
    for k in DOMS_USED:
        color, en = DOMAINS[k][0], short(k)
        a(f'<rect x="{x:.1f}" y="{y - 11}" width="12" height="12" rx="3" fill="{color}"/>')
        a(f'<text x="{x + 18:.1f}" y="{y}" class="leg">{en}</text>')
        x += 18 + tw(en) + 24
    community_key(a, W - PAD - 128, y)
    bottom = table_frame(a, TOP, WIN, ROW_H)
    P0 = math.ceil(N / WIN)
    offs = sorted({round(i * (N - WIN) / (P0 - 1)) for i in range(P0)}) if P0 > 1 else [0]
    defs = f'<clipPath id="win"><rect x="0" y="{TOP}" width="{W}" height="{WIN * ROW_H}"/></clipPath>'
    defs += paging_css([off * ROW_H for off in offs], N * ROW_H, HOLD, MOVE)
    a('<g clip-path="url(#win)"><g class="pages">')
    for i, proj in enumerate(PROJECTS + PROJECTS[:WIN]):  # the first page again, for the loop
        project_row(a, i % N + 1, proj, TOP + i * ROW_H + ROW_H / 2)
    a('</g></g>')
    yb = bottom + 18
    for j, off in enumerate(offs):
        a(f'<text x="{W - PAD}" y="{yb}" text-anchor="end"{page_vis(j)}>'
          f'<tspan class="leg">{off + 1}–{off + WIN} of {N}</tspan></text>')
        dx = W - PAD - 92 - (len(offs) - 1 - j) * 14
        a(f'<circle cx="{dx}" cy="{yb - 4.5}" r="4" fill="{GRAY_BAR}"/>')
        a(f'<circle cx="{dx}" cy="{yb - 4.5}" r="4" fill="{INK2}"{page_vis(j)}/>')
    H = bottom + 44
    return svg(H, "Speedup over each project's own baseline", rows_desc(), o, defs)


# ───────────────────────────── 乙: one domain per page, tab bar ─────────────────────────────
def domain_pages(HOLD=4.0, MOVE=0.7):
    ROW_H = 34
    doms = sorted(DOMS_USED, key=lambda k: -max(hi_of(p[2]) for p in PROJECTS if p[1] == k))
    K = max(sum(p[1] == k for p in PROJECTS) for k in doms)  # window = the largest domain
    rank = {p[0]: i + 1 for i, p in enumerate(PROJECTS)}
    o = []
    a = o.append
    a(f'<text x="{PAD}" y="56" class="title">Speedup over each project\'s own baseline</text>')
    sub = f"{N} projects · {len(doms)} research domains · # = rank among all {N}"
    a(f'<text x="{PAD}" y="84" class="sub">{sub}</text>')
    community_key(a, W - PAD - 128, 84)
    # tab bar: every domain, the one on the page highlighted
    TY, TH = 104, 32
    widths = [text_w(short(k), 13.5) + 46 for k in doms]
    gap = min(max((W - 2 * PAD - sum(widths)) / (len(doms) - 1), 8), 16)
    x = PAD
    tabs = []
    for j, (k, w) in enumerate(zip(doms, widths)):
        color, en = DOMAINS[k][0], short(k)
        if x > PAD and x + w > W - PAD:  # wrap
            x, TY = PAD, TY + TH + 10
        a(f'<rect x="{x:.1f}" y="{TY}" width="{w:.1f}" height="{TH}" rx="{TH / 2}" fill="{SURFACE}" stroke="{BORDER}"/>')
        a(f'<circle cx="{x + 16:.1f}" cy="{TY + TH / 2}" r="5" fill="{color}"/>')
        a(f'<text x="{x + 28:.1f}" y="{TY + TH / 2 + 5}" class="leg" style="fill:{MUTED}">{en}</text>')
        tabs.append(f'<g{page_vis(j)}><rect x="{x:.1f}" y="{TY}" width="{w:.1f}" height="{TH}" rx="{TH / 2}" fill="{STRIPE}" stroke="{color}" stroke-width="2"/>'
                    f'<circle cx="{x + 16:.1f}" cy="{TY + TH / 2}" r="5" fill="{color}"/>'
                    f'<text x="{x + 28:.1f}" y="{TY + TH / 2 + 5}" class="leg" style="fill:{INK};font-weight:700">{en}</text></g>')
        x += w + gap
    o.extend(tabs)
    TOP = TY + TH + 46
    bottom = table_frame(a, TOP, K, ROW_H, stripes=False)
    defs = f'<clipPath id="win"><rect x="0" y="{TOP}" width="{W}" height="{K * ROW_H}"/></clipPath>'
    defs += paging_css([j * K * ROW_H for j in range(len(doms))], len(doms) * K * ROW_H, HOLD, MOVE)
    a('<g clip-path="url(#win)"><g class="pages">')
    for j, k in enumerate(doms + doms[:1]):  # the first domain again, for the loop
        ps = [p for p in PROJECTS if p[1] == k]
        for i, proj in enumerate(ps):
            y = TOP + (j * K + i) * ROW_H
            if i % 2 == 0:  # stripes travel with the rows, so a short page has no empty stripe
                a(f'<rect x="{PAD - 8}" y="{y}" width="{W - 2 * PAD + 16}" height="{ROW_H}" rx="6" fill="{STRIPE}"/>')
            project_row(a, rank[proj[0]], proj, y + ROW_H / 2)
    a('</g></g>')
    yb = bottom + 18
    for j, k in enumerate(doms):
        n = sum(p[1] == k for p in PROJECTS)
        a(f'<text x="{W - PAD}" y="{yb}" text-anchor="end"{page_vis(j)}><tspan class="leg">{n} projects in {short(k)}</tspan></text>')
    H = bottom + 44
    desc = "; ".join(f"{DOMAINS[k][1]}: " + ", ".join(f"#{rank[p[0]]} {p[0]} {p[3]} {VALID[p[5]]}" for p in PROJECTS if p[1] == k) for k in doms)
    return svg(H, "Speedup over each project's own baseline, by domain", desc, o, defs)


# ───────────────────────────── gallery: one clickable card per repository ─────────────────────────────
# name in PROJECTS → (card title, repository URL, contributor handle or "", one-line workload)
REPOS = {
    "Motus": ("Faster-Motus", "https://github.com/AI4AI-for-Anything/Faster-Motus", "", "RoboTwin 2.0 fine-tuning"),
    "G-STAR": ("G-STAR", "https://github.com/DAGroup-PKU/G-STAR", "", "Text-to-image · merged upstream"),
    "RAE": ("Faster-RAE", "https://github.com/AI4AI-for-Anything/Faster-RAE", "", "Stage-1 decoder + GAN training"),
    "Wan2.2-VSA": ("Faster-Wan22-VSA-MUSA", "https://github.com/JoeyXuquant11/Faster-Wan22-VSA-MUSA", "JoeyXuquant11", "Wan2.2-TI2V-5B + VSA fine-tuning"),
    "SANA-WM": ("Faster-SANA-WM-MUSA", "https://github.com/JoeyXuquant11/Faster-SANA-WM-MUSA", "JoeyXuquant11", "SANA-WM Stage-1 training"),
    "RoboTwin": ("Faster-RoboTwin", "https://github.com/AI4AI-for-Anything/Faster-RoboTwin", "", "π0.5 policy evaluation"),
    "PIDG (module)": ("PIDG", "https://github.com/HaoqinHong/Physics-Informed-Deformable-Gaussian-Splatting-ResearchBoost", "HaoqinHong", "Optical-flow module group"),
    "FastWAM": ("Faster-FastWAM", "https://github.com/AI4AI-for-Anything/Faster-FastWAM", "", "FastWAM-LIBERO training"),
    "RF-DETR-Seg": ("Faster-RF-DETR-Seg", "https://github.com/moonight3547/Faster-RF-DETR-Seg-RBA", "moonight3547", "Instance-mask training on COCO"),
    "CoTracker3": ("Faster-CoTracker3", "https://github.com/moonight3547/Faster-CoTracker3-RBA", "moonight3547", "Point-tracking training on Kubric"),
    "LLaVA-OneVision-2": ("LLaVA-OneVision-2", "https://github.com/EvolvingLMMs-Lab/LLaVA-OneVision-2#training-acceleration", "GONGSHUKAI", "4B SFT · merged upstream"),
    "OpenWAM": ("OpenWAM", "https://github.com/OpenWAM-Official/OpenWAM#training-acceleration", "GONGSHUKAI", "OpenWAM-α SFT · merged upstream"),
    "MetaQuery": ("Faster-MetaQuery", "https://github.com/RuiyangSi/Faster-MetaQuery", "RuiyangSi", "Text-to-image pretraining"),
    "LLaVA": ("Faster-LLaVA", "https://github.com/AI4AI-for-Anything/Faster-LLaVA", "", "LLaVA-1.5-7B stage-2 fine-tuning"),
    "ProteinMPNN": ("Faster-ProteinMPNN", "https://github.com/micky-li-hd/Faster-ProteinMPNN", "micky-li-hd", "ProteinMPNN training"),
    "VGGT": ("Faster-VGGT", "https://github.com/SuperFCR/Faster-VGGT", "SuperFCR", "VGGT-1B fine-tuning"),
    "YOCO": ("Faster-YOCO", "https://github.com/AI4AI-for-Anything/Faster-YOCO", "", "YOCO-3B pretraining"),
    "Self-Forcing": ("Faster-SelfForcing", "https://github.com/AI4AI-for-Anything/Faster-SelfForcing", "", "Self-Forcing video DMD training"),
    "R3": ("Faster-R3", "https://github.com/AI4AI-for-Anything/Faster-R3", "", "BAGEL 7B-MoT Tree-RL"),
    "MiniMax-H3": ("Faster-MiniMax-H3", "https://github.com/2018cx/Faster-MiniMax-H3", "2018cx", "MiniMax-H3 LoRA fine-tuning"),
    "BAGEL": ("Faster-BAGEL", "https://github.com/AI4AI-for-Anything/Faster-BAGEL", "", "BAGEL 7B-MoT SFT"),
    "DMD2": ("Faster-DMD", "https://github.com/AI4AI-for-Anything/Faster-DMD", "", "One-step SD1.5 distillation"),
    "State": ("Faster-State", "https://github.com/YHDGD5/Faster-State", "YHDGD5", "State training on Tahoe-100M"),
    "LLM2Vec": ("Faster-LLM2Vec", "https://github.com/AI4AI-for-Anything/Faster-LLM2Vec", "Bool1020", "Mistral-7B LoRA · MNTP / SimCSE"),
    "JiT": ("Faster-JiT", "https://github.com/AI4AI-for-Anything/Faster-JiT", "", "JiT-B/16 ImageNet 256 training"),
    "Protenix": ("Faster-Protenix", "https://github.com/micky-li-hd/Faster-Protenix", "micky-li-hd", "Protenix 2.0 training"),
    "nnU-Net": ("Faster-nnUNet", "https://github.com/cai114514/Faster-nnUNet", "cai114514", "3D medical segmentation training"),
    "SuperMimic": ("Faster-SuperMimic", "https://github.com/hwbhwbhwb/Faster-SuperMimic", "hwbhwbhwb", "World-model + BPTT training"),
    "FermiNet": ("Faster-FermiNet", "https://github.com/sen-ye/faster-ferminet", "sen-ye", "All-electron training · KFAC"),
    "NanoChat": ("Faster-NanoChat", "https://github.com/AI4AI-for-Anything/Faster-NanoChat", "Bool1020", "NanoChat D24 FP8 training"),
    "3DGS": ("Original 3DGS", "https://github.com/HaoqinHong/Physics-Informed-Deformable-Gaussian-Splatting-ResearchBoost", "HaoqinHong", "Mip-NeRF360 full pipelines"),
}
assert set(REPOS) == {p[0] for p in PROJECTS}, "REPOS must cover exactly PROJECTS"
slug = lambda name: re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
CW, CH = 400, 184  # card viewBox; shown three to a row in the README (width="32.5%")


def card(proj):
    name, dom, _sp, label, est, valid = proj
    title, url, handle, work = REPOS[name]
    color, short_dom = DOMAINS[dom][0], short(dom)
    P = 24
    css = (f"text{{font-family:{FONT}}}.d{{font-size:18px;font-weight:600;fill:{MUTED}}}"
           f".h{{font-size:17px;fill:{MUTED}}}.t{{font-weight:700;fill:{INK}}}.w{{font-size:18.5px;fill:{INK2}}}"
           f".s{{font-size:31px;font-weight:800;fill:{INK};font-variant-numeric:tabular-nums}}"
           f".c{{font-size:16px;font-weight:600}}.a{{font-size:20px;fill:{MUTED}}}")
    o = [f'<rect x="1" y="1" width="{CW - 2}" height="{CH - 2}" rx="16" fill="{SURFACE}" stroke="{BORDER}" stroke-width="2"/>']
    a = o.append
    # domain, and the contributor for community cases
    a(f'<circle cx="{P + 6}" cy="33" r="6" fill="{color}"/>')
    a(f'<text x="{P + 20}" y="39" class="d">{esc(short_dom)}</text>')
    if handle:
        # people icon at the right edge, handle to its left, so no text measuring is needed
        a(f'<g transform="translate({CW - P - 19} 33) scale(1.4)">{people(0, 0, MUTED)}</g>')
        a(f'<text x="{CW - P - 26}" y="39" class="h" text-anchor="end">@{esc(handle)}</text>')
    # title (shrunk to fit), with an arrow that says the card opens the repository
    room = CW - 2 * P - 30
    tsize = min(28.0, room / max(text_w(title, 1.0) * 1.08, 1e-6))
    a(f'<text x="{P}" y="82" class="t" style="font-size:{tsize:.1f}px">{esc(title)}</text>')
    a(f'<text x="{CW - P}" y="80" class="a" text-anchor="end">↗</text>')
    a(f'<text x="{P}" y="112" class="w">{esc(work)}</text>')
    # speedup and how it was validated
    a(f'<text x="{P}" y="{CH - 26}" class="s">{"≈" if est else ""}{label}</text>')
    bg, line, fg = CHIP[valid]
    cw = text_w(VALID[valid], 16) * 1.04 + 26
    a(f'<rect x="{CW - P - cw:.1f}" y="{CH - 52}" width="{cw:.1f}" height="30" rx="15" fill="{bg}" stroke="{line}" stroke-width="1.5"/>')
    a(f'<text x="{CW - P - cw / 2:.1f}" y="{CH - 31.5}" class="c" fill="{fg}" text-anchor="middle">{VALID[valid]}</text>')
    alt = f"{title}: {'≈' if est else ''}{label} on {work}, {VALID[valid].lower()} validation"
    return "\n".join([
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}" role="img" aria-label="{esc(alt)}">',
        f'<defs><style>{css}</style></defs>', *o, '</svg>', '']), url, alt


def gallery_block(prefix="", SHOW=9):
    """README snippet: the first SHOW cards by speedup, then the rest behind one click."""
    cards = []
    for p in PROJECTS:  # PROJECTS is already sorted by speedup
        _s, url, alt = card(p)
        cards.append(f'<a href="{url}"><img src="{prefix}proposals/figures/gallery/{slug(p[0])}.svg" width="32.5%" alt="{esc(alt)}"></a>')
    rest = len(cards) - SHOW
    return ('<p align="center">\n' + "\n".join(cards[:SHOW]) + "\n</p>\n\n"
            f"<details>\n<summary><strong>{rest} more repositories</strong> · {len(cards)} in all, by speedup</summary>\n\n"
            '<p align="center">\n' + "\n".join(cards[SHOW:]) + "\n</p>\n\n</details>")


OUT = {
    "leaderboard-pages.svg": leaderboard_pages,
    "domain-pages.svg": domain_pages,
}
if __name__ == "__main__":
    (HERE / "figures").mkdir(exist_ok=True)
    for f, fn in OUT.items():
        s = fn()
        (HERE / "figures" / f).write_text(s, encoding="utf-8")
        print(f, re.search(r'height="(\d+)"', s).group(1), "px tall")
    gdir = HERE / "figures" / "gallery"
    gdir.mkdir(exist_ok=True)
    for old in gdir.glob("*.svg"):
        old.unlink()
    for p in PROJECTS:
        (gdir / f"{slug(p[0])}.svg").write_text(card(p)[0], encoding="utf-8")
    print(len(PROJECTS), "gallery cards")
