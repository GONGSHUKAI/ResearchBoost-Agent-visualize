"""Draw the candidate replacements for docs/figures/results-overview.svg (README › Results).

growth.svg: projects, domains and hardware platforms over time, in one chart.
leaderboard-pages.svg / leaderboard-top10.svg: the ranked list in a fixed 10-row window
(paging by itself, or the top 10 with the full list behind a <details>).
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
    H = CB + 92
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
    a(f'<text x="{PAD}" y="{H - 22}" class="foot">A project counts from the day it was listed in the README. Huawei Ascend: on the ascend branch, not among the {N} projects.</text>')
    desc = (f"{N} projects as of {max(ADDED.values()):%b %-d}, stacked by domain: "
            + ", ".join(f"{DOMAINS[k][1]} {total[k]} (first {first[k]:%b %-d})" for k in doms)
            + ". Hardware platforms: " + ", ".join(f"{lab} from {d:%b %-d}" for lab, d in PLATFORMS))
    return svg(H, f"{N} projects, {len(doms)} research domains, {len(PLATFORMS)} hardware platforms", desc, o)


# ───────────────────────────── leaderboard in a fixed 10-row window ─────────────────────────────
def leaderboard(animated, WIN=10, HOLD=4.5, MOVE=0.8):
    t = ns["TEXT"]["en"]
    n = N
    PAD, TOP, ROW_H, BAR_H = 36, 172, 32, 14
    X_RANK, X_NAME, X0, PLOT_W, X_VAL, X_CHIP = PAD + 14, PAD + 46, 290, 390, 776, 808
    sx = lambda v: X0 + v / 10.0 * PLOT_W
    tw = lambda label: sum(13.5 if ord(ch) > 0x2E80 else 7.1 for ch in label)
    legend, x, legend_y = [], PAD, 106
    for color, en, _zh in DOMAINS.values():
        width = 18 + tw(en) + 24
        if x > PAD and x + width > W - PAD:
            x, legend_y = PAD, legend_y + 24
        legend.append((x, legend_y, color, en))
        x += width
    if x + 30 + tw(t["community"]) > W - PAD:
        x, legend_y = PAD, legend_y + 24
    cx_, cy_ = x, legend_y
    TOP += legend_y - 106
    bottom = TOP + WIN * ROW_H
    H = bottom + 96
    # pages evenly spaced from the top to the bottom of the list (they overlap by a few rows)
    P0 = math.ceil(n / WIN)
    offs = sorted({round(i * (n - WIN) / (P0 - 1)) for i in range(P0)}) if P0 > 1 else [0]
    P = len(offs)
    T = P * (HOLD + MOVE)
    defs = "".join(hatch(f"h-{k}", c) for k, (c, *_r) in DOMAINS.items())
    defs += f'<clipPath id="win"><rect x="0" y="{TOP}" width="{W}" height="{WIN * ROW_H}"/></clipPath>'
    css = ""
    if animated:
        # one keyframe list moves the rows; one per page switches the page label and its dot
        kf = []
        for j, off in enumerate(offs):
            t0 = j * (HOLD + MOVE) / T * 100
            t1 = (j * (HOLD + MOVE) + HOLD) / T * 100
            kf.append(f"{t0:.2f}%,{t1:.2f}%{{transform:translateY({-off * ROW_H}px)}}")
        kf.append(f"100%{{transform:translateY(0px)}}")
        css += "@keyframes pg{" + "".join(kf) + "}"
        css += f".pages{{animation:pg {T:.1f}s ease-in-out infinite}}"
        for j in range(P):
            t0 = j * (HOLD + MOVE) / T * 100
            t1 = (j * (HOLD + MOVE) + HOLD + MOVE / 2) / T * 100
            t0b = max(t0 - MOVE / 2 / T * 100, 0)
            if j == 0:
                css += f"@keyframes p{j}{{0%,{t1:.2f}%{{opacity:1}}{t1 + .01:.2f}%,{100 - MOVE / 2 / T * 100:.2f}%{{opacity:0}}{100 - MOVE / 2 / T * 100 + .01:.2f}%,100%{{opacity:1}}}}"
            else:
                css += f"@keyframes p{j}{{0%,{t0b:.2f}%{{opacity:0}}{t0b + .01:.2f}%,{t1:.2f}%{{opacity:1}}{t1 + .01:.2f}%,100%{{opacity:0}}}}"
            css += f".p{j}{{animation:p{j} {T:.1f}s step-end infinite}}"
        css += "@media (prefers-reduced-motion:reduce){.pages,.pg{animation:none}}"
        defs += f"<style>{css}</style>"
    desc = "; ".join(f"{i + 1}. {p[0]} ({DOMAINS[p[1]][1]}) {p[3]}{' est.' if p[4] else ''}, {t['valid'][p[5]]}"
                     f"{', community case' if p[0] in COMMUNITY else ''}" for i, p in enumerate(PROJECTS))
    o = []
    a = o.append
    a(f'<text x="{PAD}" y="56" class="title">{t["title"]}</text>')
    sub = (f"{n} projects · {len(DOMS_USED)} research domains · higher is faster · "
           + ("the list pages through every project" if animated else f"top {WIN} shown"))
    a(f'<text x="{PAD}" y="84" class="sub">{sub}</text>')
    for x, y, color, label in legend:
        a(f'<rect x="{x:.1f}" y="{y}" width="12" height="12" rx="3" fill="{color}"/>')
        a(f'<text x="{x + 18:.1f}" y="{y + 11}" class="leg">{label}</text>')
    if cx_ > PAD:
        a(f'<line x1="{cx_ - 6:.1f}" y1="{cy_ - 2}" x2="{cx_ - 6:.1f}" y2="{cy_ + 14}" stroke="{GRAY_BAR}"/>')
    a(people(cx_ + 10, cy_ + 6, MUTED))
    a(f'<text x="{cx_ + 30:.1f}" y="{cy_ + 11}" class="leg">{t["community"]}</text>')
    cols = t["cols"]
    a(f'<text x="{X_RANK}" y="{TOP - 14}" class="col" text-anchor="middle">{cols[0]}</text>')
    a(f'<text x="{X_NAME}" y="{TOP - 14}" class="col">{cols[1]}</text>')
    a(f'<text x="{X_VAL}" y="{TOP - 14}" class="col" text-anchor="end">{cols[2]}</text>')
    a(f'<text x="{X_CHIP}" y="{TOP - 14}" class="col">{cols[3]}</text>')
    for i in range(WIN):
        if i % 2 == 0:
            a(f'<rect x="{PAD - 8}" y="{TOP + i * ROW_H}" width="{W - 2 * PAD + 16}" height="{ROW_H}" rx="6" fill="{STRIPE}"/>')
    for v in (0, 2, 4, 6, 8, 10):
        a(f'<line x1="{sx(v):.1f}" y1="{TOP}" x2="{sx(v):.1f}" y2="{bottom}" stroke="{GRID}"/>')
        a(f'<text x="{sx(v):.1f}" y="{bottom + 18}" class="tick" text-anchor="middle">{v}×</text>')
    a(f'<line x1="{sx(1):.1f}" y1="{TOP - 6}" x2="{sx(1):.1f}" y2="{bottom}" stroke="{ACCENT}" stroke-dasharray="3 3"/>')
    a(f'<text x="{sx(1) + 5:.1f}" y="{TOP - 14}" class="tick" style="fill:{ACCENT}">{t["baseline"]}</text>')
    chip_style = {"bitwise": ("#FBEAEA", "#E7C2C2", ACCENT), "stat": ("#F3F0F0", "#E4DCDC", INK2),
                  "task": ("#EEF4FA", "#D3E2F0", "#2F5F8A"), "explore": ("#FFFFFF", "#D9CFCF", MUTED),
                  "manual": ("#F8F1EA", "#E6D5C3", "#7A5634")}
    a('<g clip-path="url(#win)"><g class="pages">')
    rows = PROJECTS if animated else PROJECTS[:WIN]
    for i, (name, d, v, label, est, val) in enumerate(rows):
        cy = TOP + i * ROW_H + ROW_H / 2
        color = DOMAINS[d][0]
        a(f'<text x="{X_RANK}" y="{cy + 4.5:.1f}" class="tick" style="font-size:13px" text-anchor="middle">{i + 1}</text>')
        a(f'<circle cx="{X_NAME + 5}" cy="{cy:.1f}" r="5" fill="{color}"/>')
        a(f'<text x="{X_NAME + 18}" y="{cy + 5:.1f}" class="name">{name}</text>')
        if name in COMMUNITY:
            a(people(X0 - 26, cy, MUTED))
        lo, hi = lo_of(v), hi_of(v)
        if hi > lo:
            a(f'<path d="{bar_path(X0, cy - BAR_H / 2, sx(hi), BAR_H)}" fill="{color}" fill-opacity=".35"/>')
        a(f'<path d="{bar_path(X0, cy - BAR_H / 2, sx(lo), BAR_H, 0 if hi > lo else 4)}" fill="{"url(#h-" + d + ")" if est else color}"/>')
        a(f'<text x="{X_VAL}" y="{cy + 5:.1f}" class="val" text-anchor="end">{label}{"*" if est else ""}</text>')
        fill, stroke, ink = chip_style[val]
        chip = t["valid"][val]
        cw = len(chip) * 7.4 + 20
        dash = ' stroke-dasharray="3 2"' if val == "explore" else ""
        a(f'<rect x="{X_CHIP}" y="{cy - 11:.1f}" width="{cw:.0f}" height="22" rx="11" fill="{fill}" stroke="{stroke}"{dash}/>')
        a(f'<text x="{X_CHIP + cw / 2:.1f}" y="{cy + 4.5:.1f}" style="font-size:12.5px;font-weight:600;fill:{ink}" text-anchor="middle">{chip}</text>')
    a('</g></g>')
    # page indicator (animated) or what is not shown (static)
    yb = bottom + 18
    if animated:
        for j, off in enumerate(offs):
            vis = ' style="opacity:1"' if j == 0 else ' style="opacity:0"'
            a(f'<text x="{W - PAD}" y="{yb}" class="leg pg p{j}" text-anchor="end"{vis}>{off + 1}–{off + WIN} of {n}</text>')
        for j in range(P):
            dx = W - PAD - 92 - (P - 1 - j) * 14
            a(f'<circle cx="{dx}" cy="{yb - 4.5}" r="4" fill="{GRAY_BAR}"/>')
            a(f'<circle cx="{dx}" cy="{yb - 4.5}" r="4" fill="{INK2}" class="pg p{j}"{" style=" + chr(34) + "opacity:" + ("1" if j == 0 else "0") + chr(34)}/>')
    else:
        a(f'<text x="{W - PAD}" y="{yb}" class="leg" text-anchor="end">+ {n - WIN} more · all {n} below</text>')
    a(f'<text x="{PAD}" y="{H - 42}" class="foot">* {t["foot"]}</text>')
    a(f'<text x="{PAD}" y="{H - 22}" class="foot">{t["scope_foot"]}</text>')
    return svg(H, t["title"], desc, o, defs)


OUT = {
    "growth.svg": growth,
    "leaderboard-pages.svg": lambda: leaderboard(True),
    "leaderboard-top10.svg": lambda: leaderboard(False),
}
if __name__ == "__main__":
    (HERE / "figures").mkdir(exist_ok=True)
    for f, fn in OUT.items():
        s = fn()
        (HERE / "figures" / f).write_text(s, encoding="utf-8")
        print(f, re.search(r'height="(\d+)"', s).group(1), "px tall")
