#!/usr/bin/env python3
"""Draw assets/ops-panel.svg, the profile's operator console. Monochrome with DotKIOS blue,
animated with SMIL so it moves on GitHub.

Usage: make_panel.py <contributions.json> <commits.txt>
  contributions.json: {"total": int, "weeks": [[7 daily counts], ...]} from the GraphQL calendar
  commits.txt: "sha message" lines, newest first, from the ArimaOps repo
Every number drawn is real: from the repos, the CV, or the two inputs above."""
import json
import math
import random
import sys
from pathlib import Path

contrib = json.loads(Path(sys.argv[1]).read_text())
commits = [l.split(" ", 1) for l in Path(sys.argv[2]).read_text().splitlines() if " " in l][:3]
OUT = Path(__file__).resolve().parent.parent / "assets" / "ops-panel.svg"

random.seed(11)
W, H = 1200, 900
BG, PANEL, LINE, LINE2 = "#050506", "#0a0b0d", "#1b1d21", "#2e3135"
INK, MUTED, DIM, BLUE, GREEN = "#f4f4f2", "#9b9ea3", "#5c6066", "#4fc3ff", "#5be38a"
SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
o = []


def clip(s, n):
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " …"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def t(x, y, s, size=11, fill=MUTED, font=MONO, ls=1.6, weight=400, anchor="start", extra=""):
    o.append(f'<text x="{x:.0f}" y="{y:.0f}" font-family="{font}" font-size="{size}" letter-spacing="{ls}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{s}</text>')


def panel(x, y, w, h, title, code, live=False):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{PANEL}" stroke="{LINE}"/>')
    for cx, cy, dx, dy in [(x, y, 1, 1), (x + w, y, -1, 1), (x, y + h, 1, -1), (x + w, y + h, -1, -1)]:
        o.append(f'<path d="M{cx} {cy + 12 * dy} V{cy} H{cx + 12 * dx}" stroke="{BLUE}" stroke-opacity=".6" fill="none"/>')
    o.append(f'<line x1="{x}" y1="{y + 26}" x2="{x + w}" y2="{y + 26}" stroke="{LINE}"/>')
    o.append(f'<rect x="{x + 12}" y="{y + 10}" width="6" height="6" fill="{BLUE}"/>')
    t(x + 26, y + 17, title, 10.5, INK, ls=2)
    if live:
        o.append(f'<circle cx="{x + w - 12 - len(code) * 7.6 - 10:.0f}" cy="{y + 13}" r="3" fill="{GREEN}">{blink(1.2)}</circle>')
    t(x + w - 12, y + 17, code, 10, DIM, anchor="end")


def blink(dur=1.4, begin=0):
    return f'<animate attributeName="opacity" values="1;.2;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'


o.append(f'<defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter></defs>')
o.append(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
o.append(f'<g stroke="{INK}" stroke-opacity=".028">' + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W, 40))
         + "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(0, H, 40)) + "</g>")

# ── Top bar, with a signal trace
o.append(f'<rect x="0" y="0" width="{W}" height="40" fill="{PANEL}" stroke="{LINE}"/>')
o.append(f'<rect x="16" y="15" width="10" height="10" fill="{BLUE}"/>')
t(36, 25, "SACHIN.DOTS // OPERATOR CONSOLE", 12, INK, ls=2.4, weight=600)
t(372, 25, "NODE IN-BLR", 10.5)
t(472, 25, "BUILD 2026.12", 10.5)
wave = " ".join(f"{600 + i * 4},{20 + 7 * math.sin(i * .55) * math.sin(i * .13):.1f}" for i in range(80))
wave2 = " ".join(f"{600 + i * 4},{20 + 7 * math.sin(i * .55 + 2) * math.sin(i * .13 + 1):.1f}" for i in range(80))
o.append(f'<polyline points="{wave}" fill="none" stroke="{BLUE}" stroke-opacity=".7"><animate attributeName="points" values="{wave};{wave2};{wave}" dur="3s" repeatCount="indefinite"/></polyline>')
o.append(f'<circle cx="958" cy="21" r="4" fill="{GREEN}">{blink(1.2)}</circle>')
t(970, 25, "UPLINK", 10.5, INK)
o.append(f'<circle cx="1052" cy="21" r="4" fill="{BLUE}">{blink(1.8, .4)}</circle>')
t(1064, 25, "STREAMING", 10.5, INK)

# ── Left: identity + loadout + operations
panel(16, 56, 360, 268, "IDENTITY", "OBJ-0001")
t(32, 120, "Sachin", 44, INK, SANS, -1.8, 600)
t(32, 166, "Selvaraju", 44, INK, SANS, -1.8, 600)
rows = [("CALLSIGN", "sachin.dots", INK), ("BASE", "Bengaluru, IN", INK), ("CHANNEL", "DotKIOS · @sachin.dots", BLUE), ("STATUS", "open to work + collabs", GREEN)]
for i, (k, v, c) in enumerate(rows):
    t(32, 198 + i * 20, k, 10, DIM)
    t(124, 198 + i * 20, v, 11, c, ls=.6)
stack = ["PYTHON", "RUST", "TYPESCRIPT", "FASTAPI", "REACT", "LIGHTGBM", "DOCKER", "GCP"]
x, y = 32, 290
for s in stack:
    w = len(s) * 6.6 + 12
    if x + w > 364:
        x, y = 32, y + 22
    o.append(f'<rect x="{x:.0f}" y="{y - 12}" width="{w:.0f}" height="16" fill="none" stroke="{LINE2}"/>')
    t(x + 6, y, s, 9, MUTED, ls=1)
    x += w + 6

panel(16, 340, 360, 300, "ACTIVE OPERATIONS", "7 TRACKED", live=True)
ops = [("ARIMAOPS", "AI agent teams · Rust HQ", "ACTIVE", BLUE), ("DOTKIOS", "weekly AI explainers", "LIVE", BLUE),
       ("MALBRO", "hybrid malware detector", "SHIPPED", GREEN), ("ROLEFIT", "resume vs job matcher", "LIVE", GREEN),
       ("ID LINUX", "multi-network downloads", "SHIPPED", GREEN), ("NEURAL WAF", "char-level web firewall", "STABLE", MUTED),
       ("HUNTAI", "human-approved recon", "STABLE", MUTED)]
for i, (name, desc, st, col) in enumerate(ops):
    y = 382 + i * 36
    o.append(f'<line x1="28" y1="{y + 16}" x2="364" y2="{y + 16}" stroke="{LINE}"/>')
    t(32, y, name, 11.5, INK, ls=1.4, weight=600)
    t(32, y + 13, desc, 10, DIM, ls=.4)
    w = len(st) * 7.2 + 14
    o.append(f'<rect x="{364 - w:.0f}" y="{y - 12}" width="{w:.0f}" height="17" fill="{col}" fill-opacity=".08" stroke="{col}" stroke-opacity=".75"/>')
    t(364 - w / 2, y, st, 9.5, col, anchor="middle")
    if st in ("ACTIVE", "LIVE"):
        o.append(f'<circle cx="{364 - w - 10:.0f}" cy="{y - 4}" r="3" fill="{col}">{blink(1.1 + i * .2, i * .3)}</circle>')

# ── Center: entity graph
GX, GY, GW, GH = 392, 56, 456, 400
panel(GX, GY, GW, GH, "ENTITY GRAPH", "LIVE", live=True)
cx0, cy0 = GX + GW / 2, GY + 218
hubs = [("ARIMAOPS", cx0 - 120, cy0 - 110), ("DOTKIOS", cx0 + 120, cy0 - 90), ("MALBRO", cx0 - 140, cy0 + 70),
        ("RUST", cx0 + 30, cy0 + 120), ("PYTHON", cx0 + 145, cy0 + 50), ("SECURITY", cx0 - 10, cy0 - 5)]
pairs = [(0, 5), (0, 1), (0, 3), (2, 5), (2, 4), (1, 5), (3, 5), (4, 5), (1, 4)]
for n, (a, b) in enumerate(pairs):
    ax, ay, bx, by = hubs[a][1], hubs[a][2], hubs[b][1], hubs[b][2]
    o.append(f'<path id="gp{n}" d="M{ax:.0f} {ay:.0f} L{bx:.0f} {by:.0f}" stroke="{BLUE}" stroke-opacity=".35" fill="none"/>')
    o.append(f'<circle r="2.8" fill="{BLUE}"><animateMotion dur="{2.4 + n * .37:.2f}s" begin="{n * .3:.1f}s" repeatCount="indefinite"><mpath href="#gp{n}"/></animateMotion></circle>')
spokes = nodes = 0
for h, (name, hx, hy) in enumerate(hubs):
    sp, nd = [], []
    for k in range(9):
        a = random.uniform(0, 2 * math.pi)
        r = random.uniform(22, 56)
        x, y = hx + math.cos(a) * r, hy + math.sin(a) * r * .85
        sp.append(f'<line x1="{hx:.0f}" y1="{hy:.0f}" x2="{x:.0f}" y2="{y:.0f}"/>')
        nd.append(f'<rect x="{x - 1.5:.1f}" y="{y - 1.5:.1f}" width="3" height="3"><animateTransform attributeName="transform" type="translate" values="0 0;{random.uniform(-3, 3):.1f} {random.uniform(-3, 3):.1f};0 0" dur="{random.uniform(4, 8):.1f}s" repeatCount="indefinite"/></rect>')
    spokes += len(sp); nodes += len(nd)
    o.append(f'<g stroke="{INK}" stroke-opacity=".15">{"".join(sp)}</g><g fill="{INK}" fill-opacity=".85">{"".join(nd)}</g>')
    o.append(f'<rect x="{hx - 9:.0f}" y="{hy - 9:.0f}" width="18" height="18" fill="{BLUE}" opacity=".5" filter="url(#glow)">{blink(2.4 + h * .4, h * .3)}</rect>')
    o.append(f'<rect x="{hx - 5:.0f}" y="{hy - 5:.0f}" width="10" height="10" fill="{BLUE}"/>')
    tw = len(name) * 7.4 + 14
    o.append(f'<rect x="{hx + 10:.0f}" y="{hy - 26:.0f}" width="{tw:.0f}" height="17" fill="{BG}" fill-opacity=".85" stroke="{BLUE}" stroke-opacity=".6"/>')
    t(hx + 17, hy - 14, name, 9.5, INK, ls=1.4)
tx, ty = hubs[0][1], hubs[0][2]
moves = ";".join(f"{x - tx:.0f} {y - ty:.0f}" for _, x, y in hubs + hubs[:1])
o.append(f'<g><animateTransform attributeName="transform" type="translate" values="{moves}" dur="18s" calcMode="spline" keyTimes="{";".join(f"{i / 6:.3f}" for i in range(7))}" keySplines="{";".join([".6 0 .2 1"] * 6)}" repeatCount="indefinite"/>'
         f'<g transform="translate({tx:.0f} {ty:.0f})"><circle r="20" fill="none" stroke="{INK}" stroke-opacity=".75" stroke-dasharray="6 6">'
         f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite"/></circle>'
         f'<path d="M-30 0 H-22 M22 0 H30 M0 -30 V-22 M0 22 V30" stroke="{INK}" stroke-opacity=".85"/></g></g>')
o.append(f'<rect x="{GX + 1}" y="{GY + 27}" width="{GW - 2}" height="2" fill="{BLUE}" fill-opacity=".4"><animate attributeName="y" values="{GY + 27};{GY + GH - 3};{GY + 27}" dur="7s" repeatCount="indefinite"/></rect>')
t(GX + 12, GY + GH - 12, f"NODES {nodes + len(hubs)} · LINKS {spokes + len(pairs)} · HUBS {len(hubs)}", 9.5, DIM)
t(GX + GW - 12, GY + GH - 12, "SRC github.com/sachindots", 9.5, DIM, anchor="end")

# ── Center lower: real commit activity
weeks = contrib["weeks"][-26:]
total = sum(map(sum, weeks))
peak = max(max(w) for w in weeks) or 1
panel(GX, 472, GW, 168, "COMMIT ACTIVITY", f"{total} IN 26 WEEKS", live=True)
cell, gap = 14, 3
x0 = GX + (GW - len(weeks) * (cell + gap) + gap) / 2
for wi, week in enumerate(weeks):
    for di, n in enumerate(week):
        x, y = x0 + wi * (cell + gap), 512 + di * (cell + gap)
        if n == 0:
            o.append(f'<rect x="{x:.0f}" y="{y}" width="{cell}" height="{cell}" fill="#121417"/>')
        else:
            a = .25 + .75 * min(1, n / peak) ** .5
            o.append(f'<rect x="{x:.0f}" y="{y}" width="{cell}" height="{cell}" fill="{BLUE}" fill-opacity="0">'
                     f'<animate attributeName="fill-opacity" from="0" to="{a:.2f}" dur=".5s" begin="{.2 + wi * .05:.2f}s" fill="freeze"/></rect>')
t(GX + 12, 634, "PUBLIC CONTRIBUTIONS · GITHUB", 9, DIM)

# ── Right: telemetry + detection
RX, RW = 864, 320
panel(RX, 56, RW, 300, "TELEMETRY", "VERIFIED")
tele = [("MALBRO · TPR@1%FPR", "98.0%", .98), ("ARIMAOPS · IDLE MEM", "3 MiB", .04), ("ARIMAOPS · REQ/S", "37.8k", 1.0),
        ("ARIMAOPS · P99", "14 ms", .38), ("ROLEFIT · TESTS", "202", .78)]
for i, (k, v, f) in enumerate(tele):
    y = 98 + i * 52
    t(RX + 14, y, k, 9.5, DIM, ls=1.2)
    t(RX + RW - 14, y + 4, v, 22, INK, SANS, -.8, 600, "end")
    o.append(f'<rect x="{RX + 14}" y="{y + 14}" width="{RW - 28}" height="4" fill="#16181b"/>')
    o.append(f'<rect x="{RX + 14}" y="{y + 14}" width="0" height="4" fill="{BLUE}"><animate attributeName="width" from="0" to="{(RW - 28) * f:.0f}" dur="1.6s" begin="{.3 + i * .2:.1f}s" fill="freeze"/></rect>')

panel(RX, 372, RW, 268, "DETECTION · MALBRO", "1,701 PE")
bars = [("STATIC", .833), ("DYNAMIC", .957), ("FUSED", .98)]
base = 600
for i, (k, f) in enumerate(bars):
    x = RX + 40 + i * 92
    h = 160 * f
    o.append(f'<rect x="{x}" y="{base - 160}" width="52" height="160" fill="#101215" stroke="{LINE}"/>')
    fused = k == "FUSED"
    o.append(f'<rect x="{x}" y="{base}" width="52" height="0" fill="{BLUE if fused else MUTED}" fill-opacity="{1 if fused else .45}">'
             f'<animate attributeName="height" from="0" to="{h:.0f}" dur="1.4s" begin="{.4 + i * .3:.1f}s" fill="freeze"/>'
             f'<animate attributeName="y" from="{base}" to="{base - h:.0f}" dur="1.4s" begin="{.4 + i * .3:.1f}s" fill="freeze"/></rect>')
    t(x + 26, base - 168, f"{f * 100:.1f}%", 11, BLUE if fused else INK, anchor="middle")
    t(x + 26, base + 18, k, 9.5, DIM, anchor="middle")
t(RX + 14, 634, "CAUGHT AT 1% FALSE ALARMS · OUT-OF-FOLD", 9, DIM)

# ── Bottom: terminal typing real commands, and the event log
panel(16, 656, 584, 228, "TERMINAL", "ZSH · ~/arimaops", live=True)
term = [("$ ", "git log --oneline -3", BLUE)] + [("  ", f"{sha} {esc(clip(msg, 56))}", MUTED) for sha, msg in commits] + \
       [("$ ", "cat ~/.motto", BLUE), ("  ", "Knowledge is OpenSource. So is your next step.", INK)]
for i, (pre, line, col) in enumerate(term):
    y = 708 + i * 24
    begin = .4 + i * .7
    o.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".05s" begin="{begin:.1f}s" fill="freeze"/>')
    t(32, y, pre + line, 11.5, col if pre == "  " else INK, ls=.3)
    o.append("</g>")
o.append(f'<rect x="32" y="{708 + len(term) * 24 - 10}" width="8" height="14" fill="{BLUE}" opacity="0">'
         f'<animate attributeName="opacity" values="0;1;0" dur="1s" begin="{.4 + len(term) * .7:.1f}s" repeatCount="indefinite"/></rect>')

panel(616, 656, 568, 228, "EVENT LOG", "TAIL -F", live=True)
log = [("2026-07-22", "MALBRO", "hybrid detector public"), ("2026-11-07", "IDLINUX", "v0.2.5 .deb packaged"),
       ("2026-11-10", "ARIMAOPS", "first commit"), ("2026-11-19", "ROLEFIT", "built by a 6-agent team"),
       ("2026-12-07", "SITE", "monochrome redesign live"), ("2026-12-07", "BLOG", "build logs online"),
       ("2026-12-09", "DOTKIOS", "reel posts scheduled")]
for i, (d, src, msg) in enumerate(log):
    y = 704 + i * 24
    o.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".3s" begin="{.6 + i * .5:.1f}s" fill="freeze"/>')
    t(632, y, d, 10.5, DIM, ls=.4)
    t(728, y, src, 10.5, BLUE, ls=1.2)
    t(820, y, msg, 11, INK, ls=.3)
    o.append("</g>")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
       f'aria-label="Operator console for Sachin Selvaraju: seven projects with their status, an entity graph of projects and skills, '
       f'{total} GitHub contributions in the last 26 weeks, verified telemetry such as MalBro catching 98% of malware at a 1% false-alarm rate, '
       f'the latest ArimaOps commits, and a log of recent releases.">' + "".join(o) + "</svg>")
OUT.write_text(svg)
print(f"ops-panel.svg {len(svg) // 1024} KB, {total} contributions, {len(commits)} commits")
