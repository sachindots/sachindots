#!/usr/bin/env python3
"""Generate adaptive dark and light Bento SVGs for Sachin's GitHub profile.

Outputs:
  assets/hero-dark.svg
  assets/hero-light.svg
  assets/activity-dark.svg
  assets/activity-light.svg

Usage:
  make_panel.py <contributions.json> <commits.txt>
    contributions.json: {"total": int, "weeks": [[7 daily counts], ...]}
    commits.txt: lines formatted as "repo|sha|message" (or fallback "sha message")
"""
import json
import sys
from pathlib import Path

CONTRIB_PATH = Path(sys.argv[1])
COMMITS_PATH = Path(sys.argv[2])
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "card": "#161b22",
        "pill": "#1c222b",
        "border": "#2a313c",
        "track": "#21262d",
        "dot": "#ffffff",
        "dot_opacity": "0.05",
        "ink": "#f0f6fc",
        "secondary": "#9ea7b3",
        "muted": "#7d8590",
        "cyan": "#38bdf8",
        "cyan_bg": "#0c2d42",
        "emerald": "#34d399",
        "indigo": "#818cf8",
        "heat": ["#1b2028", "#0e4429", "#006d32", "#26a641", "#39d353"],
        "glow_opacity": "0.14",
    },
    "light": {
        "bg": "#ffffff",
        "card": "#f6f8fa",
        "pill": "#eef2f6",
        "border": "#d0d7de",
        "track": "#e2e8f0",
        "dot": "#0f172a",
        "dot_opacity": "0.06",
        "ink": "#0f172a",
        "secondary": "#475569",
        "muted": "#64748b",
        "cyan": "#0284c7",
        "cyan_bg": "#e0f2fe",
        "emerald": "#059669",
        "indigo": "#4f46e5",
        "heat": ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"],
        "glow_opacity": "0.11",
    },
}


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def clip(text: str, limit: int) -> str:
    text = text.strip()
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0]
    return (cut if len(cut) >= limit // 2 else text[: limit - 1]) + "…"


def parse_commits(raw: str):
    items = []
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        if "|" in line:
            parts = line.split("|", 2)
            if len(parts) == 3:
                items.append((parts[0].strip(), parts[1].strip()[:7], parts[2].strip()))
        elif " " in line:
            sha, msg = line.split(" ", 1)
            items.append(("arimaops", sha.strip()[:7], msg.strip()))
    return items[:3]


def txt(x, y, content, size=12, fill="#ffffff", font=SANS, weight=400, ls=0, anchor="start"):
    ls_attr = f' letter-spacing="{ls}"' if ls else ""
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{ls_attr}>'
        f"{esc(content)}</text>"
    )


def heat_color(count: int, peak: int, scale: list[str]) -> str:
    if count <= 0:
        return scale[0]
    ratio = count / max(peak, 1)
    if ratio <= 0.25:
        return scale[1]
    if ratio <= 0.50:
        return scale[2]
    if ratio <= 0.75:
        return scale[3]
    return scale[4]


def build_hero(theme_name: str, p: dict, weeks: list[list[int]], total: int) -> str:
    w, h = 1000, 260
    o = [
        f'<defs>'
        f'<pattern id="dots-{theme_name}" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1.1" fill="{p["dot"]}" fill-opacity="{p["dot_opacity"]}"/>'
        f'</pattern>'
        f'<radialGradient id="glow-{theme_name}" cx="82%" cy="18%" r="55%">'
        f'<stop offset="0%" stop-color="{p["cyan"]}" stop-opacity="{p["glow_opacity"]}"/>'
        f'<stop offset="100%" stop-color="{p["cyan"]}" stop-opacity="0"/>'
        f'</radialGradient>'
        f'<linearGradient id="spark-{theme_name}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{p["cyan"]}" stop-opacity="0.32"/>'
        f'<stop offset="100%" stop-color="{p["cyan"]}" stop-opacity="0.0"/>'
        f'</linearGradient>'
        f'</defs>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="{p["bg"]}" stroke="{p["border"]}" stroke-width="1.5"/>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="url(#dots-{theme_name})"/>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="url(#glow-{theme_name})"/>',
    ]

    # Top status badge
    status_text = "Open to Engineering & AI roles · Bengaluru, IN"
    status_w = 342
    o.append(
        f'<rect x="36" y="28" width="{status_w}" height="28" rx="14" fill="{p["pill"]}" stroke="{p["border"]}"/>'
    )
    o.append(
        f'<circle cx="52" cy="42" r="4" fill="{p["emerald"]}">'
        f'<animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/>'
        f"</circle>"
    )
    o.append(txt(64, 46, status_text, size=11.5, fill=p["secondary"], weight=500))

    # Hero title + handle pill
    o.append(txt(36, 108, "Sachin Selvaraju", size=38, fill=p["ink"], weight=700, ls=-1.0))
    o.append(f'<rect x="358" y="81" width="106" height="26" rx="8" fill="{p["cyan_bg"]}" stroke="{p["cyan"]}" stroke-opacity="0.35"/>')
    o.append(txt(411, 98, "@sachindots", size=11.5, fill=p["cyan"], font=MONO, weight=600, anchor="middle"))

    # Two-line subtitle with generous clearance before x=660 snapshot card
    o.append(txt(36, 142, "Building AI agent systems, quantitative finance analytics,", size=15, fill=p["secondary"], weight=400))
    o.append(txt(36, 164, "and ML security tools.", size=15, fill=p["secondary"], weight=400))

    # Focus domain pills rendered with single-text tspan so typography spacing stays exact
    pillars = [
        ("AI Systems", "ArimaOps", 192, p["cyan"]),
        ("NSE Quant", "FinDot", 182, p["emerald"]),
        ("ML Security", "MalBro", 188, p["indigo"]),
    ]
    px = 36
    for domain, repo, pw, accent in pillars:
        o.append(f'<rect x="{px:.1f}" y="194" width="{pw:.1f}" height="34" rx="8" fill="{p["card"]}" stroke="{p["border"]}"/>')
        o.append(f'<circle cx="{px + 15:.1f}" cy="211" r="3.5" fill="{accent}"/>')
        o.append(
            f'<text x="{px + 26:.1f}" y="215" font-family="{SANS}" font-size="11.5" '
            f'font-weight="500" fill="{p["secondary"]}">'
            f'{esc(domain)} · <tspan font-family="{MONO}" font-weight="600" fill="{p["ink"]}">{esc(repo)}</tspan>'
            f'</text>'
        )
        px += pw + 10

    # Right snapshot card
    sx, sy, sw, sh = 660, 28, 304, 204
    o.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="12" fill="{p["card"]}" stroke="{p["border"]}"/>')
    o.append(txt(sx + 18, sy + 26, "26-WEEK ACTIVITY", size=11, fill=p["muted"], font=MONO, weight=600, ls=0.8))
    o.append(
        f'<circle cx="{sx + sw - 56}" cy="{sy + 22}" r="3.5" fill="{p["cyan"]}">'
        f'<animate attributeName="opacity" values="1;0.3;1" dur="1.5s" repeatCount="indefinite"/>'
        f"</circle>"
    )
    o.append(txt(sx + sw - 18, sy + 26, "LIVE", size=11, fill=p["cyan"], font=MONO, weight=600, anchor="end"))

    o.append(txt(sx + 18, sy + 68, str(total), size=34, fill=p["ink"], weight=700, ls=-0.8))
    num_w = len(str(total)) * 20
    o.append(txt(sx + 24 + num_w, sy + 66, "contributions", size=13, fill=p["secondary"], weight=500))

    # Weekly sparkline
    weekly_totals = [sum(w_days) for w_days in weeks]
    max_wk = max(weekly_totals) or 1
    gx, gy, gw, gh = sx + 18, sy + 92, sw - 36, 56
    pts = []
    for idx, val in enumerate(weekly_totals):
        px_i = gx + (idx / max(len(weekly_totals) - 1, 1)) * gw
        py_i = gy + gh - (val / max_wk) * (gh - 8)
        pts.append((px_i, py_i))
    line_str = " ".join(f"{x0:.1f},{y0:.1f}" for x0, y0 in pts)
    area_d = f"M{gx:.1f},{gy + gh:.1f} L" + " L".join(f"{x0:.1f},{y0:.1f}" for x0, y0 in pts) + f" L{gx + gw:.1f},{gy + gh:.1f} Z"
    o.append(f'<line x1="{gx}" y1="{gy + gh}" x2="{gx + gw}" y2="{gy + gh}" stroke="{p["border"]}"/>')
    o.append(f'<path d="{area_d}" fill="url(#spark-{theme_name})"/>')
    o.append(f'<polyline points="{line_str}" fill="none" stroke="{p["cyan"]}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
    if pts:
        lx, ly = pts[-1]
        o.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="3.5" fill="{p["cyan"]}"/>')

    # Card footer
    o.append(f'<line x1="{sx + 18}" y1="{sy + 166}" x2="{sx + sw - 18}" y2="{sy + 166}" stroke="{p["border"]}"/>')
    o.append(txt(sx + 18, sy + 188, "4 Flagships", size=11.5, fill=p["ink"], weight=600))
    o.append(txt(sx + sw - 18, sy + 188, "ArimaOps · FinDot · MalBro · RoleFit", size=11, fill=p["muted"], anchor="end"))

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="Sachin Selvaraju hero banner showcasing ArimaOps, FinDot, MalBro, and {total} contributions over 26 weeks">'
        + "".join(o)
        + "</svg>"
    )


def build_activity(theme_name: str, p: dict, weeks: list[list[int]], total: int, commits: list[tuple[str, str, str]]) -> str:
    w, h = 1000, 296
    peak = max((max(wk) for wk in weeks), default=1) or 1
    o = []

    # Left card: contribution grid + recent commits
    lx, ly, lw, lh = 1, 1, 588, h - 2
    o.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="16" fill="{p["bg"]}" stroke="{p["border"]}" stroke-width="1.5"/>')
    o.append(txt(26, 33, "Contribution Activity", size=14, fill=p["ink"], weight=600))
    badge_txt = f"{total} in 26w"
    bw = len(badge_txt) * 7.2 + 20
    o.append(f'<rect x="{lw - 24 - bw:.1f}" y="16" width="{bw:.1f}" height="24" rx="12" fill="{p["cyan_bg"]}"/>')
    o.append(txt(lw - 24 - bw / 2, 32, badge_txt, size=11, fill=p["cyan"], font=MONO, weight=600, anchor="middle"))

    # 26 x 7 heatmap rendered statically opaque so zero-frame proxies still show full colors
    cell, gap = 15, 5
    grid_w = len(weeks) * (cell + gap) - gap
    gx0 = (lw - grid_w) / 2
    gy0 = 54
    for wi, wk in enumerate(weeks):
        for di, cnt in enumerate(wk):
            cx = gx0 + wi * (cell + gap)
            cy = gy0 + di * (cell + gap)
            col = heat_color(cnt, peak, p["heat"])
            o.append(f'<rect x="{cx:.1f}" y="{cy}" width="{cell}" height="{cell}" rx="3.5" fill="{col}"/>')

    # Recent commits footer
    o.append(f'<line x1="26" y1="200" x2="{lw - 26}" y2="200" stroke="{p["border"]}"/>')
    o.append(txt(26, 219, "RECENT PUSHES", size=11, fill=p["muted"], font=MONO, weight=600, ls=0.8))

    if not commits:
        commits = [("FinDot", "main", "Live NSE portfolio analytics & finance course")]
    for idx, (repo, sha, msg) in enumerate(commits[:3]):
        ry = 240 + idx * 21
        repo_label = clip(repo, 20)
        o.append(txt(26, ry, repo_label, size=11.5, fill=p["cyan"], font=MONO, weight=600))
        o.append(txt(176, ry, sha, size=11.5, fill=p["muted"], font=MONO, weight=400))
        o.append(txt(238, ry, clip(msg, 46), size=11.5, fill=p["secondary"], weight=400))

    # Right card: shipped benchmarks
    rx, ry, rw, rh = 605, 1, 394, h - 2
    o.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="16" fill="{p["bg"]}" stroke="{p["border"]}" stroke-width="1.5"/>')
    o.append(txt(rx + 24, 33, "Shipped Benchmarks", size=14, fill=p["ink"], weight=600))
    o.append(f'<rect x="{rx + rw - 98}" y="16" width="74" height="24" rx="12" fill="{p["pill"]}" stroke="{p["border"]}"/>')
    o.append(txt(rx + rw - 61, 32, "VERIFIED", size=11, fill=p["muted"], font=MONO, weight=600, anchor="middle"))

    benchmarks = [
        ("ArimaOps", "37.8k req/s", "3 MiB idle · 14 ms p99 latency", 0.94, p["cyan"]),
        ("MalBro", "98.0% TPR", "@ 1% FPR · 1,701 PE fused", 0.98, p["emerald"]),
        ("FinDot", "18 chapters", "Live NSE · 95% VaR & Sharpe lab", 0.88, p["cyan"]),
        ("RoleFit", "202 tests", "Built by 6-agent ArimaOps team", 0.82, p["indigo"]),
    ]
    bar_w = rw - 48
    for idx, (name, metric, caption, frac, accent) in enumerate(benchmarks):
        by = 68 + idx * 54
        target_w = bar_w * frac
        o.append(txt(rx + 24, by, name, size=12.5, fill=p["ink"], weight=600))
        o.append(txt(rx + rw - 24, by, metric, size=12.5, fill=accent, font=MONO, weight=700, anchor="end"))
        o.append(txt(rx + 24, by + 16, caption, size=11, fill=p["muted"], weight=400))
        o.append(f'<rect x="{rx + 24}" y="{by + 24}" width="{bar_w}" height="6" rx="3" fill="{p["track"]}"/>')
        o.append(f'<rect x="{rx + 24}" y="{by + 24}" width="{target_w:.1f}" height="6" rx="3" fill="{accent}"/>')

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="26-week GitHub contribution calendar ({total} contributions), recent commits, and shipped benchmarks for ArimaOps, MalBro, FinDot, and RoleFit">'
        + "".join(o)
        + "</svg>"
    )


def main():
    contrib = json.loads(CONTRIB_PATH.read_text(encoding="utf-8"))
    weeks = contrib["weeks"][-26:]
    total = sum(sum(wk) for wk in weeks)
    commits = parse_commits(COMMITS_PATH.read_text(encoding="utf-8"))

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for theme_name, palette in THEMES.items():
        (ASSETS_DIR / f"hero-{theme_name}.svg").write_text(
            build_hero(theme_name, palette, weeks, total), encoding="utf-8"
        )
        (ASSETS_DIR / f"activity-{theme_name}.svg").write_text(
            build_activity(theme_name, palette, weeks, total, commits), encoding="utf-8"
        )
    print(f"generated 4 SVGs ({total} contributions in 26w, {len(commits)} commits)")


if __name__ == "__main__":
    main()
