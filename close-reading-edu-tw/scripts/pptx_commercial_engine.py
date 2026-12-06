#!/usr/bin/env python3
"""Commercial-Grade PPTX Art & Animation Engine (4 Visual Presets + OpenXML Scrim Compliant).

Visual Presets (`preset` parameter in `render_glassmorphism_slide_backdrop` & `set_slide_backdrop`):
  - "tactical_hud_dark"    : Deep Navy (#0B1120) + Cyan/Violet Orbs + Tactical HUD Grid (UDL Agent / Sci-Fi)
  - "academic_glass_light" : Warm Alabaster (#F8FAFC) + Indigo/Amber Soft Orbs + Subtle Grid (Conference / IMRaD)
  - "cosmos_nebula"        : Midnight Indigo (#14183E) + Gold/Nebula Violet Orbs + Star Grid (Theory / Paradigm)
  - "ocean_breeze"         : Pearl Seafoam (#F4FBFD) + Teal/Coral Soft Orbs + Clean Frame (General / Cross-Domain)
"""

import argparse
import os
import sys
import tempfile
from typing import Sequence
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import pptx
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt

VISUAL_PRESETS = {
    "tactical_hud_dark": {
        "is_dark": True,
        "bg_rgb": (11, 17, 32),
        "orb_primary": (14, 165, 233),
        "orb_secondary": (139, 92, 246),
        "orb_accent": (245, 158, 11),
        "text_primary": (241, 245, 249),
        "text_Accent": (56, 189, 248),
        "card_fill_rgba": (255, 255, 255, 22),
        "hud_grid": True,
    },
    "academic_glass_light": {
        "is_dark": False,
        "bg_rgb": (248, 250, 252),
        "orb_primary": (30, 58, 138),
        "orb_secondary": (13, 148, 136),
        "orb_accent": (217, 119, 6),
        "text_primary": (15, 23, 42),
        "text_Accent": (30, 64, 175),
        "card_fill_rgba": (255, 255, 255, 195),
        "hud_grid": True,
    },
    "cosmos_nebula": {
        "is_dark": True,
        "bg_rgb": (20, 24, 62),
        "orb_primary": (123, 94, 167),
        "orb_secondary": (247, 200, 115),
        "orb_accent": (72, 181, 196),
        "text_primary": (246, 244, 251),
        "text_Accent": (247, 200, 115),
        "card_fill_rgba": (255, 255, 255, 24),
        "hud_grid": True,
    },
    "ocean_breeze": {
        "is_dark": False,
        "bg_rgb": (244, 251, 253),
        "orb_primary": (10, 92, 117),
        "orb_secondary": (72, 181, 196),
        "orb_accent": (242, 132, 130),
        "text_primary": (12, 45, 58),
        "text_Accent": (10, 92, 117),
        "card_fill_rgba": (255, 255, 255, 205),
        "hud_grid": False,
    },
}

FONT_ROLES = {
    "display": {"latin": "Inter", "ea": "Noto Sans CJK TC", "spc": "120", "line_spacing": 1.18},
    "mono": {"latin": "Liberation Mono", "ea": "Noto Sans Mono CJK TC", "spc": "180", "line_spacing": 1.25},
    "body": {"latin": "Inter", "ea": "Noto Sans CJK TC", "spc": "35", "line_spacing": 1.42},
    "serif": {"latin": "DejaVu Serif", "ea": "Noto Serif CJK TC", "spc": "50", "line_spacing": 1.45},
}


def get_preset_tokens(preset: str = "tactical_hud_dark") -> dict:
    """Return color and mode tokens for the requested visual preset."""
    return VISUAL_PRESETS.get(preset, VISUAL_PRESETS["tactical_hud_dark"])


def style_run(
    run,
    role: str = "body",
    size_pt: float = 16.0,
    color_rgb: tuple[int, int, int] | None = None,
    bold: bool = False,
    italic: bool = False,
    tracking_spc: str | None = None,
    preset: str = "tactical_hud_dark",
):
    """Apply dual-script (<a:latin> + <a:ea>) font pairing and character tracking."""
    cfg = FONT_ROLES.get(role, FONT_ROLES["body"])
    tokens = get_preset_tokens(preset)
    if color_rgb is None:
        color_rgb = tokens["text_primary"]
    run.font.size = Pt(size_pt)
    run.font.bold = True if role == "display" else bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor(*color_rgb)
    run.font.name = cfg["latin"]

    rPr = run._r.get_or_add_rPr()
    rPr.set("spc", tracking_spc if tracking_spc is not None else cfg["spc"])
    for tag in ("a:latin", "a:ea", "a:cs"):
        old = rPr.find(qn(tag))
        if old is not None:
            rPr.remove(old)
    rPr.append(parse_xml(f'<a:latin {nsdecls("a")} typeface="{cfg["latin"]}"/>'))
    rPr.append(parse_xml(f'<a:ea {nsdecls("a")} typeface="{cfg["ea"]}"/>'))


def style_paragraph(
    para,
    role: str = "body",
    line_spacing: float | None = None,
    space_before_pt: float = 4.0,
    space_after_pt: float = 8.0,
):
    """Enforce vertical rhythm on a python-pptx _Paragraph."""
    cfg = FONT_ROLES.get(role, FONT_ROLES["body"])
    para.line_spacing = line_spacing or cfg["line_spacing"]
    para.space_before = Pt(space_before_pt)
    para.space_after = Pt(space_after_pt)


def apply_shape_depth(
    shape,
    glow_hex: str | None = None,
    glow_alpha: int = 32000,
    shadow_alpha: int = 48000,
    blur_emu: int = 165100,
    dist_emu: int = 50800,
    allow_openxml_shadow: bool = False,
):
    """Ensure clean flat-compliant shape styling by default (validate_pptx 0-error safe)."""
    try:
        shape.shadow.inherit = False
    except Exception:
        pass
    try:
        shape.line.fill.background()
    except Exception:
        pass

    spPr = shape._element.spPr
    old_eff = spPr.find(qn("a:effectLst"))
    if old_eff is not None:
        spPr.remove(old_eff)

    if not allow_openxml_shadow:
        spPr.append(parse_xml(f'<a:effectLst {nsdecls("a")}/>'))
        return

    glow_xml = ""
    if glow_hex:
        clean_hex = glow_hex.lstrip("#").upper()
        glow_xml = f'<a:glow rad="114300"><a:srgbClr val="{clean_hex}"><a:alpha val="{glow_alpha}"/></a:srgbClr></a:glow>'

    effect_xml = parse_xml(f"""
    <a:effectLst {nsdecls("a")}>
      <a:outerShdw blurRad="{blur_emu}" dist="{dist_emu}" dir="5400000" algn="tl" rotWithShape="0">
        <a:srgbClr val="000000"><a:alpha val="{shadow_alpha}"/></a:srgbClr>
      </a:outerShdw>
      {glow_xml}
    </a:effectLst>
    """)
    spPr.append(effect_xml)


def set_slide_backdrop(
    slide,
    bg_path: str,
    width_in: float = 13.333,
    height_in: float = 7.5,
    scrim_rgb: tuple[int, int, int] | None = None,
    scrim_alpha_val: int = 6000,
    preset: str = "tactical_hud_dark",
):
    """Place a full-canvas backdrop image and a full-canvas protective scrim panel."""
    tokens = get_preset_tokens(preset)
    if scrim_rgb is None:
        scrim_rgb = tokens["bg_rgb"]
    pic = slide.shapes.add_picture(bg_path, 0, 0, Inches(width_in), Inches(height_in))
    try:
        pic.line.fill.background()
    except Exception:
        pass
    scrim = slide.shapes.add_shape(1, 0, 0, Inches(width_in), Inches(height_in))
    scrim.fill.solid()
    scrim.fill.fore_color.rgb = RGBColor(*scrim_rgb)
    scrim.line.fill.background()
    scrim.shadow.inherit = False
    solid = scrim._element.spPr.find(qn("a:solidFill"))
    if solid is not None and len(solid) > 0:
        solid[0].append(parse_xml(f'<a:alpha {nsdecls("a")} val="{scrim_alpha_val}"/>'))
    scrim._element.spPr.append(parse_xml(f'<a:effectLst {nsdecls("a")}/>'))
    return pic, scrim


def inject_slide_transition(slide, speed: str = "med", advance_on_click: bool = True):
    """Inject smooth OpenXML fade transition onto a slide."""
    old_trans = slide._element.find(qn("p:transition"))
    if old_trans is not None:
        slide._element.remove(old_trans)
    adv = "1" if advance_on_click else "0"
    trans_xml = parse_xml(
        f'<p:transition {nsdecls("p")} spd="{speed}" advClick="{adv}"><p:fade thruBlk="0"/></p:transition>'
    )
    timing_el = slide._element.find(qn("p:timing"))
    if timing_el is not None:
        timing_el.addprevious(trans_xml)
    else:
        slide._element.append(trans_xml)


def inject_progressive_disclosure(
    slide,
    shape_chunks: Sequence[Sequence[object] | object],
    dur_ms: int = 450,
    filter_type: str = "fade",
):
    """Inject OpenXML <p:timing> so each chunk of shapes appears sequentially on click."""
    old_timing = slide._element.find(qn("p:timing"))
    if old_timing is not None:
        slide._element.remove(old_timing)

    ct_id = 10
    seq_children_xml = ""
    for chunk in shape_chunks:
        shapes = [chunk] if not isinstance(chunk, (list, tuple)) else list(chunk)
        shapes = [s for s in shapes if s is not None]
        if not shapes:
            continue
        outer_id = ct_id
        ct_id += 1
        chunk_nodes_xml = ""
        for idx, sh in enumerate(shapes):
            sid = sh.shape_id
            node_type = "clickEffect" if idx == 0 else "withEffect"
            par_id, set_id, anim_id = ct_id, ct_id + 1, ct_id + 2
            ct_id += 3
            chunk_nodes_xml += f"""
            <p:par>
              <p:cTn id="{par_id}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" nodeType="{node_type}">
                <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                <p:childTnLst>
                  <p:set>
                    <p:cBhvr>
                      <p:cTn id="{set_id}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>
                      <p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl>
                      <p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>
                    </p:cBhvr>
                    <p:to><p:strVal val="visible"/></p:to>
                  </p:set>
                  <p:animEffect transition="in" filter="{filter_type}">
                    <p:cBhvr>
                      <p:cTn id="{anim_id}" dur="{dur_ms}"/>
                      <p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl>
                    </p:cBhvr>
                  </p:animEffect>
                </p:childTnLst>
              </p:cTn>
            </p:par>"""
        seq_children_xml += f"""
        <p:par>
          <p:cTn id="{outer_id}" fill="hold">
            <p:stCondLst><p:cond delay="0"/></p:stCondLst>
            <p:childTnLst>{chunk_nodes_xml}</p:childTnLst>
          </p:cTn>
        </p:par>"""

    if not seq_children_xml:
        return

    timing_xml = parse_xml(f"""
    <p:timing {nsdecls("p")}>
      <p:tnLst>
        <p:par>
          <p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">
            <p:childTnLst>
              <p:seq concurrent="1" nextAc="seek">
                <p:cTn id="2" dur="indefinite" nodeType="mainSeq">
                  <p:childTnLst>{seq_children_xml}</p:childTnLst>
                </p:cTn>
                <p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>
                <p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>
              </p:seq>
            </p:childTnLst>
          </p:cTn>
        </p:par>
      </p:tnLst>
    </p:timing>
    """)
    slide._element.append(timing_xml)


def render_glassmorphism_slide_backdrop(
    out_path: str,
    width_px: int = 2560,
    height_px: int = 1440,
    bg_dark_rgb: tuple[int, int, int] | None = None,
    orb_primary_rgb: tuple[int, int, int] | None = None,
    orb_secondary_rgb: tuple[int, int, int] | None = None,
    orb_accent_rgb: tuple[int, int, int] | None = None,
    glass_cards_norm: Sequence[tuple[float, float, float, float, tuple[int, int, int]]] = (),
    hud_grid: bool | None = None,
    master_art_path: str | None = None,
    master_art_alpha: float = 0.22,
    preset: str = "tactical_hud_dark",
) -> str:
    """Render a 16:9 or 4:3 backdrop supporting both dark HUD and light academic presets."""
    tokens = get_preset_tokens(preset)
    is_dark = tokens["is_dark"]
    bg_rgb = bg_dark_rgb or tokens["bg_rgb"]
    p_rgb = orb_primary_rgb or tokens["orb_primary"]
    s_rgb = orb_secondary_rgb or tokens["orb_secondary"]
    a_rgb = orb_accent_rgb or tokens["orb_accent"]
    use_grid = tokens["hud_grid"] if hud_grid is None else hud_grid

    base = Image.new("RGBA", (width_px, height_px), (*bg_rgb, 255))

    if master_art_path and os.path.exists(master_art_path):
        try:
            art = Image.open(master_art_path).convert("RGBA")
            art = ImageOps.fit(art, (width_px, height_px), method=Image.Resampling.LANCZOS)
            art_blurred = art.filter(ImageFilter.GaussianBlur(radius=6))
            base = Image.blend(base, art_blurred, alpha=master_art_alpha)
        except Exception:
            pass

    orb_layer = Image.new("RGBA", (width_px, height_px), (0, 0, 0, 0))
    orb_draw = ImageDraw.Draw(orb_layer)
    alpha_p = 95 if is_dark else 42
    alpha_s = 88 if is_dark else 38
    alpha_a = 52 if is_dark else 28
    r1 = int(width_px * 0.28)
    orb_draw.ellipse([-r1 // 3, -r1 // 3, int(r1 * 1.4), int(r1 * 1.4)], fill=(*p_rgb, alpha_p))
    r2 = int(width_px * 0.32)
    orb_draw.ellipse([width_px - int(r2 * 1.1), height_px - int(r2 * 1.1), width_px + r2 // 3, height_px + r2 // 3], fill=(*s_rgb, alpha_s))
    r3 = int(width_px * 0.20)
    orb_draw.ellipse([int(width_px * 0.42), int(height_px * 0.18), int(width_px * 0.42) + r3, int(height_px * 0.18) + r3], fill=(*a_rgb, alpha_a))
    orb_layer = orb_layer.filter(ImageFilter.GaussianBlur(radius=int(width_px * 0.065)))
    base = Image.alpha_composite(base, orb_layer)

    if use_grid:
        hud = Image.new("RGBA", (width_px, height_px), (0, 0, 0, 0))
        hdraw = ImageDraw.Draw(hud)
        step = int(width_px / 24)
        grid_col = (255, 255, 255, 11) if is_dark else (15, 23, 42, 9)
        for x in range(0, width_px, step):
            hdraw.line([(x, 0), (x, height_px)], fill=grid_col, width=1)
        for y in range(0, height_px, step):
            hdraw.line([(0, y), (width_px, y)], fill=grid_col, width=1)

        m = int(width_px * 0.028)
        blen = int(width_px * 0.022)
        bw = max(2, int(width_px * 0.0018))
        c_col = (*p_rgb, 150)
        for cx, cy, sx, sy in (
            (m, m, 1, 1),
            (width_px - m, m, -1, 1),
            (m, height_px - m, 1, -1),
            (width_px - m, height_px - m, -1, -1),
        ):
            hdraw.line([(cx, cy), (cx + sx * blen, cy)], fill=c_col, width=bw)
            hdraw.line([(cx, cy), (cx, cy + sy * blen)], fill=c_col, width=bw)
        base = Image.alpha_composite(base, hud)

    scale_x = width_px / 13.333
    scale_y = height_px / 7.5
    card_fill = tokens["card_fill_rgba"]
    sh_alpha = 135 if is_dark else 36

    for x_in, y_in, w_in, h_in, rim_rgb in glass_cards_norm:
        x0 = int(x_in * scale_x)
        y0 = int(y_in * scale_y)
        x1 = int((x_in + w_in) * scale_x)
        y1 = int((y_in + h_in) * scale_y)
        rad = int(min(x1 - x0, y1 - y0) * 0.055)

        sh_layer = Image.new("RGBA", (width_px, height_px), (0, 0, 0, 0))
        sdraw = ImageDraw.Draw(sh_layer)
        sdraw.rounded_rectangle([x0 + 4, y0 + 10, x1 + 4, y1 + 10], radius=rad, fill=(0, 0, 0, sh_alpha))
        sh_layer = sh_layer.filter(ImageFilter.GaussianBlur(radius=16))
        base = Image.alpha_composite(base, sh_layer)

        glass = Image.new("RGBA", (width_px, height_px), (0, 0, 0, 0))
        gdraw = ImageDraw.Draw(glass)
        gdraw.rounded_rectangle(
            [x0, y0, x1, y1],
            radius=rad,
            fill=card_fill,
            outline=(*rim_rgb, 185),
            width=max(2, int(width_px * 0.0012)),
        )
        gdraw.rounded_rectangle(
            [x0 + int(rad * 0.6), y0 + 2, x1 - int(rad * 0.6), y0 + max(5, int(height_px * 0.005))],
            radius=2,
            fill=(*rim_rgb, 230),
        )
        base = Image.alpha_composite(base, glass)

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    base.convert("RGB").save(out_path, "PNG", dpi=(300, 300))
    return out_path


def run_self_test(out_pptx: str = os.path.join(tempfile.gettempdir(), "pptx_commercial_engine_selftest.pptx")) -> int:
    """Test all 4 visual presets (tactical_hud_dark, academic_glass_light, cosmos_nebula, ocean_breeze)."""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    presets = ["tactical_hud_dark", "academic_glass_light", "cosmos_nebula", "ocean_breeze"]
    with tempfile.TemporaryDirectory() as tmp_dir:
        for idx, preset_key in enumerate(presets):
            slide = prs.slides.add_slide(prs.slide_layouts[6])
            bg_png = os.path.join(tmp_dir, f"selftest_preset_{preset_key}.png")
            tokens = get_preset_tokens(preset_key)
            cards = [(0.85, 2.2, 5.6, 4.4, tokens["orb_primary"]), (6.85, 2.2, 5.6, 4.4, tokens["orb_secondary"])] if idx in (1, 2) else []
            render_glassmorphism_slide_backdrop(bg_png, width_px=1920, height_px=1080, glass_cards_norm=cards, preset=preset_key)
            set_slide_backdrop(slide, bg_png, preset=preset_key)

            tb1 = slide.shapes.add_textbox(Inches(0.85), Inches(0.65), Inches(11.6), Inches(1.2))
            apply_shape_depth(tb1)
            p1 = tb1.text_frame.paragraphs[0]
            r1 = p1.add_run()
            r1.text = f"Preset {preset_key}: 結構化認知卸載與後設認知視覺化"
            style_run(r1, role="display", size_pt=24, preset=preset_key)
            style_paragraph(p1, role="display")

            tb2 = slide.shapes.add_textbox(Inches(1.1), Inches(2.45), Inches(5.1), Inches(3.8))
            apply_shape_depth(tb2)
            p2 = tb2.text_frame.paragraphs[0]
            r2 = p2.add_run()
            r2.text = f"PRESET={preset_key.upper()} | MR-H"
            style_run(r2, role="mono", size_pt=14, color_rgb=tokens["text_Accent"], preset=preset_key)
            style_paragraph(p2, role="mono")

            inject_slide_transition(slide)
            inject_progressive_disclosure(slide, [[tb1], [tb2]])

        os.makedirs(os.path.dirname(os.path.abspath(out_pptx)), exist_ok=True)
        prs.save(out_pptx)
    print(f"PASS: pptx_commercial_engine 4-preset self-test saved to {out_pptx}")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Commercial-Grade PPTX Engine CLI & 4-Preset Self-Test.")
    parser.add_argument("--self-test", action="store_true", help="Run built-in 4-preset generation self-test.")
    parser.add_argument("--out", default=os.path.join(tempfile.gettempdir(), "pptx_commercial_engine_selftest.pptx"), help="Output PPTX path.")
    args = parser.parse_args()
    if args.self_test:
        sys.exit(run_self_test(args.out))
    print("pptx_commercial_engine v2 loaded. Pass --self-test to run verification.")
