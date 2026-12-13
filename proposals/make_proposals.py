"""Draw the candidate replacements for docs/figures/results-overview.svg (README › Results).

growth.svg: projects, domains and hardware platforms over time, in one chart.
leaderboard-pages.svg: the ranked list in a fixed 10-row window that pages through every project.
domain-pages.svg: one domain per page in a fixed K-row window, with a tab bar showing which domain is on.
Both pagers are CSS animations, so they play in a GitHub README; the full list stays behind a <details>.
Project data comes from docs/figures/make_results_overview.py (PROJECTS, DOMAINS, COMMUNITY);
this file adds only the date each project entered the README and the hardware platforms.

    python3 proposals/make_proposals.py
"""
import datetime as dt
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

D = dt.date
# Date each project first appeared in README.md (git log -S on its link); the first four shipped with the release.
ADDED = {
    "RAE": D(2026, 10, 19), "LLaVA": D(2026, 10, 19), "Self-Forcing": D(2026, 10, 19), "DMD2": D(2026, 10, 19),
    "Motus": D(2026, 10, 26), "RoboTwin": D(2026, 10, 26), "FastWAM": D(2026, 10, 26), "YOCO": D(2026, 10, 26),
    "R3": D(2026, 10, 26), "BAGEL": D(2026, 10, 26), "JiT": D(2026, 10, 26), "NanoChat": D(2026, 10, 26),
    "LLM2Vec": D(2026, 10, 29), "MiniMax-H3": D(2026, 10, 30), "ProteinMPNN": D(2026, 11, 1),
    "OpenWAM": D(2026, 11, 5), "FermiNet": D(2026, 11, 6), "PIDG (module)": D(2026, 11, 7),
    "3DGS": D(2026, 11, 7), "Protenix": D(2026, 11, 7), "LLaVA-OneVision-2": D(2026, 11, 9),
    "Wan2.2-VSA": D(2026, 11, 24), "SANA-WM": D(2026, 11, 24), "VGGT": D(2026, 11, 24),
    "G-STAR": D(2026, 11, 25), "SuperMimic": D(2026, 11, 25), "State": D(2026, 11, 26),
    "MetaQuery": D(2026, 11, 29), "RF-DETR-Seg": D(2026, 11, 30), "CoTracker3": D(2026, 11, 30),
    "nnU-Net": D(2026, 12, 2),
}
# Hardware platforms with a published case, and the date of the first one (Ascend lives on the ascend branch).
PLATFORMS = [("NVIDIA GPU", D(2026, 10, 19)), ("Moore Threads GPU", D(2026, 11, 24)), ("Huawei Ascend NPU", D(2026, 11, 30))]

assert set(ADDED) == {p[0] for p in PROJECTS}, "ADDED must cover exactly PROJECTS"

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


# Stacking order of the domain bands, bottom to top: adjacent pairs pass the dataviz palette validator
# (CVD and normal-vision separation). A new domain goes on top; re-run the validator on the new order.
STACK = ["mllm", "img", "llm", "vid", "emb", "sci", "3d", "cv"]


# ───────────────────────────── growth: projects + domains + platforms ─────────────────────────────
def growth():
    PAD = 36
    X0, X1 = 64, W - PAD - 176
    d0, d1 = min(ADDED.values()), max(ADDED.values()) + dt.timedelta(days=2)
    span = (d1 - d0).days
    sx = lambda d: X0 + (d - d0).days / span * (X1 - X0)
    CT, CB = 214, 494
    ymax = math.ceil((N + 6) / 10) * 10
    sy = lambda v: CB - v / ymax * (CB - CT)
    days = [d0 + dt.timedelta(days=i) for i in range(span + 1)]
    doms = [k for k in STACK if k in DOMS_USED] + [k for k in DOMS_USED if k not in STACK]
    first = {k: min(ADDED[p[0]] for p in PROJECTS if p[1] == k) for k in doms}
    cnt = {k: [sum(1 for p in PROJECTS if p[1] == k and ADDED[p[0]] <= d) for d in days] for k in doms}
    H = CB + 56
    o = []
    a = o.append
    a(f'<text x="{PAD}" y="56" class="title">{N} projects · {len(doms)} research domains · {len(PLATFORMS)} hardware platforms</text>')
    a(f'<text x="{PAD}" y="84" class="sub">Growth since the open-source release on {d0:%b %-d} · as of {max(ADDED.values()):%b %-d, %Y}</text>')
    # how to read it
    kx, ky = PAD, 122
    a(f'<rect x="{kx}" y="{ky - 12}" width="14" height="14" rx="2" fill="{INK2}"/>')
    a(f'<text x="{kx + 22}" y="{ky}" class="leg">height = number of projects</text>')
    kx += 22 + text_w("height = number of projects", 13) + 30
    for j, k in enumerate(("mllm", "img", "llm")):
        a(f'<rect x="{kx}" y="{ky - 12 + j * 5}" width="14" height="4" fill="{DOMAINS[k][0]}"/>')
    a(f'<text x="{kx + 22}" y="{ky}" class="leg">one band per research domain, starting at its first project</text>')
    kx += 22 + text_w("one band per research domain, starting at its first project", 13) + 30
    a(f'<path d="M{kx + 2} {ky - 13}V{ky + 2}M{kx + 2} {ky - 13}L{kx + 13} {ky - 9}L{kx + 2} {ky - 5}Z" fill="{INK}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
    a(f'<text x="{kx + 22}" y="{ky}" class="leg">new hardware platform</text>')
    # grid
    for v in range(0, ymax + 1, 10):
        a(f'<line x1="{X0}" y1="{sy(v):.1f}" x2="{X1}" y2="{sy(v):.1f}" stroke="{GRID}"/>')
        a(f'<text x="{X0 - 10}" y="{sy(v) + 4:.1f}" class="tick" text-anchor="end">{v}</text>')
    # bands
    lower = [0] * len(days)
    ends = []
    for k in doms:
        upper = [l + c for l, c in zip(lower, cnt[k])]
        pts_u, pts_l = [], []
        for i, d in enumerate(days):
            x = sx(d)
            if i:
                pts_u.append((x, upper[i - 1]))
                pts_l.append((x, lower[i - 1]))
            pts_u.append((x, upper[i]))
            pts_l.append((x, lower[i]))
        pts_u.append((X1, upper[-1]))
        pts_l.append((X1, lower[-1]))
        path = "M" + " L".join(f"{x:.1f} {sy(v):.1f}" for x, v in pts_u) + " L" + " L".join(f"{x:.1f} {sy(v):.1f}" for x, v in reversed(pts_l)) + "Z"
        a(f'<path d="{path}" fill="{DOMAINS[k][0]}" stroke="{SURFACE}" stroke-width="1.5" stroke-linejoin="round"/>')
        ends.append([k, (sy(upper[-1]) + sy(lower[-1])) / 2])
        lower = upper
    a(f'<line x1="{X0}" y1="{CB}" x2="{X1}" y2="{CB}" stroke="{MUTED}"/>')
    # a marker where each domain starts
    lower = [0] * len(days)
    for k in doms:
        i = days.index(first[k])
        base = lower[i]
        a(f'<circle cx="{sx(first[k]):.1f}" cy="{sy(base + cnt[k][i] / 2):.1f}" r="5" fill="{DOMAINS[k][0]}" stroke="{SURFACE}" stroke-width="2"/>')
        lower = [l + c for l, c in zip(lower, cnt[k])]
    # right-hand labels, pushed apart where bands are thin
    GAP = 18
    ends.sort(key=lambda e: e[1])
    for j in range(1, len(ends)):
        ends[j][1] = max(ends[j][1], ends[j - 1][1] + GAP)
    over = ends[-1][1] - (CB - 6)
    if over > 0:
        for e in ends:
            e[1] -= over
        for j in range(len(ends) - 2, -1, -1):
            ends[j][1] = min(ends[j][1], ends[j + 1][1] - GAP)
    total = {k: cnt[k][-1] for k in doms}
    for k, y in ends:
        a(f'<text x="{X1 + 12}" y="{y + 5:.1f}"><tspan class="labb">{total[k]}</tspan><tspan class="lab" dx="7">{DOMAINS[k][1]}</tspan></text>')
    # hardware platforms: a pennant on a dashed line at the first project on each
    labs = []
    xs = [sx(d) for _lab, d in PLATFORMS]
    for j, (lab, d) in enumerate(PLATFORMS):
        x = xs[j]
        a(f'<line x1="{x:.1f}" y1="{CT - 30}" x2="{x:.1f}" y2="{CB}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="3 3"/>')
        a(f'<path d="M{x:.1f} {CT - 40}L{x + 12:.1f} {CT - 35}L{x:.1f} {CT - 30}Z" fill="{INK}"/>')
        # label to the right of its line, unless that runs into the next platform or off the card
        right = x + 16 + text_w(lab, 14) < min(W - PAD, xs[j + 1] - 8 if j + 1 < len(xs) else W)
        tx = x + 16 if right else x - 6
        labs.append(f'<text x="{tx:.1f}" y="{CT - 30}" class="labb" text-anchor="{"start" if right else "end"}">{lab}</text>')
    o.extend(labs)
    ticks = [d0] + [d for d in days if d.day in (1, 15) and (d - d0).days > 4]
    for d in ticks:
        a(f'<line x1="{sx(d):.1f}" y1="{CB}" x2="{sx(d):.1f}" y2="{CB + 5}" stroke="{MUTED}"/>')
        a(f'<text x="{sx(d):.1f}" y="{CB + 21}" class="tick" text-anchor="middle">{d:%b %-d}</text>')
    desc = (f"{N} projects as of {max(ADDED.values()):%b %-d}, stacked by domain: "
            + ", ".join(f"{DOMAINS[k][1]} {total[k]} (first {first[k]:%b %-d})" for k in doms)
            + ". Hardware platforms: " + ", ".join(f"{lab} from {d:%b %-d}" for lab, d in PLATFORMS))
    return svg(H, f"{N} projects, {len(doms)} research domains, {len(PLATFORMS)} hardware platforms", desc, o)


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


OUT = {
    "growth.svg": growth,
    "leaderboard-pages.svg": leaderboard_pages,
    "domain-pages.svg": domain_pages,
}
if __name__ == "__main__":
    (HERE / "figures").mkdir(exist_ok=True)
    for f, fn in OUT.items():
        s = fn()
        (HERE / "figures" / f).write_text(s, encoding="utf-8")
        print(f, re.search(r'height="(\d+)"', s).group(1), "px tall")
