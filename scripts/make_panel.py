#!/usr/bin/env python3
"""Generate animated, dual-theme (dark & light) SVGs for Sachin's GitHub profile.

Outputs:
  assets/topology-dark.svg   (Monochrome Sachin avatar + voice intro card)
  assets/topology-light.svg
  assets/projects-dark.svg   (3D circular orbital animated project screen)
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
        "bg": "#050608",
        "panel": "#0c0f14",
        "card": "#11161d",
        "pill": "#181e27",
        "border": "#262d38",
        "border_hi": "#3f4c5e",
        "ring": "#61dced",
        "ring_dim": "#1e2a36",
        "dot": "#ffffff",
        "dot_opacity": "0.05",
        "ink": "#f4f4f6",
        "secondary": "#b2b8c4",
        "muted": "#7d8594",
        "cyan": "#61dced",
        "cyan_bg": "#0b2833",
        "silver": "#d4d4da",
        "silver_bg": "#1d1f26",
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
        "pill": "#eef2f6",
        "border": "#d0d7de",
        "border_hi": "#9aa6b5",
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
    {"name": "ArimaOps", "tag": "ADE · DESKTOP", "meta": "Linux · macOS · Win", "accent": "cyan"},
    {"name": "Dot · Lab", "tag": "PRIVATE R&D", "meta": "Voice & Avatar Test", "accent": "silver"},
    {"name": "Korkai", "tag": "WEB · NEXT.JS", "meta": "391 DSA · 22 Courses", "accent": "emerald"},
    {"name": "FinDot", "tag": "FINANCE · DATA", "meta": "NSE Risk & Academy", "accent": "amber"},
    {"name": "MalBro", "tag": "SECURITY · ML", "meta": "98.0% TPR @ 1% FPR", "accent": "cyan"},
    {"name": "RoleFit", "tag": "LOCAL · REACT", "meta": "Private ATS Studio", "accent": "emerald"},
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
    w, h = 1000, 268
    o = [
        "<defs>",
        f'<pattern id="dotgrid-{theme}" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="1.5" cy="1.5" r="1.0" fill="{p["dot"]}" fill-opacity="{p["dot_opacity"]}"/>'
        "</pattern>",
        f'<radialGradient id="hglow-{theme}" cx="15%" cy="50%" r="48%">'
        f'<stop offset="0%" stop-color="{p["cyan"]}" stop-opacity="{p["glow_opacity"]}"/>'
        f'<stop offset="100%" stop-color="{p["bg"]}" stop-opacity="0"/>'
        "</radialGradient>",
        f'<clipPath id="avclip-{theme}"><rect x="34" y="38" width="164" height="192" rx="16"/></clipPath>',
        f'<linearGradient id="scan-{theme}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{p["cyan"]}" stop-opacity="0"/>'
        f'<stop offset="50%" stop-color="{p["cyan"]}" stop-opacity="0.32"/>'
        f'<stop offset="100%" stop-color="{p["cyan"]}" stop-opacity="0"/>'
        "</linearGradient>",
        "</defs>",
        # Background frame
        f'<rect width="{w}" height="{h}" rx="18" fill="{p["bg"]}" stroke="{p["border"]}"/>',
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#dotgrid-{theme})"/>',
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#hglow-{theme})"/>',
        # Left monochrome avatar hologram frame
        f'<rect x="30" y="34" width="172" height="200" rx="19" fill="{p["panel"]}" stroke="{p["border_hi"]}"/>',
        f'<g clip-path="url(#avclip-{theme})">',
        f'<rect x="34" y="38" width="164" height="192" fill="#000000"/>',
        f'<image href="{uri}" x="34" y="44" width="164" height="164" preserveAspectRatio="xMidYMid slice" opacity="0.95"/>',
        # Subtle scanline sweep
        f'<rect x="34" y="38" width="164" height="36" fill="url(#scan-{theme})">'
        '<animate attributeName="y" values="6;220;6" dur="4.2s" repeatCount="indefinite"/>'
        "</rect>",
        # Bottom caption strip inside avatar frame
        f'<rect x="34" y="198" width="164" height="32" fill="#050608" fill-opacity="0.88"/>',
        f'<circle cx="52" cy="214" r="3.5" fill="{p["emerald"]}">'
        '<animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>'
        "</circle>",
        txt(62, 218, "SACHIN · AVATAR", size=10, fill="#d4d4da", font=MONO, weight=600, ls=0.8),
        "</g>",
        # Right intro panel
        f'<rect x="228" y="34" width="742" height="200" rx="16" fill="{p["panel"]}" stroke="{p["border"]}"/>',
        # Eyebrow + live animated waveform equalizer
        txt(256, 68, "SACHIN SELVARAJU  ·  SYSTEMS BUILDER & ENGINEER", size=11, fill=p["cyan"], font=MONO, weight=700, ls=1.2),
    ]

    # Animated equalizer bars at top-right of panel
    for i, (h_a, h_b, dur) in enumerate([(6, 18, 0.72), (16, 5, 0.64), (8, 20, 0.80), (14, 6, 0.68), (5, 16, 0.76)]):
        bx = 902 + i * 7
        o.append(
            f'<rect x="{bx}" y="58" width="3.5" height="{h_a}" rx="1.75" fill="{p["cyan"]}">'
            f'<animate attributeName="height" values="{h_a};{h_b};{h_a}" dur="{dur}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{72 - h_a};{72 - h_b};{72 - h_a}" dur="{dur}s" repeatCount="indefinite"/>'
            "</rect>"
        )

    o.extend([
        # Big greeting
        txt(256, 108, "Hi, I'm Sachin.", size=30, fill=p["ink"], weight=700, ls=-0.6),
        # Speech bubble card
        f'<rect x="256" y="122" width="686" height="58" rx="10" fill="{p["card"]}" stroke="{p["border"]}"/>',
        f'<rect x="256" y="122" width="3.5" height="58" rx="1.75" fill="{p["cyan"]}"/>',
        txt(274, 146, "\"I design, test, and ship real software systems — from local-first AI developer", size=13.5, fill=p["ink"], weight=500),
        txt(274, 166, "environments to offline security tools. Notable builds are orbiting below.\"", size=13.5, fill=p["secondary"], weight=400),
        # Bottom pills
        f'<rect x="256" y="194" width="308" height="26" rx="13" fill="{p["cyan_bg"]}" stroke="{p["cyan"]}" stroke-opacity="0.45"/>',
        txt(410, 211, "▶  Hear voice intro on sachinselvaraju.tech", size=11, fill=p["cyan"], font=MONO, weight=600, anchor="middle"),
        f'<rect x="742" y="194" width="200" height="26" rx="13" fill="{p["pill"]}" stroke="{p["border"]}"/>',
        txt(842, 211, "Bengaluru · Open to roles", size=10.5, fill=p["secondary"], font=MONO, weight=500, anchor="middle"),
    ])

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="Sachin Selvaraju monochrome avatar introducing shipped systems">'
        + "".join(o)
        + "</svg>"
    )


def build_projects_orbit(theme: str, p: dict) -> str:
    w, h = 1000, 356
    cx, cy = 500.0, 184.0
    rx, ry = 352.0, 82.0
    cw, ch = 174.0, 76.0
    dur_s = 24.0
    steps = 24
    n = len(ORBIT_PROJECTS)

    o = [
        "<defs>",
        f'<pattern id="ogrid-{theme}" width="28" height="28" patternUnits="userSpaceOnUse">'
        f'<circle cx="1.5" cy="1.5" r="0.9" fill="{p["dot"]}" fill-opacity="{p["dot_opacity"]}"/>'
        "</pattern>",
        f'<radialGradient id="core-glow-{theme}" cx="50%" cy="52%" r="42%">'
        f'<stop offset="0%" stop-color="{p["cyan"]}" stop-opacity="{p["glow_opacity"]}"/>'
        f'<stop offset="100%" stop-color="{p["bg"]}" stop-opacity="0"/>'
        "</radialGradient>",
        f'<linearGradient id="ring-grad-{theme}" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{p["ring_dim"]}"/>'
        f'<stop offset="50%" stop-color="{p["ring"]}" stop-opacity="0.75"/>'
        f'<stop offset="100%" stop-color="{p["ring_dim"]}"/>'
        "</linearGradient>",
        "</defs>",
        # Stage background
        f'<rect width="{w}" height="{h}" rx="18" fill="{p["bg"]}" stroke="{p["border"]}"/>',
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#ogrid-{theme})"/>',
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#core-glow-{theme})"/>',
        # Header bar
        txt(30, 36, "SHIPPED SYSTEMS  ·  3D ORBITAL SHOWCASE", size=11, fill=p["cyan"], font=MONO, weight=700, ls=1.3),
        txt(970, 36, "Click to explore live apps & repos →", size=11, fill=p["muted"], font=MONO, weight=500, anchor="end"),
        # Back-half perspective ellipses (3D orbital track)
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="url(#ring-grad-{theme})" stroke-width="1.4" stroke-dasharray="6 6" opacity="0.75"/>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="238" ry="50" fill="none" stroke="{p["border"]}" stroke-width="1" opacity="0.55"/>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="126" ry="26" fill="none" stroke="{p["cyan"]}" stroke-width="0.9" opacity="0.3"/>',
        # Subtle axis ticks for holographic depth
        f'<line x1="{cx - rx - 30}" y1="{cy}" x2="{cx + rx + 30}" y2="{cy}" stroke="{p["border"]}" stroke-width="0.8" opacity="0.35"/>',
        # Central 3D holographic core
        f'<g>',
        f'<rect x="{cx - 78:.1f}" y="{cy - 28:.1f}" width="156" height="56" rx="14" fill="{p["panel"]}" stroke="{p["cyan"]}" stroke-opacity="0.55"/>',
        f'<circle cx="{cx - 56:.1f}" cy="{cy:.1f}" r="4" fill="{p["cyan"]}">'
        '<animate attributeName="opacity" values="1;0.3;1" dur="2.2s" repeatCount="indefinite"/>'
        "</circle>",
        txt(cx + 8, cy - 4, "6 NOTABLE BUILDS", size=10.5, fill=p["ink"], font=MONO, weight=700, anchor="middle", ls=0.8),
        txt(cx + 8, cy + 14, "3D ORBIT · LIVE", size=9.5, fill=p["cyan"], font=MONO, weight=500, anchor="middle", ls=0.9),
        "</g>",
    ]

    # 6 orbiting project cards with SMIL translate + scale + opacity depth curve
    for idx, proj in enumerate(ORBIT_PROJECTS):
        accent_key = proj["accent"]
        accent = p[accent_key]
        accent_bg = p[f"{accent_key}_bg"]
        base_angle = (2.0 * math.pi * idx) / n

        tx_vals = []
        sc_vals = []
        op_vals = []
        key_times = []
        for k in range(steps + 1):
            frac = k / steps
            theta = base_angle + 2.0 * math.pi * frac
            x = cx + rx * math.cos(theta)
            y = cy + ry * math.sin(theta)
            depth = (math.sin(theta) + 1.0) / 2.0  # 0 = back, 1 = front
            scale = 0.72 + 0.34 * depth            # 0.72 .. 1.06
            opacity = 0.48 + 0.52 * depth          # 0.48 .. 1.00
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
            # Card body centered at (0,0)
            f'<rect x="{-cw/2:.1f}" y="{-ch/2:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="12" '
            f'fill="{p["card"]}" stroke="{p["border_hi"]}"/>'
            f'<rect x="{-cw/2:.1f}" y="{-ch/2:.1f}" width="{cw:.1f}" height="3" rx="1.5" fill="{accent}"/>'
            # Badge pill
            f'<rect x="{-cw/2 + 12:.1f}" y="{-ch/2 + 11:.1f}" width="92" height="17" rx="4" fill="{accent_bg}"/>'
            + txt(-cw / 2 + 58, -ch / 2 + 23, proj["tag"], size=8.5, fill=accent, font=MONO, weight=700, anchor="middle")
            # Project title & short meta
            + txt(-cw / 2 + 12, 8, proj["name"], size=15.5, fill=p["ink"], weight=700)
            + txt(-cw / 2 + 12, 26, proj["meta"], size=10.5, fill=p["secondary"], font=MONO, weight=400)
            # Orbit index marker
            + txt(cw / 2 - 12, 26, f"0{idx + 1}", size=9.5, fill=p["muted"], font=MONO, weight=600, anchor="end")
            + "</g></g>"
        )

    # Bottom caption line
    o.append(txt(cx, h - 18, "ArimaOps  ·  Dot (Private Lab)  ·  Korkai  ·  FinDot  ·  MalBro  ·  RoleFit", size=10.5, fill=p["muted"], font=MONO, weight=500, anchor="middle"))

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="3D circular orbital showcase of shipped projects: ArimaOps, Dot Private Lab, Korkai, FinDot, MalBro, and RoleFit">'
        + "".join(o)
        + "</svg>"
    )


def main():
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    uri = avatar_data_uri()
    for theme, palette in THEMES.items():
        (ASSETS_DIR / f"topology-{theme}.svg").write_text(build_hero(theme, palette, uri), encoding="utf-8")
        (ASSETS_DIR / f"projects-{theme}.svg").write_text(build_projects_orbit(theme, palette), encoding="utf-8")
    print("generated 4 animated SVGs (avatar hero + 3D circular orbital projects in dark and light)")


if __name__ == "__main__":
    main()
