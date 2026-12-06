#!/usr/bin/env python3
"""Generate 300 DPI multi-theme decorative borders, 16:9 & 4:3 frames, banners, and chibi Mei badges.

Supports five modular themes for Toba Aquarium's 22-year-old Alaskan sea otter Mei:
- ocean_voyage   (海洋生物遨遊: Mei swimming with jellyfish, sea stars, coral, scallops & bubbles)
- starry_galaxy  (星河海獺: Mei floating in cosmic nebula with constellations, crescent moon & starlight)
- toba_daily     (鳥羽日常: Polar sea waves, scallops & mini red traffic cones)
- academic_salon (博學海獺書房: Mei with round glasses, classic double rules & scallop-book motifs)
- sakura_wagashi (和風真珠青海波: Ise pearl luster, sakura petals & traditional wave ornaments)

Supports aspect ratios:
- 16x9 (3840 x 2160 px @ 300 DPI)
- 4x3  (3000 x 2250 px @ 300 DPI)
- a4   (2480 x 3508 px @ 300 DPI, plus 1950x320 divider banner and 600x600 circular badge)
"""

import argparse
import math
import os
import shutil
import tempfile
from PIL import Image, ImageDraw

# Core Chibi Mei Fur & Facial Colors
FUR_WHITE = (248, 244, 236, 255)   # Creamy silver-white face fur
FUR_SHADOW = (226, 218, 205, 255)
FUR_BROWN = (107, 76, 59, 255)     # Warm cocoa-brown body fur
FUR_DARK = (74, 50, 38, 255)
NOSE_BLACK = (35, 35, 40, 255)
SCAR_PINK = (238, 175, 175, 255)   # Mei's signature nose bite scar
CHEEK_PINK = (244, 184, 176, 255)
WHITE = (255, 255, 255, 255)

# Five Modular Theme Palettes
THEMES = {
    "ocean_voyage": {
        "label": "海洋生物遨遊 (Ocean Voyage)",
        "primary": (10, 92, 117, 255),      # #0A5C75 Coral Sea Teal
        "secondary": (72, 181, 196, 255),   # #48B5C4 Lagoon Aqua
        "accent": (242, 132, 130, 255),     # #F28482 Reef Coral Pink
        "gold": (246, 189, 96, 255),        # #F6BD60 Sunlit Starfish Gold
        "band_fill": (214, 242, 248, 255),  # #D6F2F8
        "canvas_bg": (244, 251, 253, 255),  # #F4FBFD Pearl Seafoam White
        "pose": "shell",
        "glasses": False,
    },
    "starry_galaxy": {
        "label": "星河海獺 (Starry Galaxy)",
        "primary": (20, 24, 62, 255),       # #14183E Midnight Cosmos Indigo
        "secondary": (123, 94, 167, 255),   # #7B5EA7 Nebula Violet
        "accent": (247, 200, 115, 255),     # #F7C873 Starlight Champagne Gold
        "gold": (255, 223, 148, 255),       # #FFDF94 Glowing Star Gold
        "band_fill": (42, 39, 92, 255),     # #2A275C Deep Starfield Band
        "canvas_bg": (246, 244, 251, 255),  # #F6F4FB Starlight Lavender Mist
        "pose": "star",
        "glasses": False,
    },
    "toba_daily": {
        "label": "鳥羽日常 (Toba Daily)",
        "primary": (27, 73, 101, 255),      # #1B4965 Toba Deep Navy
        "secondary": (98, 182, 203, 255),   # #62B6CB Polar Ice Blue
        "accent": (224, 122, 95, 255),      # #E07A5F Ise Lobster / Traffic Cone Coral
        "gold": (233, 196, 106, 255),       # #E9C46A Scallop Gold
        "band_fill": (216, 238, 245, 255),  # #D8EEF5
        "canvas_bg": (250, 246, 240, 255),  # #FAF6F0 Mei Cream Fur
        "pose": "cheek_squish",
        "glasses": False,
    },
    "academic_salon": {
        "label": "博學海獺書房 (Academic Salon)",
        "primary": (31, 58, 61, 255),       # #1F3A3D Scholar Slate Green
        "secondary": (107, 144, 128, 255),  # #6B9080 Kelp Sage
        "accent": (212, 154, 69, 255),      # #D49A45 Amber Bookmark Gold
        "gold": (229, 184, 105, 255),
        "band_fill": (229, 236, 231, 255),  # #E5ECE7
        "canvas_bg": (251, 248, 241, 255),  # #FBF8F1 Warm Parchment
        "pose": "cheek_squish",
        "glasses": True,
    },
    "sakura_wagashi": {
        "label": "和風真珠青海波 (Sakura Wagashi)",
        "primary": (40, 56, 69, 255),       # #283845 Ise Ink Navy
        "secondary": (122, 154, 139, 255),  # #7A9A8B Matcha Bamboo
        "accent": (216, 108, 112, 255),     # #D86C70 Sakura Beni Coral
        "gold": (238, 205, 160, 255),       # #EECDA0 Pearl Warm Gold
        "band_fill": (247, 230, 232, 255),  # #F7E6E8 Soft Sakura Tint
        "canvas_bg": (252, 249, 245, 255),  # #FCF9F5 Washi Pearl White
        "pose": "shell",
        "glasses": False,
    },
}


def draw_scallop(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, color, outline):
    """Draw a scallop shell icon centered at (cx, cy)."""
    w = max(2, int(r * 0.08))
    draw.polygon(
        [(cx - r * 0.45, cy + r * 0.65), (cx + r * 0.45, cy + r * 0.65), (cx, cy + r * 0.1)],
        fill=color,
        outline=outline,
    )
    draw.pieslice(
        [cx - r, cy - r * 0.85, cx + r, cy + r * 1.15],
        start=200,
        end=340,
        fill=color,
        outline=outline,
        width=w,
    )
    for angle_deg in (-40, -20, 0, 20, 40):
        rad = math.radians(angle_deg - 90)
        x_end = cx + r * 0.9 * math.cos(rad)
        y_end = (cy + r * 0.15) + r * 0.9 * math.sin(rad)
        draw.line([(cx, cy + r * 0.55), (x_end, y_end)], fill=outline, width=max(1, w // 2))


def draw_traffic_cone(draw: ImageDraw.ImageDraw, cx: float, cy: float, size: float, color, outline):
    """Draw Mei's favorite toy: a mini red/coral traffic cone."""
    w = max(2, int(size * 0.07))
    draw.rounded_rectangle(
        [cx - size * 0.65, cy + size * 0.45, cx + size * 0.65, cy + size * 0.68],
        radius=size * 0.08,
        fill=color,
        outline=outline,
        width=w,
    )
    draw.polygon(
        [
            (cx - size * 0.48, cy + size * 0.48),
            (cx + size * 0.48, cy + size * 0.48),
            (cx + size * 0.14, cy - size * 0.6),
            (cx - size * 0.14, cy - size * 0.6),
        ],
        fill=color,
        outline=outline,
    )
    draw.polygon(
        [
            (cx - size * 0.32, cy + size * 0.08),
            (cx + size * 0.32, cy + size * 0.08),
            (cx + size * 0.23, cy - size * 0.22),
            (cx - size * 0.23, cy - size * 0.22),
        ],
        fill=WHITE,
        outline=outline,
    )


def draw_jellyfish(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, fill_color, outline):
    """Draw a cute floating moon jellyfish for the Ocean Voyage & Starry Galaxy modules."""
    w = max(2, int(r * 0.08))
    for dx in (-0.45, -0.15, 0.15, 0.45):
        pts = []
        for step in range(5):
            tx = cx + dx * r + math.sin(step * 1.3 + dx * 4) * (r * 0.12)
            ty = cy + r * 0.1 + step * (r * 0.22)
            pts.append((tx, ty))
        draw.line(pts, fill=outline, width=max(2, w // 2 + 1))
    draw.pieslice(
        [cx - r, cy - r * 0.85, cx + r, cy + r * 0.75],
        start=180,
        end=360,
        fill=fill_color,
        outline=outline,
        width=w,
    )
    for angle in (0, 90, 180, 270):
        rad = math.radians(angle)
        gx = cx + math.cos(rad) * r * 0.22
        gy = cy - r * 0.35 + math.sin(rad) * r * 0.14
        draw.ellipse([gx - r * 0.1, gy - r * 0.07, gx + r * 0.1, gy + r * 0.07], outline=outline, width=max(1, w // 2))


def draw_starfish(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, fill_color, outline):
    """Draw a 5-point sea star or cosmic star."""
    pts = []
    for i in range(10):
        angle = math.radians(i * 36 - 90)
        rad = r if i % 2 == 0 else r * 0.44
        pts.append((cx + rad * math.cos(angle), cy + rad * math.sin(angle)))
    draw.polygon(pts, fill=fill_color, outline=outline)


def draw_sparkle_star(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, fill_color, outline=None):
    """Draw a 4-point celestial sparkle star for the Starry Galaxy module."""
    pts = []
    for i in range(8):
        angle = math.radians(i * 45 - 90)
        rad = r if i % 2 == 0 else r * 0.26
        pts.append((cx + rad * math.cos(angle), cy + rad * math.sin(angle)))
    draw.polygon(pts, fill=fill_color, outline=outline)


def draw_crescent_moon(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, fill_color, bg_color):
    """Draw a glowing crescent moon."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill_color)
    draw.ellipse([cx - r * 0.55, cy - r * 1.05, cx + r * 1.15, cy + r * 0.65], fill=bg_color)


def draw_sakura_petal(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, fill_color, outline):
    """Draw a 5-petal sakura blossom for the Sakura Wagashi module."""
    for i in range(5):
        angle = math.radians(i * 72 - 90)
        px = cx + math.cos(angle) * r * 0.52
        py = cy + math.sin(angle) * r * 0.52
        draw.ellipse([px - r * 0.42, py - r * 0.42, px + r * 0.42, py + r * 0.42], fill=fill_color, outline=outline)
    draw.ellipse([cx - r * 0.22, cy - r * 0.22, cx + r * 0.22, cy + r * 0.22], fill=WHITE)


def draw_chibi_mei(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    scale: float,
    pose: str = "cheek_squish",
    glasses: bool = False,
    outline_color=NOSE_BLACK,
    prop_color=(233, 196, 106, 255),
):
    """Draw Q-version 22-year-old Alaskan sea otter Mei with theme props."""
    lw = max(2, int(scale * 0.04))

    draw.ellipse(
        [cx - scale * 0.72, cy + scale * 0.15, cx + scale * 0.72, cy + scale * 1.15],
        fill=FUR_BROWN,
        outline=outline_color,
        width=lw,
    )
    draw.ellipse(
        [cx - scale * 0.45, cy + scale * 0.25, cx + scale * 0.45, cy + scale * 0.85],
        fill=FUR_SHADOW,
        outline=None,
    )

    for sign in (-1, 1):
        ex = cx + sign * scale * 0.68
        ey = cy - scale * 0.22
        draw.ellipse(
            [ex - scale * 0.18, ey - scale * 0.18, ex + scale * 0.18, ey + scale * 0.18],
            fill=FUR_BROWN,
            outline=outline_color,
            width=lw,
        )
        draw.ellipse(
            [ex - scale * 0.09, ey - scale * 0.09, ex + scale * 0.09, ey + scale * 0.09],
            fill=FUR_SHADOW,
        )

    draw.ellipse(
        [cx - scale * 0.70, cy - scale * 0.72, cx + scale * 0.70, cy + scale * 0.45],
        fill=FUR_WHITE,
        outline=outline_color,
        width=lw,
    )
    for sign in (-1, 1):
        draw.ellipse(
            [
                cx + sign * scale * 0.35 - scale * 0.42,
                cy - scale * 0.25,
                cx + sign * scale * 0.35 + scale * 0.42,
                cy + scale * 0.42,
            ],
            fill=FUR_WHITE,
            outline=outline_color,
            width=lw,
        )
    draw.ellipse(
        [cx - scale * 0.66, cy - scale * 0.68, cx + scale * 0.66, cy + scale * 0.40],
        fill=FUR_WHITE,
    )

    for sign in (-1, 1):
        rx = cx + sign * scale * 0.44
        ry = cy + scale * 0.02
        draw.ellipse(
            [rx - scale * 0.15, ry - scale * 0.09, rx + scale * 0.15, ry + scale * 0.09],
            fill=CHEEK_PINK,
        )

    for sign in (-1, 1):
        ex = cx + sign * scale * 0.28
        ey = cy - scale * 0.18
        er = scale * 0.095
        draw.ellipse([ex - er, ey - er, ex + er, ey + er], fill=NOSE_BLACK)
        sr = er * 0.38
        draw.ellipse(
            [ex - er * 0.35 - sr, ey - er * 0.35 - sr, ex - er * 0.35 + sr, ey - er * 0.35 + sr],
            fill=WHITE,
        )

    if glasses:
        gw = max(2, int(lw * 0.9))
        for sign in (-1, 1):
            ex = cx + sign * scale * 0.28
            ey = cy - scale * 0.18
            gr = scale * 0.19
            draw.ellipse([ex - gr, ey - gr, ex + gr, ey + gr], outline=prop_color, width=gw)
        draw.line([(cx - scale * 0.09, cy - scale * 0.18), (cx + scale * 0.09, cy - scale * 0.18)], fill=prop_color, width=gw)

    nx, ny = cx, cy - scale * 0.03
    nw, nh = scale * 0.15, scale * 0.12
    draw.polygon(
        [(nx, ny - nh), (nx + nw, ny), (nx, ny + nh), (nx - nw, ny)],
        fill=NOSE_BLACK,
        outline=outline_color,
    )
    draw.ellipse(
        [nx + nw * 0.18, ny - nh * 0.35, nx + nw * 0.68, ny + nh * 0.25],
        fill=SCAR_PINK,
    )

    draw.arc(
        [cx - scale * 0.18, ny + nh * 0.6, cx, ny + nh * 2.0],
        start=10,
        end=175,
        fill=outline_color,
        width=max(2, int(lw * 0.85)),
    )
    draw.arc(
        [cx, ny + nh * 0.6, cx + scale * 0.18, ny + nh * 2.0],
        start=5,
        end=170,
        fill=outline_color,
        width=max(2, int(lw * 0.85)),
    )
    for sign in (-1, 1):
        for wy_off, angle in ((-0.02, -8), (0.05, 6)):
            x0 = cx + sign * scale * 0.24
            y0 = cy + scale * wy_off
            x1 = x0 + sign * scale * 0.19
            y1 = y0 + scale * (angle * 0.006)
            draw.line([(x0, y0), (x1, y1)], fill=outline_color, width=max(1, lw // 2))

    if pose == "cheek_squish":
        for sign in (-1, 1):
            px = cx + sign * scale * 0.50
            py = cy + scale * 0.16
            draw.ellipse(
                [px - scale * 0.17, py - scale * 0.22, px + scale * 0.17, py + scale * 0.22],
                fill=FUR_DARK,
                outline=outline_color,
                width=lw,
            )
    elif pose == "shell":
        draw_scallop(draw, cx, cy + scale * 0.55, scale * 0.34, color=prop_color, outline=outline_color)
        for sign in (-1, 1):
            px = cx + sign * scale * 0.36
            py = cy + scale * 0.52
            draw.ellipse(
                [px - scale * 0.16, py - scale * 0.13, px + scale * 0.16, py + scale * 0.13],
                fill=FUR_DARK,
                outline=outline_color,
                width=lw,
            )
    elif pose == "star":
        draw_starfish(draw, cx, cy + scale * 0.56, scale * 0.36, fill_color=prop_color, outline=outline_color)
        for sign in (-1, 1):
            px = cx + sign * scale * 0.36
            py = cy + scale * 0.52
            draw.ellipse(
                [px - scale * 0.16, py - scale * 0.13, px + scale * 0.16, py + scale * 0.13],
                fill=FUR_DARK,
                outline=outline_color,
                width=lw,
            )


def draw_theme_motif(draw: ImageDraw.ImageDraw, theme_key: str, cx: float, cy: float, size: float, idx: int = 0):
    """Draw a theme-specific secondary ornament at (cx, cy)."""
    cfg = THEMES[theme_key]
    p, s, a, g = cfg["primary"], cfg["secondary"], cfg["accent"], cfg["gold"]
    if theme_key == "ocean_voyage":
        if idx % 3 == 0:
            draw_jellyfish(draw, cx, cy, size * 0.9, fill_color=a, outline=p)
        elif idx % 3 == 1:
            draw_starfish(draw, cx, cy, size * 0.85, fill_color=g, outline=p)
        else:
            draw_scallop(draw, cx, cy, size * 0.85, color=s, outline=p)
    elif theme_key == "starry_galaxy":
        if idx % 3 == 0:
            draw_sparkle_star(draw, cx, cy, size * 1.0, fill_color=g, outline=a)
        elif idx % 3 == 1:
            draw_crescent_moon(draw, cx, cy, size * 0.85, fill_color=g, bg_color=cfg["band_fill"])
        else:
            draw_jellyfish(draw, cx, cy, size * 0.85, fill_color=s, outline=g)
    elif theme_key == "toba_daily":
        if idx % 2 == 0:
            draw_scallop(draw, cx, cy, size * 0.85, color=g, outline=p)
        else:
            draw_traffic_cone(draw, cx, cy, size * 0.95, color=a, outline=p)
    elif theme_key == "academic_salon":
        draw_scallop(draw, cx, cy, size * 0.82, color=g if idx % 2 == 0 else s, outline=p)
    elif theme_key == "sakura_wagashi":
        if idx % 2 == 0:
            draw_sakura_petal(draw, cx, cy, size * 0.9, fill_color=a, outline=p)
        else:
            draw.ellipse([cx - size * 0.55, cy - size * 0.55, cx + size * 0.55, cy + size * 0.55], fill=WHITE, outline=g, width=4)


def generate_badge(out_dir: str, theme_key: str) -> str:
    """Create 600x600 circular Q-version Mei avatar badge for the given theme."""
    cfg = THEMES[theme_key]
    size = 600
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.ellipse([20, 20, size - 20, size - 20], fill=cfg["band_fill"], outline=cfg["primary"], width=12)
    draw.ellipse([42, 42, size - 42, size - 42], fill=cfg["canvas_bg"], outline=cfg["accent"], width=6)
    draw.pieslice([42, 42, size - 42, size - 42], start=20, end=160, fill=cfg["secondary"], outline=cfg["primary"], width=6)

    draw_chibi_mei(
        draw,
        cx=size / 2,
        cy=size * 0.48,
        scale=195,
        pose=cfg["pose"],
        glasses=cfg["glasses"],
        outline_color=cfg["primary"],
        prop_color=cfg["gold"],
    )

    draw_theme_motif(draw, theme_key, cx=115, cy=455, size=45, idx=0)
    draw_theme_motif(draw, theme_key, cx=485, cy=450, size=45, idx=1)

    for bx, by, br in ((130, 145, 16), (165, 110, 10), (470, 140, 18), (435, 105, 11)):
        if theme_key == "starry_galaxy":
            draw_sparkle_star(draw, bx, by, br * 1.3, fill_color=cfg["gold"])
        else:
            draw.ellipse([bx - br, by - br, bx + br, by + br], fill=WHITE, outline=cfg["secondary"], width=4)

    path = os.path.join(out_dir, f"mei_badge_{theme_key}.png")
    img.save(path, "PNG", dpi=(300, 300))
    return path


def generate_banner(out_dir: str, theme_key: str) -> str:
    """Create 1950x320 horizontal section divider banner for the given theme."""
    cfg = THEMES[theme_key]
    w, h = 1950, 320
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.rounded_rectangle([16, 40, w - 16, h - 40], radius=90, fill=cfg["band_fill"], outline=cfg["primary"], width=6)
    draw.rounded_rectangle([30, 54, w - 30, h - 54], radius=78, fill=cfg["canvas_bg"], outline=cfg["accent"], width=4)

    cy = h // 2 + 20
    points = []
    for x in range(90, w - 90, 20):
        y = cy + math.sin(x * 0.025) * 18
        points.append((x, y))
    draw.line(points, fill=cfg["secondary"], width=5)

    for idx, x_pos in enumerate((190, 350, 520, w - 520, w - 350, w - 190)):
        draw_theme_motif(draw, theme_key, cx=x_pos, cy=h // 2, size=42, idx=idx)

    draw.ellipse([w // 2 - 135, 12, w // 2 + 135, h - 12], fill=cfg["band_fill"], outline=cfg["primary"], width=6)
    draw_chibi_mei(
        draw,
        cx=w // 2,
        cy=h // 2 - 12,
        scale=92,
        pose=cfg["pose"],
        glasses=cfg["glasses"],
        outline_color=cfg["primary"],
        prop_color=cfg["gold"],
    )

    path = os.path.join(out_dir, f"mei_banner_{theme_key}.png")
    img.save(path, "PNG", dpi=(300, 300))
    return path


def generate_a4_border(out_dir: str, theme_key: str) -> str:
    """Create 2480x3508 (A4 @ 300 DPI) decorative border frame with wide safe center."""
    cfg = THEMES[theme_key]
    w, h = 2480, 3508
    img = Image.new("RGBA", (w, h), cfg["canvas_bg"])
    draw = ImageDraw.Draw(img)

    outer_m = 55
    inner_m = 128
    draw.rounded_rectangle([outer_m, outer_m, w - outer_m, h - outer_m], radius=45, fill=cfg["band_fill"], outline=cfg["primary"], width=10)
    draw.rounded_rectangle([inner_m, inner_m, w - inner_m, h - inner_m], radius=30, fill=cfg["canvas_bg"], outline=cfg["accent"], width=5)

    for idx, x in enumerate(range(290, w - 280, 155)):
        draw_theme_motif(draw, theme_key, cx=x, cy=92, size=26, idx=idx)
        draw_theme_motif(draw, theme_key, cx=x, cy=h - 92, size=26, idx=idx + 1)

    for idx, y in enumerate(range(360, h - 360, 190)):
        for bx in (92, w - 92):
            if theme_key == "starry_galaxy":
                draw_sparkle_star(draw, bx, y, 16, fill_color=cfg["gold"])
            else:
                draw.ellipse([bx - 12, y - 12, bx + 12, y + 12], fill=WHITE, outline=cfg["secondary"], width=4)

    for cx, cy, pose in ((135, 135, "cheek_squish"), (w - 135, h - 135, cfg["pose"])):
        draw.ellipse([cx - 95, cy - 95, cx + 95, cy + 95], fill=cfg["canvas_bg"], outline=cfg["primary"], width=7)
        draw_chibi_mei(
            draw,
            cx=cx,
            cy=cy - 6,
            scale=62,
            pose=pose,
            glasses=cfg["glasses"],
            outline_color=cfg["primary"],
            prop_color=cfg["gold"],
        )

    for idx, (cx, cy) in enumerate(((w - 135, 135), (135, h - 135))):
        draw.ellipse([cx - 75, cy - 75, cx + 75, cy + 75], fill=cfg["canvas_bg"], outline=cfg["accent"], width=6)
        draw_theme_motif(draw, theme_key, cx=cx, cy=cy, size=44, idx=idx)

    path = os.path.join(out_dir, f"mei_border_{theme_key}_a4.png")
    img.save(path, "PNG", dpi=(300, 300))
    return path


def generate_slide_frame(out_dir: str, theme_key: str, ratio: str = "16x9") -> str:
    """Create 16:9 (3840x2160) or 4:3 (3000x2250) @ 300 DPI slide decorative frame."""
    cfg = THEMES[theme_key]
    w, h = (3840, 2160) if ratio == "16x9" else (3000, 2250)
    img = Image.new("RGBA", (w, h), cfg["canvas_bg"])
    draw = ImageDraw.Draw(img)

    outer_m = 38
    inner_m = 92
    draw.rounded_rectangle([outer_m, outer_m, w - outer_m, h - outer_m], radius=36, fill=cfg["band_fill"], outline=cfg["primary"], width=8)
    draw.rounded_rectangle([inner_m, inner_m, w - inner_m, h - inner_m], radius=24, fill=cfg["canvas_bg"], outline=cfg["accent"], width=4)

    step = 240 if ratio == "16x9" else 200
    for idx, x in enumerate(range(260, w - 320, step)):
        draw_theme_motif(draw, theme_key, cx=x, cy=65, size=20, idx=idx)
        draw_theme_motif(draw, theme_key, cx=x, cy=h - 65, size=20, idx=idx + 1)

    cx, cy = w - 155, 148
    draw.ellipse([cx - 92, cy - 92, cx + 92, cy + 92], fill=cfg["canvas_bg"], outline=cfg["primary"], width=6)
    draw_chibi_mei(
        draw,
        cx=cx,
        cy=cy - 5,
        scale=60,
        pose=cfg["pose"],
        glasses=cfg["glasses"],
        outline_color=cfg["primary"],
        prop_color=cfg["gold"],
    )

    bl_x, bl_y = 135, h - 135
    draw.ellipse([bl_x - 65, bl_y - 65, bl_x + 65, bl_y + 65], fill=cfg["canvas_bg"], outline=cfg["accent"], width=5)
    draw_theme_motif(draw, theme_key, cx=bl_x, cy=bl_y, size=36, idx=0)

    path = os.path.join(out_dir, f"mei_frame_{theme_key}_{ratio}.png")
    img.save(path, "PNG", dpi=(300, 300))
    return path




# ==============================================================================
# Integrated Document & Slide Helpers (Word .docx & PowerPoint .pptx 16:9 / 4:3)
# ==============================================================================
THEME_PALETTES = {
    "ocean_voyage": {
        "primary_hex": "0A5C75", "secondary_hex": "48B5C4", "accent_hex": "F28482", "bg_hex": "F4FBFD",
        "primary_rgb": (10, 92, 117), "secondary_rgb": (72, 181, 196), "accent_rgb": (242, 132, 130),
        "bg_rgb": (244, 251, 253), "tint_rgb": (214, 242, 248), "text_dark_rgb": (12, 45, 58),
    },
    "starry_galaxy": {
        "primary_hex": "14183E", "secondary_hex": "7B5EA7", "accent_hex": "F7C873", "bg_hex": "F6F4FB",
        "primary_rgb": (20, 24, 62), "secondary_rgb": (123, 94, 167), "accent_rgb": (247, 200, 115),
        "bg_rgb": (246, 244, 251), "tint_rgb": (232, 226, 245), "text_dark_rgb": (24, 20, 52),
    },
    "toba_daily": {
        "primary_hex": "1B4965", "secondary_hex": "62B6CB", "accent_hex": "E07A5F", "bg_hex": "FAF6F0",
        "primary_rgb": (27, 73, 101), "secondary_rgb": (98, 182, 203), "accent_rgb": (224, 122, 95),
        "bg_rgb": (250, 246, 240), "tint_rgb": (230, 242, 245), "text_dark_rgb": (29, 45, 68),
    },
    "academic_salon": {
        "primary_hex": "1F3A3D", "secondary_hex": "6B9080", "accent_hex": "D49A45", "bg_hex": "FBF8F1",
        "primary_rgb": (31, 58, 61), "secondary_rgb": (107, 144, 128), "accent_rgb": (212, 154, 69),
        "bg_rgb": (251, 248, 241), "tint_rgb": (229, 236, 231), "text_dark_rgb": (28, 42, 44),
    },
    "sakura_wagashi": {
        "primary_hex": "283845", "secondary_hex": "7A9A8B", "accent_hex": "D86C70", "bg_hex": "FCF9F5",
        "primary_rgb": (40, 56, 69), "secondary_rgb": (122, 154, 139), "accent_rgb": (216, 108, 112),
        "bg_rgb": (252, 249, 245), "tint_rgb": (247, 230, 232), "text_dark_rgb": (38, 46, 54),
    },
}


def configure_mei_deck(aspect_ratio: str = "16:9", theme_key: str = "ocean_voyage"):
    """Initialize a Presentation in 16:9 or 4:3 with matching layout bands and theme tokens."""
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.util import Inches

    prs = Presentation()
    prs.slide_height = Inches(7.5)

    if aspect_ratio == "4:3":
        prs.slide_width = Inches(10.0)
        geom = {
            "SLIDE_W": 10.0, "SLIDE_H": 7.5, "MARGIN_X": 0.6, "CONTENT_W": 8.8,
            "TITLE_TOP": 0.5, "TITLE_H": 1.5, "BODY_TOP": 2.2, "BODY_H": 4.6,
            "FOOTER_TOP": 6.95, "FOOTER_H": 0.35, "COL_GAP_3": 0.35, "COL_W_3": 2.7,
            "COL_GAP_2": 0.40, "COL_W_2": 4.2,
            "BLEED": {"full": (0.0, 10.0), "left": (0.0, 5.0), "right": (5.0, 5.0)},
        }
    else:
        prs.slide_width = Inches(13.333)
        geom = {
            "SLIDE_W": 13.333, "SLIDE_H": 7.5, "MARGIN_X": 0.8, "CONTENT_W": 11.7,
            "TITLE_TOP": 0.5, "TITLE_H": 1.5, "BODY_TOP": 2.2, "BODY_H": 4.6,
            "FOOTER_TOP": 6.95, "FOOTER_H": 0.35, "COL_GAP_3": 0.45, "COL_W_3": 3.6,
            "COL_GAP_2": 0.50, "COL_W_2": 5.6,
            "BLEED": {"full": (0.0, 13.333), "left": (0.0, 6.666), "right": (6.667, 6.666)},
        }

    pal = THEME_PALETTES[theme_key]
    colors = {
        "BG_THEME": RGBColor(*pal["primary_rgb"]),
        "BG_CONTENT": RGBColor(*pal["bg_rgb"]),
        "TEXT_LIGHT": RGBColor(*pal["bg_rgb"]),
        "TEXT_DARK": RGBColor(*pal["text_dark_rgb"]),
        "ACCENT": RGBColor(*pal["accent_rgb"]),
        "SECONDARY": RGBColor(*pal["secondary_rgb"]),
        "TINT": RGBColor(*pal["tint_rgb"]),
        "RAW_BG_RGB": pal["bg_rgb"],
    }
    return prs, geom, colors


def apply_mei_slide_frame(slide, frame_png: str, geom: dict, colors: dict, scrim_alpha_val: int = 6000):
    """Add full-slide Mei decorative frame plus a validate_pptx-compliant full-canvas scrim panel."""
    from pptx.oxml import parse_xml
    from pptx.oxml.ns import nsdecls, qn
    from pptx.util import Inches

    w_in, h_in = geom["SLIDE_W"], geom["SLIDE_H"]
    pic = slide.shapes.add_picture(frame_png, 0, 0, Inches(w_in), Inches(h_in))
    pic.line.fill.background()

    scrim = slide.shapes.add_shape(1, 0, 0, Inches(w_in), Inches(h_in))
    scrim.fill.solid()
    scrim.fill.fore_color.rgb = colors["BG_CONTENT"]
    scrim.line.fill.background()
    scrim.shadow.inherit = False
    solid = scrim._element.spPr.find(qn("a:solidFill"))
    if solid is not None and len(solid) > 0:
        solid[0].append(parse_xml(f'<a:alpha {nsdecls("a")} val="{scrim_alpha_val}"/>'))
    scrim._element.spPr.append(parse_xml(f'<a:effectLst {nsdecls("a")}/>'))
    return pic, scrim


def add_mei_bleed_image(slide, img_path: str, out_png: str, geom: dict, mode: str = "right"):
    """Center-crop and place a full-height bleed image for either 16:9 or 4:3 slides."""
    from PIL import ImageOps
    from pptx.util import Inches

    left_in, w_in = geom["BLEED"][mode]
    h_in = geom["SLIDE_H"]
    with Image.open(img_path).convert("RGBA") as img:
        ImageOps.fit(img, (round(w_in * 300), round(h_in * 300)), method=Image.Resampling.LANCZOS).save(out_png, "PNG")
    pic = slide.shapes.add_picture(out_png, Inches(left_in), 0, Inches(w_in), Inches(h_in))
    pic.line.fill.background()
    slide.shapes[0]._element.addnext(pic._element)
    return pic


def apply_mei_theme_border(doc, theme_key: str = "ocean_voyage"):
    """Apply theme-colored double page border to all sections in a Word document."""
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls
    from docx.shared import Inches

    pal = THEME_PALETTES[theme_key]
    border_hex = pal["secondary_hex"]
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        pgBorders = parse_xml(
            f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page">'
            f'  <w:top w:val="double" w:sz="12" w:space="24" w:color="{border_hex}"/>'
            f'  <w:left w:val="double" w:sz="12" w:space="24" w:color="{border_hex}"/>'
            f'  <w:bottom w:val="double" w:sz="12" w:space="24" w:color="{border_hex}"/>'
            f'  <w:right w:val="double" w:sz="12" w:space="24" w:color="{border_hex}"/>'
            f'</w:pgBorders>'
        )
        section._sectPr.append(pgBorders)


def add_mei_theme_callout(doc, avatar_path: str, title_text: str, body_text: str, theme_key: str = "ocean_voyage"):
    """Create a non-splitting 2-column callout card styled with the selected Mei theme module."""
    from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls
    from docx.shared import Inches, Pt, RGBColor

    pal = THEME_PALETTES[theme_key]
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    row = table.rows[0]
    row._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    widths = [Inches(1.15), Inches(5.35)]
    for idx, cell in enumerate(row.cells):
        cell.width = widths[idx]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{pal["bg_hex"]}"/>'))
        tcPr.append(
            parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="{pal["secondary_hex"]}"/>'
                f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="{pal["secondary_hex"]}"/>'
                f'  <w:left w:val="single" w:sz="{24 if idx == 0 else 0}" w:space="0" w:color="{pal["accent_hex"]}"/>'
                f'  <w:right w:val="single" w:sz="{6 if idx == 1 else 0}" w:space="0" w:color="{pal["secondary_hex"]}"/>'
                f'</w:tcBorders>'
            )
        )

    p_img = row.cells[0].paragraphs[0]
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(4)
    p_img.add_run().add_picture(avatar_path, width=Inches(0.85))

    p_txt = row.cells[1].paragraphs[0]
    p_txt.paragraph_format.space_before = Pt(6)
    p_txt.paragraph_format.space_after = Pt(6)
    p_txt.paragraph_format.line_spacing = 1.15
    r_title = p_txt.add_run(f"{title_text}\n")
    r_title.font.bold = True
    r_title.font.size = Pt(11)
    r_title.font.color.rgb = RGBColor(*pal["primary_rgb"])

    r_body = p_txt.add_run(body_text)
    r_body.font.size = Pt(10.5)
    r_body.font.color.rgb = RGBColor(*pal["text_dark_rgb"])

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(6)

def main():
    parser = argparse.ArgumentParser(description="Generate multi-theme, multi-ratio Mei sea otter border and badge assets.")
    parser.add_argument(
        "--theme",
        default="all",
        choices=[*THEMES.keys(), "all"],
        help="Theme module to generate (default: all).",
    )
    parser.add_argument(
        "--ratio",
        default="all",
        choices=["16x9", "4x3", "a4", "all"],
        help="Aspect ratio / format to generate (default: all).",
    )
    parser.add_argument(
        "--out-dir",
        default=os.path.join(tempfile.gettempdir(), "mei_assets"),
        help="Directory to write generated PNG assets.",
    )
    args = parser.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)

    selected_themes = list(THEMES.keys()) if args.theme == "all" else [args.theme]
    generated = []

    for t in selected_themes:
        generated.append(generate_badge(args.out_dir, t))
        generated.append(generate_banner(args.out_dir, t))
        if args.ratio in ("a4", "all"):
            generated.append(generate_a4_border(args.out_dir, t))
        if args.ratio in ("16x9", "all"):
            generated.append(generate_slide_frame(args.out_dir, t, "16x9"))
        if args.ratio in ("4x3", "all"):
            generated.append(generate_slide_frame(args.out_dir, t, "4x3"))

    default_t = "toba_daily" if "toba_daily" in selected_themes else selected_themes[0]
    alias_map = {
        f"mei_badge_{default_t}.png": "mei_corner_badge.png",
        f"mei_banner_{default_t}.png": "mei_divider_banner.png",
        f"mei_border_{default_t}_a4.png": "mei_page_border_a4.png",
        f"mei_frame_{default_t}_16x9.png": "mei_slide_frame_16x9.png",
        f"mei_frame_{default_t}_4x3.png": "mei_slide_frame_4x3.png",
    }
    for src_name, dst_name in alias_map.items():
        src_path = os.path.join(args.out_dir, src_name)
        dst_path = os.path.join(args.out_dir, dst_name)
        if os.path.exists(src_path):
            shutil.copyfile(src_path, dst_path)

    for p in generated:
        print(f"Generated: {p}")


if __name__ == "__main__":
    main()
