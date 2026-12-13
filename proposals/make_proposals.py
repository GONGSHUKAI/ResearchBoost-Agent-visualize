"""Draw the candidate replacements for docs/figures/results-overview.svg (README › Results).

Each figure stays the same size when a case is added; only a new domain adds a row.
Project data comes from docs/figures/make_results_overview.py (PROJECTS, DOMAINS, COMMUNITY);
this file adds only what the proposals need on top: the date each project entered the README,
its workload type, and the hardware platforms.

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
# What kind of run was made faster (from the Workload column of the README tables).
STAGES = ("Training", "Fine-tuning", "RL & distillation", "Inference & eval")
STAGE = {
    "Motus": 1, "G-STAR": 3, "RAE": 0, "Wan2.2-VSA": 1, "SANA-WM": 0, "RoboTwin": 3, "PIDG (module)": 0,
    "FastWAM": 0, "RF-DETR-Seg": 0, "CoTracker3": 0, "LLaVA-OneVision-2": 1, "OpenWAM": 1, "MetaQuery": 0,
    "LLaVA": 1, "ProteinMPNN": 0, "VGGT": 1, "YOCO": 0, "Self-Forcing": 2, "R3": 2, "MiniMax-H3": 1,
    "BAGEL": 1, "DMD2": 2, "State": 0, "LLM2Vec": 1, "JiT": 0, "Protenix": 0, "nnU-Net": 0,
    "SuperMimic": 0, "FermiNet": 0, "NanoChat": 0, "3DGS": 0,
}
# Hardware platforms with a published case, and the date of the first one (Ascend lives on the ascend branch).
PLATFORMS = [("NVIDIA GPU", D(2026, 10, 19)), ("Moore Threads GPU", D(2026, 11, 24)), ("Huawei Ascend NPU", D(2026, 11, 30))]

assert set(ADDED) == set(STAGE) == {p[0] for p in PROJECTS}, "ADDED/STAGE must cover exactly PROJECTS"
CONTRIBUTORS = sorted(set(re.findall(r"by \[@([^\]]+)\]", (ROOT / "README.md").read_text(encoding="utf-8"))))

N = len(PROJECTS)
DOMS_USED = [k for k in DOMAINS if any(p[1] == k for p in PROJECTS)]
hi_of = lambda v: v[1] if isinstance(v, tuple) else v
lo_of = lambda v: v[0] if isinstance(v, tuple) else v
MAX = max(PROJECTS, key=lambda p: hi_of(p[2]))
fmt_x = lambda v: f"{v:.2f}".rstrip("0").rstrip(".") + "×" if v < 10 else f"{v:.0f}×"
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


def kpis(a, y, items):
    # a row of big numbers; items = [(value, label)]
    PAD = 36
    cw = (W - 2 * PAD) / len(items)
    for i, (v, lab) in enumerate(items):
        x = PAD + i * cw
        if i:
            a(f'<line x1="{x - 14:.1f}" y1="{y - 30}" x2="{x - 14:.1f}" y2="{y + 20}" stroke="{BORDER}"/>')
        a(f'<text x="{x:.1f}" y="{y}" class="kpi">{v}</text>')
        a(f'<text x="{x:.1f}" y="{y + 22}" class="kpil">{lab}</text>')


def ring_or_dot(cx, cy, r, color, community, est=False, dom=""):
    if community:
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 1.2:.1f}" fill="{SURFACE}" stroke="{color}" stroke-width="2.4"/>'
    fill = f"url(#h-{dom})" if est else color
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{SURFACE}" stroke-width="2"/>'


def legend_marks(a, x, y, items):
    # items: (kind, label) with kind in dot/ring/range
    for kind, label in items:
        if kind == "dot":
            a(f'<circle cx="{x + 7}" cy="{y - 4.5}" r="6.5" fill="{INK2}"/>')
        elif kind == "ring":
            a(f'<circle cx="{x + 7}" cy="{y - 4.5}" r="5.3" fill="{SURFACE}" stroke="{INK2}" stroke-width="2.4"/>')
        elif kind == "range":
            a(f'<line x1="{x + 6}" y1="{y - 4.5}" x2="{x + 30}" y2="{y - 4.5}" stroke="{INK2}" stroke-width="3"/>')
            a(f'<circle cx="{x + 6}" cy="{y - 4.5}" r="6" fill="{INK2}"/><circle cx="{x + 30}" cy="{y - 4.5}" r="6" fill="{INK2}"/>')
            x += 24
        a(f'<text x="{x + 20}" y="{y}" class="leg">{label}</text>')
        x += 20 + text_w(label, 13) + 26


# ───────────────────────────── A · growth ─────────────────────────────
def proposal_growth():
    PAD = 36
    X0, X1 = 76, W - PAD - 176
    d0, d1 = min(ADDED.values()), max(ADDED.values()) + dt.timedelta(days=2)
    span = (d1 - d0).days
    sx = lambda d: X0 + (d - d0).days / span * (X1 - X0)
    CT, CB = 236, 446
    ymax = math.ceil((N + 3) / 10) * 10
    sy = lambda v: CB - v / ymax * (CB - CT)
    days = [d0 + dt.timedelta(days=i) for i in range(span + 1)]
    core = [sum(1 for p in PROJECTS if p[0] not in COMMUNITY and ADDED[p[0]] <= d) for d in days]
    comm = [sum(1 for p in PROJECTS if p[0] in COMMUNITY and ADDED[p[0]] <= d) for d in days]

    def step(vals, base=None):
        pts = []
        for i, d in enumerate(days):
            x = sx(d)
            if i:
                pts.append((x, vals[i - 1]))
            pts.append((x, vals[i]))
        top = " ".join(f"L{x:.1f} {sy(v):.1f}" for x, v in pts)
        if base is None:
            return f"M{X0:.1f} {sy(0):.1f}{top[0:0]} " + top + f" L{X1:.1f} {sy(vals[-1]):.1f} L{X1:.1f} {sy(0):.1f}Z"
        return None

    dom_first = {k: min(ADDED[p[0]] for p in PROJECTS if p[1] == k) for k in DOMS_USED}
    doms = sorted(DOMS_USED, key=lambda k: (dom_first[k], list(DOMAINS).index(k)))
    RH = 19
    DT = CB + 82  # first domain row
    PT = DT + len(doms) * RH + 40  # first platform row
    H = PT + len(PLATFORMS) * RH + 46
    o = []
    a = o.append
    a(f'<text x="{PAD}" y="56" class="title">{N} projects and counting</text>')
    a(f'<text x="{PAD}" y="84" class="sub">Cases listed in ResearchBoost-Agent since the open-source release · as of {max(ADDED.values()):%b %-d, %Y}</text>')
    kpis(a, 150, [(N, "projects"), (len(DOMS_USED), "research domains"), (len(COMMUNITY), "community cases"),
                  (len(CONTRIBUTORS), "contributors"), (len(PLATFORMS), "hardware platforms")])
    # grid + y ticks
    for v in range(0, ymax + 1, 10):
        a(f'<line x1="{X0}" y1="{sy(v):.1f}" x2="{X1}" y2="{sy(v):.1f}" stroke="{GRID}"/>')
        a(f'<text x="{X0 - 10}" y="{sy(v) + 4:.1f}" class="tick" text-anchor="end">{v}</text>')
    a(f'<text x="{X0}" y="{CT - 16}" class="tick">projects</text>')
    # stacked step areas: total (community on top) then core over it, 2px surface gap between them
    a(f'<path d="{step([c + m for c, m in zip(core, comm)])}" fill="{ACCENT}"/>')
    a(f'<path d="{step(core)}" fill="{GRAY_BAR}" stroke="{SURFACE}" stroke-width="2" stroke-linejoin="round"/>')
    a(f'<line x1="{X0}" y1="{CB}" x2="{X1}" y2="{CB}" stroke="{MUTED}" stroke-width="1"/>')
    # direct labels at the right end
    c_end, m_end = core[-1], comm[-1]
    a(f'<text x="{X1 + 14}" y="{(sy(c_end + m_end) + sy(c_end)) / 2 - 2:.1f}" class="labb">{m_end}</text>')
    a(f'<text x="{X1 + 14 + text_w(str(m_end), 14) + 6:.1f}" y="{(sy(c_end + m_end) + sy(c_end)) / 2 - 2:.1f}" class="lab">community</text>')
    a(f'<text x="{X1 + 14}" y="{(sy(c_end) + sy(0)) / 2 + 4:.1f}" class="labb">{c_end}</text>')
    a(f'<text x="{X1 + 14 + text_w(str(c_end), 14) + 6:.1f}" y="{(sy(c_end) + sy(0)) / 2 + 4:.1f}" class="lab">core team</text>')
    # x ticks: release day, then the 1st and 15th of each month
    ticks = [d0] + [d for d in days if d.day in (1, 15) and (d - d0).days > 4]
    for d in ticks:
        a(f'<line x1="{sx(d):.1f}" y1="{CB}" x2="{sx(d):.1f}" y2="{CB + 5}" stroke="{MUTED}"/>')
        a(f'<text x="{sx(d):.1f}" y="{CB + 21}" class="tick" text-anchor="middle">{d:%b %-d}</text>')
    # coverage lanes: one thin bar per domain / platform, from its first case to today
    def lanes(top, rows, head):
        a(f'<text x="{PAD}" y="{top - 14}" class="col">{head}</text>')
        for i, (label, color, d) in enumerate(rows):
            cy = top + i * RH + RH / 2
            a(f'<line x1="{X0}" y1="{cy:.1f}" x2="{X1}" y2="{cy:.1f}" stroke="{GRID}"/>')
            a(f'<path d="{bar_path(sx(d), cy - 4, X1, 8, 4)}" fill="{color}"/>')
            a(f'<circle cx="{sx(d):.1f}" cy="{cy:.1f}" r="5" fill="{color}" stroke="{SURFACE}" stroke-width="2"/>')
            a(f'<text x="{X1 + 14}" y="{cy + 4.5:.1f}" class="row">{label}</text>')
    lanes(DT, [(DOMAINS[k][1], DOMAINS[k][0], dom_first[k]) for k in doms], "DOMAINS COVERED")
    lanes(PT, [(lab, INK2, d) for lab, d in PLATFORMS], "HARDWARE PLATFORMS")
    a(f'<text x="{PAD}" y="{H - 20}" class="foot">Each bar starts at the first case in that domain or on that platform. Ascend case: ascend branch.</text>')
    desc = (f"Cumulative projects since {d0:%b %-d}: {N} as of {max(ADDED.values()):%b %-d} "
            f"({m_end} community, {c_end} core team); domains by first case: "
            + ", ".join(f"{DOMAINS[k][1]} {dom_first[k]:%b %-d}" for k in doms)
            + "; platforms: " + ", ".join(f"{lab} {d:%b %-d}" for lab, d in PLATFORMS))
    return svg(H, f"{N} projects and counting", desc, o)


# ───────────────────────────── B · domain dots ─────────────────────────────
def proposal_domains():
    PAD = 36
    X0, X1 = 250, W - PAD - 150
    sx = lambda v: X0 + math.log10(v) / math.log10(10) * (X1 - X0)
    TOP, RH, R = 196, 60, 7
    doms = sorted(DOMS_USED, key=lambda k: (-sum(p[1] == k for p in PROJECTS), -max(hi_of(p[2]) for p in PROJECTS if p[1] == k)))
    bottom = TOP + (len(doms) + 1) * RH
    H = bottom + 84
    defs = "".join(hatch(f"h-{k}", c) for k, (c, *_r) in DOMAINS.items())
    o = []
    a = o.append
    a(f'<text x="{PAD}" y="56" class="title">Speedup across {len(DOMS_USED)} research domains</text>')
    a(f'<text x="{PAD}" y="84" class="sub">{N} projects, each against its own baseline · one dot per project · log scale</text>')
    legend_marks(a, PAD, 124, [("dot", "core team"), ("ring", "community case"), ("range", "reported range")])
    a(f'<text x="{PAD}" y="{TOP - 16}" class="col">DOMAIN</text>')
    a(f'<text x="{W - PAD}" y="{TOP - 16}" class="col" text-anchor="end">UP TO</text>')
    for v in (1, 1.5, 2, 3, 5, 10):
        a(f'<line x1="{sx(v):.1f}" y1="{TOP - 4}" x2="{sx(v):.1f}" y2="{bottom - RH + 4}" stroke="{GRID if v > 1 else ACCENT}"'
          f'{"" if v > 1 else " stroke-dasharray=" + chr(34) + "3 3" + chr(34)}/>')
        a(f'<text x="{sx(v):.1f}" y="{TOP - 16}" class="tick" text-anchor="middle"'
          f'{"" if v > 1 else " style=" + chr(34) + "fill:" + ACCENT + chr(34)}>{fmt_x(v) if v > 1 else "1× baseline"}</text>')
    for i, k in enumerate(doms):
        y = TOP + i * RH
        cy = y + RH / 2
        color, name = DOMAINS[k][0], DOMAINS[k][1]
        ps = sorted((p for p in PROJECTS if p[1] == k), key=lambda p: lo_of(p[2]))
        if i % 2 == 0:
            a(f'<rect x="{PAD - 8}" y="{y}" width="{W - 2 * PAD + 16}" height="{RH}" rx="8" fill="{STRIPE}"/>')
        a(f'<rect x="{PAD}" y="{cy - 14:.1f}" width="12" height="12" rx="3" fill="{color}"/>')
        a(f'<text x="{PAD + 20}" y="{cy - 3:.1f}" class="name">{name}</text>')
        nc = sum(p[0] in COMMUNITY for p in ps)
        a(f'<text x="{PAD + 20}" y="{cy + 16:.1f}" class="dom">{len(ps)} projects{f" · {nc} community" if nc else ""}</text>')
        placed = []  # (x_lo, x_hi, dy)
        # ranges first (they are wide), then dots; a dot that would overlap moves up or down one step
        for name_p, _d, v, label, est, _val in sorted(ps, key=lambda p: (lo_of(p[2]) == hi_of(p[2]), lo_of(p[2]))):
            xl, xh = sx(lo_of(v)), sx(hi_of(v))
            for dy in (0, -16, 16, -32, 32):
                if all(not (xl - 2 * R - 2 < ph and xh + 2 * R + 2 > pl and abs(dy - pdy) < 2 * R + 2) for pl, ph, pdy in placed):
                    break
            placed.append((xl, xh, dy))
            comm = name_p in COMMUNITY
            if xh > xl:
                a(f'<line x1="{xl:.1f}" y1="{cy + dy:.1f}" x2="{xh:.1f}" y2="{cy + dy:.1f}" stroke="{color}" stroke-width="3"/>')
                a(ring_or_dot(xh, cy + dy, R, color, comm, est, k))
            a(ring_or_dot(xl, cy + dy, R, color, comm, est, k))
        best = max(ps, key=lambda p: hi_of(p[2]))
        a(f'<text x="{W - PAD}" y="{cy - 2:.1f}" class="val" text-anchor="end">{best[3].split("–")[-1].rstrip("×")}×{"*" if best[4] else ""}</text>')
        a(f'<text x="{W - PAD}" y="{cy + 16:.1f}" class="dom" text-anchor="end">{best[0]}</text>')
    # the open row
    y = bottom - RH
    a(f'<rect x="{PAD - 8}" y="{y + 6}" width="{W - 2 * PAD + 16}" height="{RH - 12}" rx="8" fill="none" stroke="{GRAY_BAR}" stroke-dasharray="5 4"/>')
    a(f'<text x="{PAD + 20}" y="{y + RH / 2 + 5:.1f}" class="name" style="fill:{MUTED}">+ next domain</text>')
    a(f'<text x="{X0}" y="{y + RH / 2 + 5:.1f}" class="dom">open to community cases · see Contribute a case</text>')
    a(f'<text x="{PAD}" y="{H - 42}" class="foot">* hatched dot: extrapolated estimate · a line joins the low and high reported configurations</text>')
    a(f'<text x="{PAD}" y="{H - 22}" class="foot">Every project with its workload and validation: open a domain in the tables below.</text>')
    desc = "; ".join(f"{DOMAINS[k][1]}: " + ", ".join(f"{p[0]} {p[3]}" for p in PROJECTS if p[1] == k) for k in doms)
    return svg(H, f"Speedup across {len(DOMS_USED)} research domains", desc, o, defs)


# ───────────────────────────── C · coverage matrix ─────────────────────────────
def proposal_coverage():
    PAD = 36
    LX, CX0, TOTW = PAD, 236, 64
    CW = (W - PAD - TOTW - CX0) / len(STAGES)
    TOP, RH, R = 176, 46, 6.5
    doms = sorted(DOMS_USED, key=lambda k: -sum(p[1] == k for p in PROJECTS))
    bottom = TOP + len(doms) * RH
    H = bottom + 120
    o = []
    a = o.append
    a(f'<text x="{PAD}" y="56" class="title">One agent, every stage of the workload</text>')
    a(f'<text x="{PAD}" y="84" class="sub">{N} projects by research domain and by what was made faster · one dot per project</text>')
    legend_marks(a, PAD, 124, [("dot", "core team"), ("ring", "community case")])
    for j, s in enumerate(STAGES):
        a(f'<text x="{CX0 + j * CW + 12:.1f}" y="{TOP - 14}" class="col">{esc(s.upper())}</text>')
    a(f'<text x="{W - PAD}" y="{TOP - 14}" class="col" text-anchor="end">TOTAL</text>')
    per_line = int((CW - 24) // (2 * R + 6))
    for i, k in enumerate(doms):
        y = TOP + i * RH
        color, name = DOMAINS[k][0], DOMAINS[k][1]
        a(f'<rect x="{LX}" y="{y + RH / 2 - 6:.1f}" width="12" height="12" rx="3" fill="{color}"/>')
        a(f'<text x="{LX + 20}" y="{y + RH / 2 + 5.5:.1f}" class="name">{name}</text>')
        for j in range(len(STAGES)):
            cx = CX0 + j * CW
            ps = [p for p in PROJECTS if p[1] == k and STAGE[p[0]] == j]
            if ps:
                a(f'<rect x="{cx + 3:.1f}" y="{y + 3}" width="{CW - 6:.1f}" height="{RH - 6}" rx="8" fill="{STRIPE}" stroke="{BORDER}"/>')
            else:
                a(f'<rect x="{cx + 3:.1f}" y="{y + 3}" width="{CW - 6:.1f}" height="{RH - 6}" rx="8" fill="none" stroke="{GRID}" stroke-dasharray="4 4"/>')
            for n, p in enumerate(sorted(ps, key=lambda p: (p[0] in COMMUNITY, -hi_of(p[2])))):
                dx, dy = n % per_line, n // per_line
                a(ring_or_dot(cx + 18 + dx * (2 * R + 6), y + RH / 2 + (dy - (len(ps) - 1) // per_line / 2) * (2 * R + 4), R, color, p[0] in COMMUNITY))
        a(f'<text x="{W - PAD}" y="{y + RH / 2 + 5.5:.1f}" class="val" text-anchor="end">{sum(p[1] == k for p in PROJECTS)}</text>')
    a(f'<line x1="{PAD}" y1="{bottom + 8}" x2="{W - PAD}" y2="{bottom + 8}" stroke="{BORDER}"/>')
    a(f'<text x="{LX + 20}" y="{bottom + 34}" class="name" style="fill:{MUTED}">All domains</text>')
    for j in range(len(STAGES)):
        a(f'<text x="{CX0 + j * CW + 14:.1f}" y="{bottom + 34}" class="val">{sum(STAGE[p[0]] == j for p in PROJECTS)}</text>')
    a(f'<text x="{W - PAD}" y="{bottom + 34}" class="val" text-anchor="end">{N}</text>')
    a(f'<text x="{PAD}" y="{H - 42}" class="foot">Dashed cell: no case yet. Training includes pretraining and per-scene optimization; distillation covers DMD-style training.</text>')
    a(f'<text x="{PAD}" y="{H - 22}" class="foot">Every project with its workload and speedup: open a domain in the tables below.</text>')
    desc = "; ".join(f"{DOMAINS[k][1]} × {STAGES[j]}: " + ", ".join(p[0] for p in PROJECTS if p[1] == k and STAGE[p[0]] == j)
                     for k in doms for j in range(len(STAGES)) if any(p[1] == k and STAGE[p[0]] == j for p in PROJECTS))
    return svg(H, "One agent, every stage of the workload", desc, o)


# ───────────────────────────── D · top 5 + every name ─────────────────────────────
def proposal_top5():
    PAD = 36
    TOPN = 5
    X_NAME, X0, X1 = PAD + 34, 330, W - PAD - 130
    sx = lambda v: X0 + v / 10 * (X1 - X0)
    TOP, RH = 140, 38
    top = sorted(PROJECTS, key=lambda p: -hi_of(p[2]))[:TOPN]
    LXT = PAD + 190
    avail = W - PAD - LXT
    SEP = "\u2003"  # em space between items
    blocks = []
    for k in sorted(DOMS_USED, key=lambda k: -max(hi_of(p[2]) for p in PROJECTS if p[1] == k)):
        items = [(p[0], p[3] + ("*" if p[4] else ""), p[0] in COMMUNITY)
                 for p in sorted((p for p in PROJECTS if p[1] == k), key=lambda p: -hi_of(p[2]))]
        lines, cur, w = [], [], 0.0
        for it in items:
            iw = text_w(("○ " if it[2] else "") + it[0] + " " + it[1] + SEP, 14) + 8
            if cur and w + iw > avail:
                lines.append(cur)
                cur, w = [], 0.0
            cur.append(it)
            w += iw
        lines.append(cur)
        blocks.append((k, lines))
    LH = 26
    WT = TOP + TOPN * RH + 78
    H = WT + sum(len(ls) for _k, ls in blocks) * LH + (len(blocks) - 1) * 10 + 56
    o = []
    a = o.append
    a(f'<text x="{PAD}" y="56" class="title">Speedup over each project\'s own baseline</text>')
    a(f'<text x="{PAD}" y="84" class="sub">{N} projects · {len(DOMS_USED)} research domains · top {TOPN} drawn, every project listed below</text>')
    a(f'<text x="{PAD}" y="{TOP - 16}" class="col">TOP {TOPN}</text>')
    for v in (0, 2, 4, 6, 8, 10):
        a(f'<line x1="{sx(v):.1f}" y1="{TOP - 4}" x2="{sx(v):.1f}" y2="{TOP + TOPN * RH}" stroke="{GRID}"/>')
        a(f'<text x="{sx(v):.1f}" y="{TOP + TOPN * RH + 18}" class="tick" text-anchor="middle">{v}×</text>')
    for i, (name, d, v, label, est, _val) in enumerate(top):
        cy = TOP + i * RH + RH / 2
        color = DOMAINS[d][0]
        a(f'<text x="{PAD + 8}" y="{cy + 5:.1f}" class="dom" text-anchor="middle">{i + 1}</text>')
        a(ring_or_dot(X_NAME + 5, cy, 6, color, name in COMMUNITY))
        a(f'<text x="{X_NAME + 18}" y="{cy + 5:.1f}"><tspan class="name">{name}</tspan><tspan class="dom" dx="8">{DOMAINS[d][1]}</tspan></text>')
        lo, hi = lo_of(v), hi_of(v)
        if hi > lo:
            a(f'<path d="{bar_path(X0, cy - 8, sx(hi), 16)}" fill="{color}" fill-opacity=".35"/>')
        a(f'<path d="{bar_path(X0, cy - 8, sx(lo), 16, 0 if hi > lo else 4)}" fill="{"url(#h-" + d + ")" if est else color}"/>')
        a(f'<text x="{W - PAD}" y="{cy + 5:.1f}" class="val" text-anchor="end">{label}{"*" if est else ""}</text>')
    a(f'<text x="{PAD}" y="{WT - 22}" class="col">ALL {N} PROJECTS BY DOMAIN</text>')
    a(f'<text x="{W - PAD}" y="{WT - 22}" class="leg" text-anchor="end">○ community case</text>')
    y = WT
    for bi, (k, lines) in enumerate(blocks):
        color, name = DOMAINS[k][0], DOMAINS[k][1]
        if bi:
            a(f'<line x1="{PAD}" y1="{y - 3}" x2="{W - PAD}" y2="{y - 3}" stroke="{GRID}"/>')
            y += 10
        a(f'<rect x="{PAD}" y="{y + 7}" width="12" height="12" rx="3" fill="{color}"/>')
        a(f'<text x="{PAD + 20}" y="{y + 18}" class="rowb">{name}</text>')
        for line in lines:
            spans = []
            for j, (nm, lab, comm) in enumerate(line):
                spans.append(f'<tspan{" dx=" + chr(34) + "22" + chr(34) if j else ""}>{"○ " if comm else ""}{esc(nm)} </tspan><tspan class="rowb">{lab}</tspan>')
            a(f'<text x="{LXT}" y="{y + 18}" class="row" xml:space="preserve">{"".join(spans)}</text>')
            y += LH
    a(f'<text x="{PAD}" y="{H - 22}" class="foot">* extrapolated estimate · lighter bar end: the high reported configuration · details in docs/results</text>')
    defs = "".join(hatch(f"h-{k}", c) for k, (c, *_r) in DOMAINS.items())
    desc = "Top 5: " + ", ".join(f"{p[0]} {p[3]}" for p in top) + ". All: " + "; ".join(
        f"{DOMAINS[k][1]}: " + ", ".join(f"{it[0]} {it[1]}" for ln in ls for it in ln) for k, ls in blocks)
    return svg(H, "Speedup over each project's own baseline", desc, o, defs)


OUT = {
    "a-growth.svg": proposal_growth,
    "b-domains.svg": proposal_domains,
    "c-coverage.svg": proposal_coverage,
    "d-top5.svg": proposal_top5,
}
if __name__ == "__main__":
    (HERE / "figures").mkdir(exist_ok=True)
    for f, fn in OUT.items():
        s = fn()
        (HERE / "figures" / f).write_text(s, encoding="utf-8")
        print(f, re.search(r'height="(\d+)"', s).group(1), "px tall")
