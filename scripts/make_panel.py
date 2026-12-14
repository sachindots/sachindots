#!/usr/bin/env python3
"""Generate animated, dual-theme (dark & light) SVGs for Sachin's GitHub profile.

Outputs:
  assets/topology-dark.svg
  assets/topology-light.svg
  assets/projects-dark.svg
  assets/projects-light.svg

Zero git history or contribution counts: showcases system topology,
live micro-animations, and an auto-sliding project card carousel using
pure GitHub-safe SMIL animations.
"""
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "card": "#161b22",
        "card_inner": "#11161d",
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
        "emerald_bg": "#0a2e23",
        "indigo": "#818cf8",
        "indigo_bg": "#1e1b4b",
        "amber": "#fbbf24",
        "amber_bg": "#332207",
        "glow_opacity": "0.16",
    },
    "light": {
        "bg": "#ffffff",
        "card": "#f6f8fa",
        "card_inner": "#eef2f6",
        "pill": "#eef2f6",
        "border": "#d0d7de",
        "track": "#dbe3ec",
        "dot": "#0f172a",
        "dot_opacity": "0.055",
        "ink": "#0f172a",
        "secondary": "#475569",
        "muted": "#64748b",
        "cyan": "#0284c7",
        "cyan_bg": "#e0f2fe",
        "emerald": "#059669",
        "emerald_bg": "#d1fae5",
        "indigo": "#4f46e5",
        "indigo_bg": "#e0e7ff",
        "amber": "#d97706",
        "amber_bg": "#fef3c7",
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


def txt(x, y, content, size=12, fill="#ffffff", font=SANS, weight=400, ls=0, anchor="start"):
    ls_attr = f' letter-spacing="{ls}"' if ls else ""
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{ls_attr}>'
        f"{esc(content)}</text>"
    )


def build_hero(theme: str, p: dict) -> str:
    w, h = 1000, 268
    o = [
        "<defs>"
        f'<clipPath id="hero-clip-{theme}"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16"/></clipPath>'
        f'<pattern id="dots-{theme}" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1.1" fill="{p["dot"]}" fill-opacity="{p["dot_opacity"]}"/>'
        f"</pattern>"
        f'<radialGradient id="aurora-{theme}" cx="80%" cy="22%" r="55%">'
        f'<stop offset="0%" stop-color="{p["cyan"]}" stop-opacity="{p["glow_opacity"]}"/>'
        f'<stop offset="60%" stop-color="{p["indigo"]}" stop-opacity="0.05"/>'
        f'<stop offset="100%" stop-color="{p["cyan"]}" stop-opacity="0"/>'
        f'<animate attributeName="cx" values="80%;72%;84%;80%" dur="9s" repeatCount="indefinite"/>'
        f'<animate attributeName="cy" values="22%;34%;18%;22%" dur="9s" repeatCount="indefinite"/>'
        f"</radialGradient>"
        f'<linearGradient id="beam-{theme}" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{p["cyan"]}" stop-opacity="0"/>'
        f'<stop offset="50%" stop-color="{p["cyan"]}" stop-opacity="0.85"/>'
        f'<stop offset="100%" stop-color="{p["cyan"]}" stop-opacity="0"/>'
        f"</linearGradient>"
        "</defs>",
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="{p["bg"]}" stroke="{p["border"]}" stroke-width="1.5"/>',
        f'<g clip-path="url(#hero-clip-{theme})">',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="url(#dots-{theme})"/>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="url(#aurora-{theme})"/>',
        # Top edge shimmer beam
        f'<rect x="-200" y="1" width="200" height="2" fill="url(#beam-{theme})">'
        f'<animate attributeName="x" values="-200;{w + 40}" dur="5.5s" repeatCount="indefinite"/>'
        f"</rect>",
        "</g>",
    ]

    # Top status badge with pulsing sonar ring
    status_text = "Open to Engineering & AI roles · Bengaluru, IN"
    o.append(f'<rect x="36" y="28" width="342" height="28" rx="14" fill="{p["pill"]}" stroke="{p["border"]}"/>')
    o.append(
        f'<circle cx="52" cy="42" r="4" fill="{p["emerald"]}" fill-opacity="0.5">'
        f'<animate attributeName="r" values="4;10" dur="2s" repeatCount="indefinite"/>'
        f'<animate attributeName="fill-opacity" values="0.6;0" dur="2s" repeatCount="indefinite"/>'
        f"</circle>"
    )
    o.append(f'<circle cx="52" cy="42" r="4" fill="{p["emerald"]}"/>')
    o.append(txt(65, 46, status_text, size=11.5, fill=p["secondary"], weight=500))

    # Name & handle pill
    o.append(txt(36, 108, "Sachin Selvaraju", size=38, fill=p["ink"], weight=700, ls=-1.0))
    o.append(f'<rect x="358" y="81" width="106" height="26" rx="8" fill="{p["cyan_bg"]}" stroke="{p["cyan"]}" stroke-opacity="0.35"/>')
    o.append(txt(411, 98, "@sachindots", size=11.5, fill=p["cyan"], font=MONO, weight=600, anchor="middle"))

    # Subtitle
    o.append(txt(36, 144, "Building AI agent systems, quantitative finance analytics,", size=15, fill=p["secondary"], weight=400))
    o.append(txt(36, 166, "and ML security tools.", size=15, fill=p["secondary"], weight=400))

    # Focus domain pills
    pillars = [
        ("AI Systems", "ArimaOps", 192, p["cyan"]),
        ("NSE Quant", "FinDot", 182, p["emerald"]),
        ("ML Security", "MalBro", 188, p["indigo"]),
    ]
    px = 36
    for domain, repo, pw, accent in pillars:
        o.append(f'<rect x="{px:.1f}" y="198" width="{pw:.1f}" height="34" rx="8" fill="{p["card"]}" stroke="{p["border"]}"/>')
        o.append(f'<circle cx="{px + 15:.1f}" cy="215" r="3.5" fill="{accent}"/>')
        o.append(
            f'<text x="{px + 26:.1f}" y="219" font-family="{SANS}" font-size="11.5" font-weight="500" fill="{p["secondary"]}">'
            f'{esc(domain)} · <tspan font-family="{MONO}" font-weight="600" fill="{p["ink"]}">{esc(repo)}</tspan>'
            f"</text>"
        )
        px += pw + 10

    # Right bento card: Live Systems Topology (zero git history)
    tx, ty, tw, th = 648, 22, 320, 224
    cx, cy = tx + tw / 2, ty + 126
    o.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="14" fill="{p["card"]}" stroke="{p["border"]}"/>')
    o.append(txt(tx + 18, ty + 25, "SYSTEMS TOPOLOGY", size=11, fill=p["muted"], font=MONO, weight=600, ls=0.8))
    o.append(
        f'<circle cx="{tx + tw - 56}" cy="{ty + 21}" r="3.5" fill="{p["cyan"]}">'
        f'<animate attributeName="opacity" values="1;0.25;1" dur="1.6s" repeatCount="indefinite"/>'
        f"</circle>"
    )
    o.append(txt(tx + tw - 18, ty + 25, "LIVE", size=11, fill=p["cyan"], font=MONO, weight=600, anchor="end"))

    # Curved paths linking 4 shipped systems to the central hub + data packets
    nodes = [
        ("ARIMAOPS", "37.8k/s", tx + 16, ty + 46, p["cyan"], p["cyan_bg"]),
        ("FINDOT", "Live NSE", tx + tw - 128, ty + 46, p["emerald"], p["emerald_bg"]),
        ("MALBRO", "98% TPR", tx + 16, ty + th - 54, p["indigo"], p["indigo_bg"]),
        ("ROLEFIT", "202 tests", tx + tw - 128, ty + th - 54, p["amber"], p["amber_bg"]),
    ]
    links = [
        (tx + 128, ty + 78, cx - 8, cy - 16, p["cyan"], "2.6s", "0s"),
        (tx + tw - 128, ty + 78, cx + 8, cy - 16, p["emerald"], "2.9s", "0.5s"),
        (tx + 128, ty + th - 48, cx - 8, cy + 16, p["indigo"], "3.1s", "0.9s"),
        (tx + tw - 128, ty + th - 48, cx + 8, cy + 16, p["amber"], "2.7s", "1.3s"),
    ]
    for idx, (x1, y1, x2, y2, col, dur, begin) in enumerate(links):
        pid = f"topo-{theme}-{idx}"
        mx = (x1 + x2) / 2
        d = f"M{x1:.1f} {y1:.1f} Q{mx:.1f} {y1:.1f} {x2:.1f} {y2:.1f}"
        o.append(f'<path id="{pid}" d="{d}" fill="none" stroke="{col}" stroke-opacity="0.35" stroke-width="1.5"/>')
        o.append(
            f'<circle r="3" fill="{col}">'
            f'<animateMotion dur="{dur}" begin="{begin}" repeatCount="indefinite"><mpath href="#{pid}"/></animateMotion>'
            f"</circle>"
        )

    # Central rotating orbital rings + DOT core
    o.append(
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="38" fill="none" stroke="{p["border"]}" stroke-width="1" stroke-dasharray="4 5">'
        f'<animateTransform attributeName="transform" type="rotate" from="0 {cx:.1f} {cy:.1f}" to="360 {cx:.1f} {cy:.1f}" dur="22s" repeatCount="indefinite"/>'
        f"</circle>"
    )
    o.append(
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="27" fill="none" stroke="{p["cyan"]}" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="16 14">'
        f'<animateTransform attributeName="transform" type="rotate" from="360 {cx:.1f} {cy:.1f}" to="0 {cx:.1f} {cy:.1f}" dur="14s" repeatCount="indefinite"/>'
        f"</circle>"
    )
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="18" fill="{p["cyan_bg"]}" stroke="{p["cyan"]}" stroke-width="1.5"/>')
    o.append(txt(cx, cy + 4, "DOT", size=11, fill=p["cyan"], font=MONO, weight=700, anchor="middle"))

    # Render the 4 satellite nodes cleanly above connectors
    for name, metric, nx, ny, col, col_bg in nodes:
        o.append(f'<rect x="{nx:.1f}" y="{ny:.1f}" width="112" height="40" rx="9" fill="{p["bg"]}" stroke="{col}" stroke-opacity="0.45"/>')
        o.append(f'<circle cx="{nx + 12:.1f}" cy="{ny + 14:.1f}" r="3" fill="{col}"/>')
        o.append(txt(nx + 21, ny + 18, name, size=10.5, fill=p["ink"], font=MONO, weight=700))
        o.append(txt(nx + 21, ny + 32, metric, size=10.5, fill=col, font=MONO, weight=500))

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="Sachin Selvaraju animated hero banner with live systems topology linking ArimaOps, FinDot, MalBro, and RoleFit">'
        + "".join(o)
        + "</svg>"
    )


def render_card_widget(theme: str, p: dict, card_key: str, uid: int, wx: float, wy: float, ww: float, wh: float) -> str:
    """Render an animated project-specific visual widget inside a 450x228 card."""
    parts = [f'<rect x="{wx:.1f}" y="{wy:.1f}" width="{ww:.1f}" height="{wh:.1f}" rx="10" fill="{p["card_inner"]}" stroke="{p["border"]}"/>']

    if card_key == "arimaops":
        steps = [("Lead", wx + 14), ("Sandbox", wx + 114), ("Review", wx + 220), ("Merge", wx + 322)]
        p1 = f"ar-p1-{theme}-{uid}"
        p2 = f"ar-p2-{theme}-{uid}"
        parts.append(f'<path id="{p1}" d="M{wx + 78:.1f} {wy + 31:.1f} L{wx + 322:.1f} {wy + 31:.1f}" stroke="{p["cyan"]}" stroke-opacity="0.35" stroke-width="1.5"/>')
        parts.append(f'<path id="{p2}" d="M{wx + 322:.1f} {wy + 31:.1f} L{wx + 78:.1f} {wy + 31:.1f}" fill="none"/>')
        parts.append(f'<circle r="3" fill="{p["cyan"]}"><animateMotion dur="2.6s" repeatCount="indefinite"><mpath href="#{p1}"/></animateMotion></circle>')
        parts.append(f'<circle r="2.5" fill="{p["emerald"]}"><animateMotion dur="3.4s" begin="0.8s" repeatCount="indefinite"><mpath href="#{p1}"/></animateMotion></circle>')
        for label, sx in steps:
            active = label == "Merge"
            col = p["emerald"] if active else p["cyan"]
            parts.append(f'<rect x="{sx:.1f}" y="{wy + 17:.1f}" width="74" height="28" rx="7" fill="{p["bg"]}" stroke="{col}" stroke-opacity="0.6"/>')
            parts.append(txt(sx + 37, wy + 35, label, size=11, fill=p["ink"], font=MONO, weight=600, anchor="middle"))

    elif card_key == "findot":
        # Live NSE equity curve + scanning pulse
        pts = [(0, 40), (36, 35), (72, 37), (108, 25), (144, 28), (180, 17), (216, 20), (252, 11), (288, 13), (324, 6)]
        line = " ".join(f"{wx + 16 + dx:.1f},{wy + 8 + dy:.1f}" for dx, dy in pts)
        area = f"M{wx + 16:.1f},{wy + 54:.1f} L" + " L".join(f"{wx + 16 + dx:.1f},{wy + 8 + dy:.1f}" for dx, dy in pts) + f" L{wx + 340:.1f},{wy + 54:.1f} Z"
        grad_id = f"fd-grad-{theme}-{uid}"
        parts.append(
            f'<defs><linearGradient id="{grad_id}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0%" stop-color="{p["emerald"]}" stop-opacity="0.32"/>'
            f'<stop offset="100%" stop-color="{p["emerald"]}" stop-opacity="0"/>'
            f"</linearGradient></defs>"
        )
        parts.append(f'<path d="{area}" fill="url(#{grad_id})"/>')
        parts.append(f'<polyline points="{line}" fill="none" stroke="{p["emerald"]}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
        ex, ey = wx + 340, wy + 14
        parts.append(
            f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="4" fill="{p["emerald"]}" fill-opacity="0.5">'
            f'<animate attributeName="r" values="4;10" dur="1.8s" repeatCount="indefinite"/>'
            f'<animate attributeName="fill-opacity" values="0.7;0" dur="1.8s" repeatCount="indefinite"/>'
            f"</circle>"
        )
        parts.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="3.5" fill="{p["emerald"]}"/>')
        parts.append(txt(wx + ww - 14, wy + 25, "NSE", size=11, fill=p["emerald"], font=MONO, weight=700, anchor="end"))
        parts.append(txt(wx + ww - 14, wy + 43, "+95% VaR", size=10.5, fill=p["muted"], font=MONO, weight=500, anchor="end"))

    elif card_key == "learnd":
        # 19-step DSA path lighting up step by step
        n_steps, tile, gap = 19, 11, 4
        for i in range(n_steps):
            tx = wx + 14 + i * (tile + gap)
            lit = (i + 1) / (n_steps + 2) * 0.8
            parts.append(
                f'<rect x="{tx:.1f}" y="{wy + 17:.1f}" width="{tile}" height="28" rx="4" fill="{p["track"]}">'
                f'<animate attributeName="fill" values="{p["track"]};{p["emerald"]};{p["emerald"]};{p["track"]}" '
                f'keyTimes="0;{lit:.3f};0.92;1" calcMode="discrete" dur="5s" repeatCount="indefinite"/>'
                f"</rect>"
            )
        parts.append(txt(wx + ww - 14, wy + 25, "19 STEPS", size=11, fill=p["emerald"], font=MONO, weight=700, anchor="end"))
        parts.append(txt(wx + ww - 14, wy + 43, "391 problems", size=10.5, fill=p["muted"], font=MONO, weight=500, anchor="end"))

    elif card_key == "malbro":
        # Vertical/horizontal comparison bars for Static / Dynamic / Fused detection
        rows = [("Static", 0.833, p["muted"], "83.3%"), ("Dynamic", 0.957, p["cyan"], "95.7%"), ("Fused", 0.98, p["indigo"], "98.0%")]
        for r_idx, (lbl, frac, col, pct) in enumerate(rows):
            ry = wy + 14 + r_idx * 16
            parts.append(txt(wx + 12, ry + 3, lbl, size=10.5, fill=p["secondary"], font=MONO, weight=600))
            parts.append(f'<rect x="{wx + 76:.1f}" y="{ry - 4:.1f}" width="268" height="6" rx="3" fill="{p["track"]}"/>')
            parts.append(f'<rect x="{wx + 76:.1f}" y="{ry - 4:.1f}" width="{268 * frac:.1f}" height="6" rx="3" fill="{col}"/>')
            parts.append(txt(wx + ww - 12, ry + 3, pct, size=10.5, fill=col if r_idx == 2 else p["secondary"], font=MONO, weight=700, anchor="end"))

    elif card_key == "rolefit":
        # Keyword / Impact / ATS meters + shimmer badge
        bars = [("Match", 0.92, p["amber"]), ("Impact", 0.86, p["emerald"]), ("ATS", 0.96, p["cyan"])]
        for b_idx, (lbl, frac, col) in enumerate(bars):
            by = wy + 14 + b_idx * 16
            parts.append(txt(wx + 12, by + 3, lbl, size=10.5, fill=p["secondary"], font=MONO, weight=600))
            parts.append(f'<rect x="{wx + 66:.1f}" y="{by - 4:.1f}" width="214" height="6" rx="3" fill="{p["track"]}"/>')
            parts.append(f'<rect x="{wx + 66:.1f}" y="{by - 4:.1f}" width="{214 * frac:.1f}" height="6" rx="3" fill="{col}"/>')
        parts.append(f'<rect x="{wx + 294:.1f}" y="{wy + 13:.1f}" width="102" height="36" rx="8" fill="{p["emerald_bg"]}" stroke="{p["emerald"]}" stroke-opacity="0.5"/>')
        parts.append(txt(wx + 345, wy + 29, "202 TESTS", size=11, fill=p["emerald"], font=MONO, weight=700, anchor="middle"))
        parts.append(txt(wx + 345, wy + 42, "PASSING", size=10, fill=p["secondary"], font=MONO, weight=600, anchor="middle"))

    else:
        # OSS & Security suite: animated equalizer + tool badges
        eq_heights = [(18, 34, "1.3s"), (32, 16, "1.6s"), (24, 38, "1.1s"), (36, 20, "1.5s"), (20, 32, "1.4s")]
        for e_idx, (h1, h2, dur) in enumerate(eq_heights):
            ex = wx + 16 + e_idx * 11
            parts.append(
                f'<rect x="{ex:.1f}" y="{wy + 50 - h1:.1f}" width="6" height="{h1}" rx="3" fill="{p["cyan"]}">'
                f'<animate attributeName="height" values="{h1};{h2};{h1}" dur="{dur}" repeatCount="indefinite"/>'
                f'<animate attributeName="y" values="{wy + 50 - h1:.1f};{wy + 50 - h2:.1f};{wy + 50 - h1:.1f}" dur="{dur}" repeatCount="indefinite"/>'
                f"</rect>"
            )
        tools = ["ID Linux", "Boundary", "exposecheck", "HuntAI"]
        tx0 = wx + 86
        for t_idx, tool in enumerate(tools):
            tw0 = len(tool) * 6.8 + 16
            parts.append(f'<rect x="{tx0:.1f}" y="{wy + 17:.1f}" width="{tw0:.1f}" height="28" rx="7" fill="{p["bg"]}" stroke="{p["border"]}"/>')
            parts.append(txt(tx0 + tw0 / 2, wy + 35, tool, size=10.5, fill=p["ink"], font=MONO, weight=600, anchor="middle"))
            tx0 += tw0 + 8

    return "".join(parts)


def build_projects(theme: str, p: dict) -> str:
    w, h = 1000, 326
    cw, ch, gap = 450, 228, 20
    stride = cw + gap  # 470

    cards = [
        {
            "key": "arimaops",
            "title": "ArimaOps · அரிமா",
            "badge": "ACTIVE",
            "badge_col": p["cyan"],
            "badge_bg": p["cyan_bg"],
            "live": True,
            "line1": "Self-hosted AI agent teams directed from your phone.",
            "line2": "Lead plans, workers build in sandboxes, second model reviews.",
            "tags": ["Rust", "3 MiB idle", "37.8k req/s"],
        },
        {
            "key": "learnd",
            "title": "Korkai",
            "badge": "LIVE",
            "badge_col": p["emerald"],
            "badge_bg": p["emerald_bg"],
            "live": True,
            "line1": "Free interview prep for 9 tech roles. No ads, no paywall.",
            "line2": "391-problem DSA path, 217 lessons, visualizers, AI mocks.",
            "tags": ["Next.js", "Supabase", "22 courses"],
        },
        {
            "key": "findot",
            "title": "FinDot",
            "badge": "LIVE DEMO",
            "badge_col": p["emerald"],
            "badge_bg": p["emerald_bg"],
            "live": True,
            "line1": "Privacy-first Indian equity portfolio & NSE quant lab.",
            "line2": "95% VaR, trade forensics, AI graph coach, 18 finance chapters.",
            "tags": ["FastAPI", "React", "18 chapters"],
        },
        {
            "key": "malbro",
            "title": "MalBro",
            "badge": "SHIPPED",
            "badge_col": p["indigo"],
            "badge_bg": p["indigo_bg"],
            "live": False,
            "line1": "Hybrid PE malware detector fusing static binary features",
            "line2": "with sandboxed emulation behavior, leak-free out-of-fold.",
            "tags": ["Python", "LightGBM", "1,701 PE"],
        },
        {
            "key": "rolefit",
            "title": "RoleFit",
            "badge": "LIVE APP",
            "badge_col": p["amber"],
            "badge_bg": p["amber_bg"],
            "live": True,
            "line1": "Private browser-local ATS resume studio & JD matcher.",
            "line2": "Built end-to-end by a 6-agent ArimaOps engineering team.",
            "tags": ["TypeScript", "Local-First", "202 tests"],
        },
        {
            "key": "oss",
            "title": "DotKIOS & Security Suite",
            "badge": "OPEN SOURCE",
            "badge_col": p["cyan"],
            "badge_bg": p["cyan_bg"],
            "live": False,
            "line1": "Weekly @sachin.dots AI repos paired with Linux, firewall,",
            "line2": "prompt-injection defense, and red-team recon tools.",
            "tags": ["Python", "Go", "TypeScript"],
        },
    ]

    # Duplicate first 2 cards so carousel loops seamlessly back to t=0
    deck = cards + cards[:2]

    o = [
        "<defs>"
        f'<clipPath id="deck-clip-{theme}"><rect x="20" y="50" width="960" height="236" rx="12"/></clipPath>'
        f'<linearGradient id="edge-fade-{theme}" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{p["bg"]}" stop-opacity="0"/>'
        f'<stop offset="100%" stop-color="{p["bg"]}" stop-opacity="0.95"/>'
        f"</linearGradient>"
        "</defs>",
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="{p["bg"]}" stroke="{p["border"]}" stroke-width="1.5"/>',
        txt(24, 33, "Featured Systems", size=14.5, fill=p["ink"], weight=700),
        txt(154, 33, "·  Auto-sliding card showcase", size=12, fill=p["muted"], weight=500),
        f'<circle cx="848" cy="29" r="3.5" fill="{p["cyan"]}"><animate attributeName="opacity" values="1;0.25;1" dur="1.6s" repeatCount="indefinite"/></circle>',
        txt(974, 33, f"{len(cards)} SHIPPED PROJECTS", size=11, fill=p["cyan"], font=MONO, weight=600, anchor="end"),
    ]

    # Carousel keyframe values: one slide every 5s (hold 3.75s, glide 1.25s)
    n_slides = len(cards)
    dur_s = 5 * n_slides
    vals = []
    kt = []
    splines = []
    for i in range(n_slides):
        t_start = i / n_slides
        t_hold = (i + 0.75) / n_slides
        x_pos = -i * stride
        vals.append(f"{x_pos} 0")
        vals.append(f"{x_pos} 0")
        kt.append(f"{t_start:.3f}")
        kt.append(f"{t_hold:.3f}")
        splines.append("0 0 1 1")
        splines.append("0.65 0 0.35 1")
    vals.append(f"{-n_slides * stride} 0")
    kt.append("1")
    # 11 values -> 10 intervals -> 10 splines (last interval already appended above: pop extra or keep exact count)
    splines = splines[: len(vals) - 1]

    o.append(f'<g clip-path="url(#deck-clip-{theme})">')
    o.append(
        '<g><animateTransform attributeName="transform" type="translate" '
        f'values="{";".join(vals)}" keyTimes="{";".join(kt)}" '
        f'calcMode="spline" keySplines="{";".join(splines)}" '
        f'dur="{dur_s}s" repeatCount="indefinite"/>'
    )

    for idx, c in enumerate(deck):
        cx = 22 + idx * stride
        cy = 54
        accent = c["badge_col"]
        o.append(f'<defs><clipPath id="cclip-{theme}-{idx}"><rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14"/></clipPath></defs>')
        o.append(f'<g clip-path="url(#cclip-{theme}-{idx})">')
        o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" fill="{p["card"]}" stroke="{p["border"]}" stroke-width="1.2"/>')
        o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="3" fill="{accent}"/>')
        o.append("</g>")
        # Re-stroke border cleanly on top of top bar
        o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" fill="none" stroke="{p["border"]}" stroke-width="1.2"/>')

        # Card header + badge
        o.append(txt(cx + 20, cy + 32, c["title"], size=17.5, fill=p["ink"], weight=700, ls=-0.3))
        bw = len(c["badge"]) * 7.0 + (28 if c["live"] else 18)
        bx = cx + cw - 18 - bw
        o.append(f'<rect x="{bx:.1f}" y="{cy + 14}" width="{bw:.1f}" height="24" rx="12" fill="{c["badge_bg"]}" stroke="{accent}" stroke-opacity="0.35"/>')
        if c["live"]:
            o.append(
                f'<circle cx="{bx + 12:.1f}" cy="{cy + 26}" r="3" fill="{accent}">'
                f'<animate attributeName="opacity" values="1;0.25;1" dur="1.5s" repeatCount="indefinite"/>'
                f"</circle>"
            )
            o.append(txt(bx + 20, cy + 30, c["badge"], size=10.5, fill=accent, font=MONO, weight=700))
        else:
            o.append(txt(bx + bw / 2, cy + 30, c["badge"], size=10.5, fill=accent, font=MONO, weight=700, anchor="middle"))

        # 2-line description
        o.append(txt(cx + 20, cy + 60, c["line1"], size=12.5, fill=p["secondary"], weight=400))
        o.append(txt(cx + 20, cy + 79, c["line2"], size=12.5, fill=p["secondary"], weight=400))

        # Animated mini widget
        o.append(render_card_widget(theme, p, c["key"], idx, cx + 20, cy + 96, cw - 40, 62))

        # Footer tags
        tx0 = cx + 20
        for tag in c["tags"]:
            tw0 = len(tag) * 6.8 + 18
            o.append(f'<rect x="{tx0:.1f}" y="{cy + 176}" width="{tw0:.1f}" height="24" rx="6" fill="{p["pill"]}" stroke="{p["border"]}"/>')
            o.append(txt(tx0 + tw0 / 2, cy + 192, tag, size=11, fill=p["secondary"], font=MONO, weight=500, anchor="middle"))
            tx0 += tw0 + 8
        o.append(txt(cx + cw - 20, cy + 192, f"0{(idx % n_slides) + 1} / 0{n_slides}", size=10.5, fill=p["muted"], font=MONO, weight=600, anchor="end"))

    o.append("</g>")  # close sliding group
    # Subtle right-edge fade overlay over peeking card edge
    o.append(f'<rect x="936" y="50" width="44" height="236" fill="url(#edge-fade-{theme})"/>')
    o.append("</g>")  # close clipPath

    # Synchronized 5-dot indicator bar at bottom
    dot_step = 28
    dots_start = w / 2 - ((n_slides - 1) * dot_step + 18) / 2
    for i in range(n_slides):
        dx = dots_start + i * dot_step
        dy = 302
        # Active window during slide i
        t0 = max(0.0, i / n_slides)
        t1 = min(1.0, (i + 0.78) / n_slides)
        t_next = min(1.0, (i + 0.85) / n_slides)
        if i == 0:
            col_vals = f'{p["cyan"]};{p["cyan"]};{p["track"]};{p["track"]};{p["cyan"]}'
            col_kt = f"0;{t1:.3f};{t_next:.3f};0.96;1"
        else:
            t_prev = max(0.0, (i - 0.05) / n_slides)
            col_vals = f'{p["track"]};{p["track"]};{p["cyan"]};{p["cyan"]};{p["track"]};{p["track"]}'
            col_kt = f"0;{t_prev:.3f};{t0:.3f};{t1:.3f};{t_next:.3f};1"
        o.append(
            f'<rect x="{dx:.1f}" y="{dy}" width="18" height="5" rx="2.5" fill="{p["cyan"] if i == 0 else p["track"]}">'
            f'<animate attributeName="fill" values="{col_vals}" keyTimes="{col_kt}" calcMode="discrete" dur="{dur_s}s" repeatCount="indefinite"/>'
            f"</rect>"
        )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="Auto-sliding showcase of shipped projects: ArimaOps, Korkai, FinDot, MalBro, RoleFit, and DotKIOS Security Suite">'
        + "".join(o)
        + "</svg>"
    )


def main():
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for theme, palette in THEMES.items():
        (ASSETS_DIR / f"topology-{theme}.svg").write_text(build_hero(theme, palette), encoding="utf-8")
        (ASSETS_DIR / f"projects-{theme}.svg").write_text(build_projects(theme, palette), encoding="utf-8")
    print("generated 4 animated SVGs (topology hero + sliding project cards in dark and light)")


if __name__ == "__main__":
    main()
