#!/usr/bin/env python3
"""Generate animated, dual-theme (dark & light) SVGs for Sachin's GitHub profile.

Outputs:
  assets/topology-dark.svg   (Speaking monochrome particle hologram hero)
  assets/topology-light.svg
  assets/projects-dark.svg   (Large futuristic 3D circular rotating project carousel)
  assets/projects-light.svg

Pure GitHub-safe SVG + SMIL animations (zero JavaScript, zero external fetches).
"""
import base64
import math
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
AVATAR_JPG = ASSETS_DIR / "sachin-avatar-mono.jpg"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "bg": "#040507",
        "panel": "#0b0e13",
        "card": "#10151c",
        "card_top": "#161d27",
        "pill": "#171d26",
        "border": "#242b36",
        "border_hi": "#415064",
        "ring": "#61dced",
        "ring_dim": "#1a2430",
        "dot": "#ffffff",
        "dot_opacity": "0.045",
        "ink": "#f4f4f6",
        "secondary": "#b2b8c4",
        "muted": "#7d8594",
        "cyan": "#61dced",
        "cyan_bg": "#0b2833",
        "silver": "#d4d4da",
        "silver_bg": "#1c1f26",
        "emerald": "#5eead4",
        "emerald_bg": "#092a25",
        "amber": "#f6bf73",
        "amber_bg": "#2b200a",
        "glow_opacity": "0.18",
    },
    "light": {
        "bg": "#f6f8fa",
        "panel": "#ffffff",
        "card": "#ffffff",
        "card_top": "#f8fafc",
        "pill": "#eef2f6",
        "border": "#d0d7de",
        "border_hi": "#8b98a9",
        "ring": "#0284c7",
        "ring_dim": "#cbd5e1",
        "dot": "#0f172a",
        "dot_opacity": "0.05",
        "ink": "#0f172a",
        "secondary": "#475569",
        "muted": "#64748b",
        "cyan": "#0284c7",
        "cyan_bg": "#e0f2fe",
        "silver": "#334155",
        "silver_bg": "#e2e8f0",
        "emerald": "#059669",
        "emerald_bg": "#d1fae5",
        "amber": "#b45309",
        "amber_bg": "#fef3c7",
        "glow_opacity": "0.12",
    },
}

ORBIT_PROJECTS = [
    {
        "name": "ArimaOps",
        "tag": "ADE · DESKTOP",
        "line": "One workspace for coding agents.",
        "meta": "Linux · macOS · Win",
        "accent": "cyan",
    },
    {
        "name": "Dot · Lab",
        "tag": "PRIVATE R&D",
        "line": "Private voice & hologram lab.",
        "meta": "Internal R&D",
        "accent": "silver",
    },
    {
        "name": "Korkai",
        "tag": "INTERVIEW PREP",
        "line": "391 DSA problems & AI mocks.",
        "meta": "Next.js · Supabase",
        "accent": "emerald",
    },
    {
        "name": "FinDot",
        "tag": "FINANCE · DATA",
        "line": "Live NSE risk & trade forensics.",
        "meta": "FastAPI · React",
        "accent": "amber",
    },
    {
        "name": "MalBro",
        "tag": "SECURITY · ML",
        "line": "Offline hybrid PE malware detector.",
        "meta": "98.0% TPR @ 1%",
        "accent": "cyan",
    },
    {
        "name": "RoleFit",
        "tag": "CAREER TOOL",
        "line": "Local-first ATS resume studio.",
        "meta": "TypeScript · Vite",
        "accent": "emerald",
    },
]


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


def avatar_data_uri() -> str:
    raw = AVATAR_JPG.read_bytes()
    return "data:image/jpeg;base64," + base64.b64encode(raw).decode("ascii")


def build_hero(theme: str, p: dict, uri: str) -> str:
    w, h = 1000, 280
    o = [
        "<defs>",
        f'<pattern id="dotgrid-{theme}" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="1.5" cy="1.5" r="1.0" fill="{p["dot"]}" fill-opacity="{p["dot_opacity"]}"/>'
        "</pattern>",
        f'<radialGradient id="hglow-{theme}" cx="13%" cy="50%" r="48%">'
        f'<stop offset="0%" stop-color="{p["cyan"]}" stop-opacity="{p["glow_opacity"]}"/>'
        f'<stop offset="100%" stop-color="{p["bg"]}" stop-opacity="0"/>'
        "</radialGradient>",
        f'<clipPath id="avclip-{theme}"><rect x="34" y="34" width="176" height="212" rx="16"/></clipPath>',
        f'<linearGradient id="scan-{theme}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>'
        f'<stop offset="50%" stop-color="#ffffff" stop-opacity="0.18"/>'
        f'<stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>'
        "</linearGradient>",
        "</defs>",
        # Outer frame
        f'<rect width="{w}" height="{h}" rx="18" fill="{p["bg"]}" stroke="{p["border"]}"/>',
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#dotgrid-{theme})"/>',
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#hglow-{theme})"/>',
        # Left speaking monochrome particle hologram frame
        f'<rect x="30" y="30" width="184" height="220" rx="19" fill="{p["panel"]}" stroke="{p["border_hi"]}"/>',
        f'<g clip-path="url(#avclip-{theme})">',
        f'<rect x="34" y="34" width="176" height="212" fill="#000000"/>',
        # Expanding SMIL speaking pulse rings around the hologram head
        f'<circle cx="122" cy="126" r="46" fill="none" stroke="#ffffff" stroke-width="1.0" opacity="0">'
        '<animate attributeName="r" values="48;96" dur="2.6s" repeatCount="indefinite"/>'
        '<animate attributeName="opacity" values="0.42;0" dur="2.6s" repeatCount="indefinite"/>'
        "</circle>",
        f'<circle cx="122" cy="126" r="46" fill="none" stroke="#ffffff" stroke-width="0.9" opacity="0">'
        '<animate attributeName="r" values="48;96" dur="2.6s" begin="1.3s" repeatCount="indefinite"/>'
        '<animate attributeName="opacity" values="0.34;0" dur="2.6s" begin="1.3s" repeatCount="indefinite"/>'
        "</circle>",
        f'<image href="{uri}" x="38" y="42" width="168" height="168" preserveAspectRatio="xMidYMid slice" opacity="0.98"/>',
        # Pure-white holographic scan sweep
        f'<rect x="34" y="34" width="176" height="36" fill="url(#scan-{theme})">'
        '<animate attributeName="y" values="0;246;0" dur="4.2s" repeatCount="indefinite"/>'
        "</rect>",
        # Active speaking indicator strip
        f'<rect x="34" y="214" width="176" height="32" fill="#050608" fill-opacity="0.90"/>',
        f'<circle cx="72" cy="230" r="3.6" fill="{p["emerald"]}">'
        '<animate attributeName="opacity" values="1;0.25;1" dur="1.1s" repeatCount="indefinite"/>'
        "</circle>",
        txt(84, 234, "SPEAKING", size=10.5, fill="#f4f4f6", font=MONO, weight=700, ls=1.1),
        "</g>",
        # Right intro panel
        f'<rect x="238" y="30" width="732" height="220" rx="16" fill="{p["panel"]}" stroke="{p["border"]}"/>',
        txt(266, 66, "SACHIN SELVARAJU  ·  RESEARCHER & BUILDER  ·  IP SEC LABS", size=11, fill=p["cyan"], font=MONO, weight=700, ls=1.1),
    ]

    # Wide animated 9-bar voice waveform visualizer at top-right
    bars = [
        (6, 22, 0.62), (16, 6, 0.54), (10, 26, 0.72), (22, 8, 0.58),
        (8, 28, 0.66), (24, 9, 0.60), (12, 24, 0.74), (18, 6, 0.56), (7, 19, 0.68),
    ]
    for i, (h_a, h_b, dur) in enumerate(bars):
        bx = 880 + i * 7.2
        o.append(
            f'<rect x="{bx:.1f}" y="58" width="3.6" height="{h_a}" rx="1.8" fill="{p["cyan"]}">'
            f'<animate attributeName="height" values="{h_a};{h_b};{h_a}" dur="{dur}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{76 - h_a / 2:.1f};{76 - h_b / 2:.1f};{76 - h_a / 2:.1f}" dur="{dur}s" repeatCount="indefinite"/>'
            "</rect>"
        )

    o.extend([
        txt(266, 110, "Hi, I'm Sachin.", size=32, fill=p["ink"], weight=700, ls=-0.7),
        # Speech bubble quote card
        f'<rect x="266" y="126" width="676" height="64" rx="11" fill="{p["card"]}" stroke="{p["border"]}"/>',
        f'<rect x="266" y="126" width="3.5" height="64" rx="1.75" fill="{p["cyan"]}"/>',
        txt(286, 152, "\"Whoa — hey! Yeah, I'm a floating head on my website now.\"", size=14, fill=p["ink"], weight=500),
        txt(286, 174, "\"I'm Sachin — I build AI tools at IP Sec Labs. Scroll down, I'm watching.\"", size=13.5, fill=p["secondary"], weight=400),
        # Action pills
        f'<rect x="266" y="206" width="318" height="28" rx="14" fill="{p["cyan_bg"]}" stroke="{p["cyan"]}" stroke-opacity="0.48"/>',
        txt(425, 224, "▶  Hear voice intro on sachinselvaraju.tech", size=11, fill=p["cyan"], font=MONO, weight=600, anchor="middle"),
        f'<rect x="734" y="206" width="208" height="28" rx="14" fill="{p["pill"]}" stroke="{p["border"]}"/>',
        txt(838, 224, "IP Sec Labs · Bengaluru", size=10.5, fill=p["secondary"], font=MONO, weight=500, anchor="middle"),
    ])

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="Sachin Selvaraju speaking monochrome hologram banner — IP Sec Labs">'
        + "".join(o)
        + "</svg>"
    )


def build_projects_orbit(theme: str, p: dict) -> str:
    w, h = 1000, 440
    cx, cy = 500.0, 210.0
    rx, ry = 362.0, 106.0
    cw, ch = 216.0, 108.0
    dur_s = 24.0
    steps = 24
    n = len(ORBIT_PROJECTS)

    o = [
        "<defs>",
        f'<pattern id="ogrid-{theme}" width="28" height="28" patternUnits="userSpaceOnUse">'
        f'<circle cx="1.5" cy="1.5" r="0.95" fill="{p["dot"]}" fill-opacity="{p["dot_opacity"]}"/>'
        "</pattern>",
        f'<radialGradient id="core-glow-{theme}" cx="50%" cy="56%" r="48%">'
        f'<stop offset="0%" stop-color="{p["cyan"]}" stop-opacity="{p["glow_opacity"]}"/>'
        f'<stop offset="100%" stop-color="{p["bg"]}" stop-opacity="0"/>'
        "</radialGradient>",
        f'<radialGradient id="spot-{theme}" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0%" stop-color="{p["cyan"]}" stop-opacity="0.22"/>'
        f'<stop offset="100%" stop-color="{p["bg"]}" stop-opacity="0"/>'
        "</radialGradient>",
        f'<linearGradient id="ring-grad-{theme}" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{p["ring_dim"]}"/>'
        f'<stop offset="50%" stop-color="{p["ring"]}" stop-opacity="0.82"/>'
        f'<stop offset="100%" stop-color="{p["ring_dim"]}"/>'
        "</linearGradient>",
        "</defs>",
        # Stage backdrop
        f'<rect width="{w}" height="{h}" rx="18" fill="{p["bg"]}" stroke="{p["border"]}"/>',
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#ogrid-{theme})"/>',
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#core-glow-{theme})"/>',
        # Header
        txt(32, 38, "SELECTED WORK  ·  3D ROTATING STAGE", size=11.5, fill=p["cyan"], font=MONO, weight=700, ls=1.3),
        txt(968, 38, "Click to explore on sachinselvaraju.tech →", size=11, fill=p["muted"], font=MONO, weight=500, anchor="end"),
        # Front spotlight glow pedestal
        f'<ellipse cx="{cx}" cy="{cy + ry + 16:.1f}" rx="230" ry="30" fill="url(#spot-{theme})"/>',
        # Perspective 3D orbital rings
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="url(#ring-grad-{theme})" stroke-width="1.5" stroke-dasharray="7 6" opacity="0.8"/>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="224" ry="64" fill="none" stroke="{p["border"]}" stroke-width="1.0" opacity="0.55"/>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="122" ry="32" fill="none" stroke="{p["cyan"]}" stroke-width="0.9" opacity="0.32"/>',
        # Center subtle core indicator
        f'<rect x="{cx - 72:.1f}" y="{cy - 22:.1f}" width="144" height="44" rx="22" fill="{p["panel"]}" stroke="{p["border_hi"]}"/>',
        f'<circle cx="{cx - 50:.1f}" cy="{cy:.1f}" r="3.8" fill="{p["cyan"]}">'
        '<animate attributeName="opacity" values="1;0.3;1" dur="2.0s" repeatCount="indefinite"/>'
        "</circle>",
        txt(cx + 8, cy + 4, "6 BUILDS · 3D", size=10.5, fill=p["ink"], font=MONO, weight=700, anchor="middle", ls=0.9),
    ]

    # 6 large futuristic orbiting project panels (252x122, scaling 0.62 back -> 1.12 front!)
    for idx, proj in enumerate(ORBIT_PROJECTS):
        accent_key = proj["accent"]
        accent = p[accent_key]
        accent_bg = p[f"{accent_key}_bg"]
        base_angle = (2.0 * math.pi * idx) / n

        tx_vals, sc_vals, op_vals, key_times = [], [], [], []
        for k in range(steps + 1):
            frac = k / steps
            theta = base_angle + 2.0 * math.pi * frac
            x = cx + rx * math.cos(theta)
            y = cy + ry * math.sin(theta)
            depth = (math.sin(theta) + 1.0) / 2.0  # 0 = rear arc, 1 = front spotlight
            scale = 0.62 + 0.50 * depth            # 0.62 .. 1.12
            opacity = 0.24 + 0.76 * (depth ** 1.6) # strong 3D foreground spotlight fade
            tx_vals.append(f"{x:.1f} {y:.1f}")
            sc_vals.append(f"{scale:.3f}")
            op_vals.append(f"{opacity:.3f}")
            key_times.append(f"{frac:.4f}")

        t_str = ";".join(tx_vals)
        s_str = ";".join(sc_vals)
        o_str = ";".join(op_vals)
        kt_str = ";".join(key_times)
        init_x = cx + rx * math.cos(base_angle)
        init_y = cy + ry * math.sin(base_angle)

        o.append(
            f'<g transform="translate({init_x:.1f} {init_y:.1f})">'
            f'<animateTransform attributeName="transform" type="translate" values="{t_str}" '
            f'keyTimes="{kt_str}" dur="{dur_s:.1f}s" repeatCount="indefinite"/>'
            f'<g>'
            f'<animateTransform attributeName="transform" type="scale" values="{s_str}" '
            f'keyTimes="{kt_str}" dur="{dur_s:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="{o_str}" '
            f'keyTimes="{kt_str}" dur="{dur_s:.1f}s" repeatCount="indefinite"/>'
            # Panel shell
            f'<rect x="{-cw/2:.1f}" y="{-ch/2:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="15" '
            f'fill="{p["card"]}" stroke="{p["border_hi"]}" stroke-width="1.2"/>'
            f'<rect x="{-cw/2:.1f}" y="{-ch/2:.1f}" width="{cw:.1f}" height="32" rx="15" fill="{p["card_top"]}"/>'
            f'<rect x="{-cw/2:.1f}" y="{-ch/2 + 20:.1f}" width="{cw:.1f}" height="12" fill="{p["card_top"]}"/>'
            f'<rect x="{-cw/2:.1f}" y="{-ch/2:.1f}" width="{cw:.1f}" height="3.5" rx="1.75" fill="{accent}"/>'
            # Tag pill inside top bar
            f'<rect x="{-cw/2 + 12:.1f}" y="{-ch/2 + 8:.1f}" width="104" height="17" rx="4" fill="{accent_bg}"/>'
            + txt(-cw / 2 + 64, -ch / 2 + 20, proj["tag"], size=8.4, fill=accent, font=MONO, weight=700, anchor="middle")
            + txt(cw / 2 - 12, -ch / 2 + 20, f"0{idx + 1} / 0{n}", size=9.0, fill=p["muted"], font=MONO, weight=600, anchor="end")
            # Title + crisp 1-line description + footer meta
            + txt(-cw / 2 + 14, -2, proj["name"], size=18.5, fill=p["ink"], weight=700, ls=-0.4)
            + txt(-cw / 2 + 14, 17, proj["line"], size=9.8, fill=p["secondary"], weight=400)
            + f'<line x1="{-cw/2 + 14:.1f}" y1="29" x2="{cw/2 - 14:.1f}" y2="29" stroke="{p["border"]}" stroke-width="1"/>'
            + txt(-cw / 2 + 14, 44, proj["meta"], size=9.5, fill=accent, font=MONO, weight=600)
            + txt(cw / 2 - 14, 44, "VIEW →", size=9.0, fill=p["muted"], font=MONO, weight=600, anchor="end")
            + "</g></g>"
        )

    # Bottom footer label
    o.append(txt(cx, h - 18, "ArimaOps  ·  Dot (Private Lab)  ·  Korkai  ·  FinDot  ·  MalBro  ·  RoleFit", size=11, fill=p["muted"], font=MONO, weight=500, anchor="middle"))

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="Large futuristic 3D circular rotating panel showcasing ArimaOps, Dot Private Lab, Korkai, FinDot, MalBro, and RoleFit">'
        + "".join(o)
        + "</svg>"
    )


def main():
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    uri = avatar_data_uri()
    for theme, palette in THEMES.items():
        (ASSETS_DIR / f"topology-{theme}.svg").write_text(build_hero(theme, palette, uri), encoding="utf-8")
        (ASSETS_DIR / f"projects-{theme}.svg").write_text(build_projects_orbit(theme, palette), encoding="utf-8")
    print("generated 4 animated SVGs (speaking avatar hero + large 3D rotating panel carousel)")


if __name__ == "__main__":
    main()
