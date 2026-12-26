#!/usr/bin/env python3
"""Generate one 128x128 smiley face PNG per shipped theme.

Each theme gets a distinct facial expression rendered with PIL primitives,
colored to evoke that theme's signature palette. Output goes to
`examples/lcd/<theme-name>.png` and is used by the LCD demo script.

Run from the repository root:

    uv run python scripts/generate_smileys.py
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from PIL import Image, ImageDraw

if TYPE_CHECKING:
    from collections.abc import Callable

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = REPO_ROOT / "examples" / "lcd"
SIZE = 128

# Each theme: (face_fill, feature_color, bg_color, expression)
THEMES: dict[str, tuple[str, str, str, str]] = {
    "groups-basic": ("#ffe000", "#000000", "#003090", "classic"),
    "groups-alt": ("#ffcc44", "#3a1f5d", "#0a0a14", "happy"),
    "groups-solarized": ("#fdf6e3", "#073642", "#002b36", "neutral"),
    "groups-nord": ("#88c0d0", "#2e3440", "#1a1f2a", "sleepy"),
    "groups-gruvbox": ("#fabd2f", "#3c3836", "#282828", "tongue"),
    "groups-dracula": ("#bd93f9", "#282a36", "#191a21", "sly"),
    "groups-cyberpunk": ("#ff00ff", "#00ffff", "#0a0014", "cool"),
    "groups-monokai": ("#a6e22e", "#272822", "#191919", "grin"),
    "groups-rainbow": ("#ffd000", "#202020", "#000000", "heart_eyes"),
    "rows-pastel-turquoise": ("#00f0dc", "#ff5078", "#0a1a1c", "wink"),
    "rows-pastel-sunset": ("#ff6600", "#3c3cc8", "#1a0e00", "surprised"),
    "rows-pastel-ocean": ("#3399cc", "#ffa050", "#001020", "kiss"),
    "rows-pastel-forest": ("#96c86e", "#dc9028", "#101a08", "angel"),
    "rows-stealth": ("#5a3010", "#231408", "#080404", "sleepy"),
}


def _heart(d: ImageDraw.ImageDraw, cx: int, cy: int, r: int, color: str) -> None:
    d.ellipse((cx - r, cy - r, cx, cy), fill=color)
    d.ellipse((cx, cy - r, cx + r, cy), fill=color)
    d.polygon([(cx - r, cy - 1), (cx + r, cy - 1), (cx, cy + r + 2)], fill=color)


def _zs(d: ImageDraw.ImageDraw, color: str) -> None:
    # Two stacked "Z" glyphs as line segments in the top-right corner.
    for ox, oy, s in ((86, 14, 10), (102, 28, 7)):
        d.line((ox, oy, ox + s, oy), fill=color, width=2)
        d.line((ox + s, oy, ox, oy + s), fill=color, width=2)
        d.line((ox, oy + s, ox + s, oy + s), fill=color, width=2)


def _dot_eye(d: ImageDraw.ImageDraw, cx: int, cy: int, r: int, color: str) -> None:
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color)


def _closed_eye(d: ImageDraw.ImageDraw, cx: int, cy: int, r: int, color: str) -> None:
    d.line((cx - r, cy, cx + r, cy), fill=color, width=4)


def _arc_eye(d: ImageDraw.ImageDraw, cx: int, cy: int, r: int, color: str) -> None:
    """^ shape — happy closed eye."""
    d.arc((cx - r, cy - r, cx + r, cy + r), 200, 340, fill=color, width=4)


def _smile(d: ImageDraw.ImageDraw, color: str, width: int = 4) -> None:
    d.arc((36, 60, 92, 100), 0, 180, fill=color, width=width)


_LE_X, _RE_X, _EYE_Y, _EYE_R = 42, 86, 52, 7


def _draw_classic(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    del face
    _dot_eye(d, _LE_X, _EYE_Y, _EYE_R, feature)
    _dot_eye(d, _RE_X, _EYE_Y, _EYE_R, feature)
    _smile(d, feature)


def _draw_wink(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    del face
    _dot_eye(d, _LE_X, _EYE_Y, _EYE_R, feature)
    _closed_eye(d, _RE_X, _EYE_Y, _EYE_R, feature)
    _smile(d, feature)


def _draw_grin(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    _dot_eye(d, _LE_X, _EYE_Y, _EYE_R, feature)
    _dot_eye(d, _RE_X, _EYE_Y, _EYE_R, feature)
    d.rounded_rectangle((36, 76, 92, 104), radius=10, fill=feature)
    d.line((36, 84, 92, 84), fill=face, width=2)


def _draw_surprised(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    del face
    _dot_eye(d, _LE_X, _EYE_Y, _EYE_R, feature)
    _dot_eye(d, _RE_X, _EYE_Y, _EYE_R, feature)
    d.ellipse((54, 76, 74, 100), fill=feature)


def _draw_tongue(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    del face
    _dot_eye(d, _LE_X, _EYE_Y, _EYE_R, feature)
    _dot_eye(d, _RE_X, _EYE_Y, _EYE_R, feature)
    _smile(d, feature)
    d.rounded_rectangle((56, 86, 74, 108), radius=6, fill="#ff5577")


def _draw_cool(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    del face
    d.rectangle((22, 48, 106, 56), fill=feature)
    d.ellipse((24, 42, 56, 64), fill=feature)
    d.ellipse((72, 42, 104, 64), fill=feature)
    _smile(d, feature)


def _draw_happy(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    del face
    _arc_eye(d, _LE_X, _EYE_Y, 12, feature)
    _arc_eye(d, _RE_X, _EYE_Y, 12, feature)
    _smile(d, feature)


def _draw_heart_eyes(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    del face
    _heart(d, _LE_X, _EYE_Y, 10, feature)
    _heart(d, _RE_X, _EYE_Y, 10, feature)
    _smile(d, feature)


def _draw_sly(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    del face
    _closed_eye(d, _LE_X, _EYE_Y, _EYE_R, feature)
    _closed_eye(d, _RE_X, _EYE_Y, _EYE_R, feature)
    d.arc((52, 70, 96, 100), 0, 180, fill=feature, width=4)


def _draw_sleepy(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    del face
    _closed_eye(d, _LE_X, _EYE_Y, _EYE_R, feature)
    _closed_eye(d, _RE_X, _EYE_Y, _EYE_R, feature)
    d.arc((50, 78, 78, 94), 0, 180, fill=feature, width=3)
    _zs(d, feature)


def _draw_angel(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    del face
    d.ellipse((38, 4, 90, 18), outline="#ffe080", width=3)
    _dot_eye(d, _LE_X, _EYE_Y, _EYE_R, feature)
    _dot_eye(d, _RE_X, _EYE_Y, _EYE_R, feature)
    _smile(d, feature)


def _draw_neutral(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    del face
    _dot_eye(d, _LE_X, _EYE_Y, _EYE_R, feature)
    _dot_eye(d, _RE_X, _EYE_Y, _EYE_R, feature)
    d.line((40, 86, 88, 86), fill=feature, width=4)


def _draw_kiss(d: ImageDraw.ImageDraw, face: str, feature: str) -> None:
    del face
    _arc_eye(d, _LE_X, _EYE_Y, 10, feature)
    _arc_eye(d, _RE_X, _EYE_Y, 10, feature)
    _heart(d, 64, 88, 10, feature)


_EXPRESSIONS: dict[str, Callable[[ImageDraw.ImageDraw, str, str], None]] = {
    "classic": _draw_classic,
    "wink": _draw_wink,
    "grin": _draw_grin,
    "surprised": _draw_surprised,
    "tongue": _draw_tongue,
    "cool": _draw_cool,
    "happy": _draw_happy,
    "heart_eyes": _draw_heart_eyes,
    "sly": _draw_sly,
    "sleepy": _draw_sleepy,
    "angel": _draw_angel,
    "neutral": _draw_neutral,
    "kiss": _draw_kiss,
}


def draw_smiley(expr: str, face: str, feature: str, bg: str) -> Image.Image:
    img = Image.new("RGB", (SIZE, SIZE), bg)
    d = ImageDraw.Draw(img)
    pad = 6
    d.ellipse((pad, pad, SIZE - pad, SIZE - pad), fill=face)

    handler = _EXPRESSIONS.get(expr)
    if handler is None:
        msg = f"unknown expression {expr!r}"
        raise ValueError(msg)
    handler(d, face, feature)
    return img


def _draw_rr_glyph(d: ImageDraw.ImageDraw, x: int, y: int, color: str, width: int = 4) -> None:
    """Draw a bold geometric 'R' glyph in a 22x30 box starting at (x, y)."""
    d.line((x, y, x, y + 30), fill=color, width=width)
    d.line((x, y + 2, x + 14, y + 2), fill=color, width=width)
    d.line((x, y + 16, x + 14, y + 16), fill=color, width=width)
    d.arc((x + 6, y, x + 22, y + 18), 270, 90, fill=color, width=width)
    d.line((x + 10, y + 16, x + 21, y + 30), fill=color, width=width)


def _render_rr_dusk() -> Image.Image:
    """Hickston Dusk & UFO: sunset rust sky, barn/silo silhouette, alien tractor beam."""
    img = Image.new("RGB", (SIZE, SIZE), "#140c24")
    d = ImageDraw.Draw(img)

    # Dusk sky gradient from deep indigo-violet through burnt rust to amber horizon
    horizon = 98
    mid = 0.5
    for y in range(horizon):
        t = y / horizon
        if t < mid:
            u = t / mid
            r = int(20 + (82 - 20) * u)
            g = int(12 + (24 - 12) * u)
            b = int(38 + (16 - 38) * u)
        else:
            u = (t - mid) / (1.0 - mid)
            r = int(82 + (216 - 82) * u)
            g = int(24 + (92 - 24) * u)
            b = int(16 + (12 - 16) * u)
        d.line((0, y, SIZE - 1, y), fill=(r, g, b))

    # Stars in upper dusk sky
    for sx, sy in ((14, 12), (28, 22), (104, 10), (116, 26), (92, 18), (18, 36)):
        d.rectangle((sx, sy, sx + 1, sy + 1), fill="#ffe8c0")

    # Alien green tractor beam cone descending from the hovering saucer
    d.polygon([(54, 40), (74, 40), (96, 108), (32, 108)], fill="#164210")
    d.polygon([(58, 40), (70, 40), (86, 108), (42, 108)], fill="#248414")
    d.polygon([(62, 40), (66, 40), (74, 108), (54, 108)], fill="#39ff14")
    for by in (54, 70, 86):
        w = int(8 + (by - 40) * 0.36)
        d.arc((64 - w, by - 4, 64 + w, by + 6), 0, 180, fill="#aaff88", width=2)

    # Classic B-movie flying saucer
    d.pieslice(((48, 16), (80, 40)), 180, 360, fill="#64ffda", outline="#b8fff0")
    d.ellipse((32, 28, 96, 44), fill="#788898", outline="#c8d8e8")
    d.arc((34, 30, 94, 44), 0, 180, fill="#384452", width=3)
    for lx, col in (
        (40, "#39ff14"),
        (52, "#ffff00"),
        (64, "#39ff14"),
        (76, "#ffff00"),
        (88, "#39ff14"),
    ):
        d.ellipse((lx - 2, 34, lx + 2, 38), fill=col)

    # Dark ground, barn + silo silhouette on left, fence on right
    d.rectangle((0, horizon, SIZE - 1, SIZE - 1), fill="#120804")
    # Silo
    d.rectangle((4, 64, 16, horizon + 4), fill="#1a0a04")
    d.pieslice(((4, 58), (16, 70)), 180, 360, fill="#1a0a04")
    # Barn
    d.polygon([(14, 78), (28, 66), (42, 78), (42, horizon + 4), (14, horizon + 4)], fill="#200b04")
    d.rectangle((25, 76, 31, 82), fill="#ffa000")
    # Fence posts & rails on right
    for fx in (94, 106, 118):
        d.rectangle((fx, 86, fx + 3, horizon + 2), fill="#1c0a04")
    d.line((92, 90, 124, 90), fill="#1c0a04", width=2)
    d.line((92, 95, 124, 95), fill="#1c0a04", width=2)

    return img


def _render_rr_neon() -> Image.Image:
    """Route 66 Motel Neon: midnight sky, glowing neon shield with RR & tiny UFO."""
    img = Image.new("RGB", (SIZE, SIZE), "#090c1c")
    d = ImageDraw.Draw(img)

    # Subtle stars + dark desert horizon
    for sx, sy in ((12, 14), (24, 28), (108, 42), (118, 22), (16, 62), (114, 74)):
        d.point((sx, sy), fill="#6078a8")
    d.polygon(
        [(0, 108), (18, 96), (34, 104), (96, 104), (110, 94), (127, 102), (127, 127), (0, 127)],
        fill="#121428",
    )

    # Outer hot-pink neon highway shield frame
    shield = [
        (30, 22),
        (98, 22),
        (106, 34),
        (100, 50),
        (106, 72),
        (96, 98),
        (64, 114),
        (32, 98),
        (22, 72),
        (28, 50),
        (22, 34),
    ]
    d.polygon(shield, fill="#0e122a", outline="#6e0e40")
    d.line([*shield, shield[0]], fill="#ff2e97", width=3)

    # Inner turquoise neon divider + border accent
    d.line((30, 42, 98, 42), fill="#26c6da", width=3)
    d.line((34, 32, 94, 32), fill="#64ffda", width=2)

    # Bold tungsten-amber 'RR' neon lettering inside the shield
    _draw_rr_glyph(d, 37, 54, "#c85800", width=6)
    _draw_rr_glyph(d, 37, 54, "#ffb830", width=3)
    _draw_rr_glyph(d, 69, 54, "#c85800", width=6)
    _draw_rr_glyph(d, 69, 54, "#ffb830", width=3)

    # Tiny toxic alien-green UFO zipping past the top-right corner
    d.pieslice(((96, 6), (112, 16)), 180, 360, fill="#64ffda")
    d.ellipse((88, 11, 120, 19), fill="#39ff14")
    d.line((92, 15, 116, 15), fill="#090c1c", width=1)

    return img


def _render_rr_tactical() -> Image.Image:
    """Dark-Room Tactical: pure black, dim radar reticle, low-glare UFO & RR mark."""
    img = Image.new("RGB", (SIZE, SIZE), "#000000")
    d = ImageDraw.Draw(img)

    # Dim green radar rings and crosshair
    cx, cy = 64, 44
    for r in (16, 28, 38):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline="#0c3408", width=1)
    d.line((cx - 42, cy, cx - 10, cy), fill="#12480c", width=1)
    d.line((cx + 10, cy, cx + 42, cy), fill="#12480c", width=1)
    d.line((cx, cy - 42, cx, cy - 10), fill="#12480c", width=1)
    d.line((cx, cy + 10, cx, cy + 42), fill="#12480c", width=1)

    # Low-glare UFO blip in reticle center
    d.pieslice(((cx - 12, cy - 12), (cx + 12, cy + 4)), 180, 360, fill="#206858")
    d.ellipse((cx - 24, cy - 4, cx + 24, cy + 8), fill="#186010", outline="#2ea818")
    for lx in (cx - 14, cx, cx + 14):
        d.ellipse((lx - 2, cy, lx + 2, cy + 4), fill="#38c818")

    # Subtle low-glare amber 'RR' badge and denim/rust tactical pips at bottom
    _draw_rr_glyph(d, 38, 92, "#783c08", width=3)
    _draw_rr_glyph(d, 68, 92, "#783c08", width=3)
    d.rectangle((16, 104, 24, 110), fill="#1e4090")
    d.rectangle((104, 104, 112, 110), fill="#681c08")

    return img


def _draw_trefoil(
    d: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    radius: int,
    fg: str,
    bg: str,
) -> None:
    """Draw a classic 3-blade radioactive trefoil centered at (cx, cy)."""
    outer = ((cx - radius, cy - radius), (cx + radius, cy + radius))
    for start, end in ((180, 240), (300, 360), (60, 120)):
        d.pieslice(outer, start, end, fill=fg)
    gap = max(6, radius // 3)
    dot = max(3, radius // 5)
    d.ellipse((cx - gap, cy - gap, cx + gap, cy + gap), fill=bg)
    d.ellipse((cx - dot, cy - dot, cx + dot, cy + dot), fill=fg)


def _draw_blood_drop(
    d: ImageDraw.ImageDraw,
    cx: int,
    top_y: int,
    width: int,
    height: int,
    fill: str,
    glint: str | None = None,
) -> None:
    """Draw a pointed blood drop centered horizontally at cx."""
    r = width // 2
    bulge_y = top_y + height - r
    d.ellipse((cx - r, bulge_y - r, cx + r, bulge_y + r), fill=fill)
    d.polygon([(cx, top_y), (cx - r + 1, bulge_y - 2), (cx + r - 1, bulge_y - 2)], fill=fill)
    if glint is not None:
        d.arc(
            (cx - r + 4, bulge_y - r + 4, cx + r - 4, bulge_y + r - 4),
            120,
            185,
            fill=glint,
            width=3,
        )


def _draw_d_glyph(d: ImageDraw.ImageDraw, x: int, y: int, color: str, width: int = 3) -> None:
    """Draw a geometric 'D' glyph in a 20x26 box starting at (x, y)."""
    d.line((x, y, x, y + 26), fill=color, width=width)
    d.line((x, y + 1, x + 10, y + 1), fill=color, width=width)
    d.line((x, y + 25, x + 10, y + 25), fill=color, width=width)
    d.arc((x + 2, y, x + 20, y + 26), 270, 90, fill=color, width=width)


def _draw_n_glyph(d: ImageDraw.ImageDraw, x: int, y: int, color: str, width: int = 3) -> None:
    """Draw a geometric 'N' glyph in a 20x26 box starting at (x, y)."""
    d.line((x, y, x, y + 26), fill=color, width=width)
    d.line((x, y + 2, x + 18, y + 24), fill=color, width=width)
    d.line((x + 18, y, x + 18, y + 26), fill=color, width=width)


def _render_duke_hollywood() -> Image.Image:
    """L.A. Meltdown: fiery skyline dusk + bold nuclear hazard trefoil emblem."""
    img = Image.new("RGB", (SIZE, SIZE), "#180806")
    d = ImageDraw.Draw(img)

    # Fiery LA meltdown sky gradient
    horizon = 102
    mid = 0.55
    for y in range(horizon):
        t = y / horizon
        if t < mid:
            u = t / mid
            r = int(28 + (140 - 28) * u)
            g = int(8 + (24 - 8) * u)
            b = int(10 + (6 - 10) * u)
        else:
            u = (t - mid) / (1.0 - mid)
            r = int(140 + (235 - 140) * u)
            g = int(24 + (116 - 24) * u)
            b = int(6 + (8 - 6) * u)
        d.line((0, y, SIZE - 1, y), fill=(r, g, b))

    # LA skyline silhouette along the bottom
    d.rectangle((0, horizon, SIZE - 1, SIZE - 1), fill="#120806")
    for x0, top, x1 in (
        (2, 82, 16),
        (18, 70, 32),
        (34, 88, 46),
        (82, 84, 94),
        (96, 68, 112),
        (114, 78, 126),
    ):
        d.rectangle((x0, top, x1, horizon + 4), fill="#140806")

    # Iconic radioactive trefoil medallion
    cx, cy = 64, 54
    d.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), fill="#181008", outline="#ffd000", width=4)
    _draw_trefoil(d, cx, cy, 34, "#ffd000", "#181008")

    return img


def _render_duke_strip() -> Image.Image:
    """Hollywood Neon Strip: midnight purple, neon shades, mini hazard badge."""
    img = Image.new("RGB", (SIZE, SIZE), "#140424")
    d = ImageDraw.Draw(img)

    # Synthwave horizon grid glow
    for y, col in ((96, "#3a0a48"), (102, "#781068"), (108, "#ff1494"), (114, "#00e8ff")):
        d.line((0, y, SIZE - 1, y), fill=col, width=2)
    for sx, sy in ((14, 14), (32, 10), (104, 16), (116, 26), (18, 80), (110, 82)):
        d.rectangle((sx, sy, sx + 1, sy + 1), fill="#b898ff")

    # Duke's wraparound shades with hot-pink / cyan Sunset Strip reflections
    d.rectangle((14, 30, 114, 36), fill="#ffb800")
    d.rounded_rectangle((16, 32, 60, 62), radius=8, fill="#080c1c", outline="#ffb800", width=3)
    d.rounded_rectangle((68, 32, 112, 62), radius=8, fill="#080c1c", outline="#ffb800", width=3)
    d.line((24, 54, 42, 38), fill="#00f4ff", width=3)
    d.line((36, 56, 52, 42), fill="#ff1494", width=2)
    d.line((76, 54, 94, 38), fill="#00f4ff", width=3)
    d.line((88, 56, 104, 42), fill="#ff1494", width=2)

    # Glowing nuclear trefoil badge below the shades
    d.ellipse((46, 68, 82, 104), fill="#140424", outline="#ff1494", width=2)
    _draw_trefoil(d, 64, 86, 15, "#ffd000", "#140424")

    return img


def _render_duke_tactical() -> Image.Image:
    """Lunar Apocalypse Tactical: pure black, dim hazard trefoil & DN mark."""
    img = Image.new("RGB", (SIZE, SIZE), "#000000")
    d = ImageDraw.Draw(img)

    cx, cy = 64, 46
    d.ellipse((cx - 38, cy - 38, cx + 38, cy + 38), outline="#3a2400", width=2)
    _draw_trefoil(d, cx, cy, 30, "#885400", "#000000")

    _draw_d_glyph(d, 40, 94, "#885400", width=3)
    _draw_n_glyph(d, 68, 94, "#885400", width=3)
    d.rectangle((16, 104, 24, 110), fill="#005c6c")
    d.rectangle((104, 104, 112, 110), fill="#740814")

    return img


def _render_blood_crypt() -> Image.Image:
    """Crypt & Candlelight: dark burgundy vignette, pitchfork + crimson blood drop."""
    img = Image.new("RGB", (SIZE, SIZE), "#160305")
    d = ImageDraw.Draw(img)

    # Subtle warm candlelight halo behind the emblem
    for r, col in ((56, "#240608"), (44, "#360a0a"), (32, "#4c120c")):
        d.ellipse((64 - r, 60 - r, 64 + r, 60 + r), fill=col)

    # Steel pitchfork centered vertically
    d.line((64, 18, 64, 118), fill="#8ea4bc", width=4)
    d.line((44, 52, 84, 52), fill="#a8bed6", width=4)
    for px in (44, 64, 84):
        d.line((px, 20, px, 52), fill="#c4d8ec", width=4)
        d.polygon([(px, 12), (px - 3, 22), (px + 3, 22)], fill="#e0eefc")

    # Vivid crimson blood drop overlaying the lower crosspiece
    _draw_blood_drop(d, 64, 54, 44, 58, fill="#dc0818", glint="#ff5868")

    return img


def _render_blood_moon() -> Image.Image:
    """Blood Moon Cathedral: midnight sky, huge crimson moon, gothic spire & mist."""
    img = Image.new("RGB", (SIZE, SIZE), "#080a20")
    d = ImageDraw.Draw(img)

    # Cold night stars
    for sx, sy in ((14, 16), (26, 28), (104, 14), (116, 30), (12, 54), (114, 58)):
        d.point((sx, sy), fill="#6878a8")

    # Huge glowing crimson Blood Moon
    cx, cy = 64, 46
    d.ellipse((cx - 36, cy - 36, cx + 36, cy + 36), fill="#780614")
    d.ellipse((cx - 32, cy - 32, cx + 32, cy + 32), fill="#c80c1c")
    d.ellipse((cx - 26, cy - 26, cx + 22, cy + 22), fill="#e81828")
    d.ellipse((cx - 14, cy - 16, cx - 2, cy - 4), fill="#a80818")
    d.ellipse((cx + 6, cy + 4, cx + 18, cy + 16), fill="#9c0816")

    # Ghostly graveyard ectoplasm mist along the horizon
    d.rectangle((0, 92, SIZE - 1, 102), fill="#0a282c")
    d.line((0, 96, SIZE - 1, 96), fill="#125858", width=2)

    # Dark gothic cathedral spire & tombstone silhouettes
    d.rectangle((0, 100, SIZE - 1, SIZE - 1), fill="#090710")
    # Central cathedral spire & cross
    d.polygon([(52, 104), (64, 58), (76, 104)], fill="#0c0814")
    d.line((64, 46, 64, 62), fill="#0c0814", width=3)
    d.line((58, 52, 70, 52), fill="#0c0814", width=3)
    # Side tombstones
    d.rounded_rectangle((14, 86, 30, 106), radius=6, fill="#0e0a16")
    d.rounded_rectangle((98, 88, 114, 106), radius=6, fill="#0e0a16")
    d.line((38, 86, 38, 104), fill="#0e0a16", width=3)
    d.line((33, 91, 43, 91), fill="#0e0a16", width=3)

    return img


def _render_blood_tactical() -> Image.Image:
    """Cabal Tactical: pure black, dim crimson reticle, blood drop & occult pips."""
    img = Image.new("RGB", (SIZE, SIZE), "#000000")
    d = ImageDraw.Draw(img)

    cx, cy = 64, 52
    d.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), outline="#38060a", width=2)
    d.line((cx - 48, cy, cx - 24, cy), fill="#4a080e", width=1)
    d.line((cx + 24, cy, cx + 48, cy), fill="#4a080e", width=1)
    d.line((cx, cy - 48, cx, cy - 28), fill="#4a080e", width=1)
    d.line((cx, cy + 28, cx, cy + 48), fill="#4a080e", width=1)

    _draw_blood_drop(d, cx, 24, 34, 48, fill="#880812", glint="#c81828")

    # Subtle steel pitchfork triad + occult Tesla-cyan / Life-Leech-violet status pips
    d.line((48, 108, 80, 108), fill="#586878", width=2)
    for px in (48, 64, 80):
        d.line((px, 98, px, 108), fill="#586878", width=2)
    d.line((64, 108, 64, 120), fill="#586878", width=2)
    d.rectangle((16, 104, 24, 110), fill="#005060")
    d.rectangle((104, 104, 112, 110), fill="#4c0c68")

    return img


CUSTOM_SCENES: dict[str, Callable[[], Image.Image]] = {
    "game-redneck-rampage-dusk": _render_rr_dusk,
    "game-redneck-rampage-neon": _render_rr_neon,
    "game-redneck-rampage-tactical": _render_rr_tactical,
    "game-duke3d-hollywood": _render_duke_hollywood,
    "game-duke3d-strip": _render_duke_strip,
    "game-duke3d-tactical": _render_duke_tactical,
    "game-blood-crypt": _render_blood_crypt,
    "game-blood-moon": _render_blood_moon,
    "game-blood-tactical": _render_blood_tactical,
}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for name, (face, feature, bg, expr) in THEMES.items():
        img = draw_smiley(expr, face, feature, bg)
        path = OUT_DIR / f"{name}.png"
        img.save(path)
        print(f"  {path}")  # noqa: T201
    for name, renderer in CUSTOM_SCENES.items():
        img = renderer()
        path = OUT_DIR / f"{name}.png"
        img.save(path)
        print(f"  {path}")  # noqa: T201


if __name__ == "__main__":
    main()
