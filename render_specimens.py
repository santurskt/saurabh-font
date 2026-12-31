#!/usr/bin/env python3
"""
Render publication-grade specimen images for Saurabh (सौरभ) v2.0
using HarfBuzz (hb-view) for ALL Devanagari & English text (zero tofu anywhere!).
"""

import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw

REPO_ROOT = Path(__file__).resolve().parent
TTF_DIR = REPO_ROOT / "fonts" / "ttf"
DOCS_DIR = REPO_ROOT / "docs"
DOCS_DIR.mkdir(parents=True, exist_ok=True)

IVORY_HEX = "FFFDF7"
IVORY_RGB = (255, 253, 247)
CRIMSON_HEX = "8B1E24"
CRIMSON_RGB = (139, 30, 36)
INK_HEX = "1E1B18"
MUTED_HEX = "5A5248"
RULE_RGB = (214, 206, 190)


def hb_render(font_path: Path, text: str, size: int, fg: str = INK_HEX, bg: str = IVORY_HEX, margin: int = 4) -> Image.Image:
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tf:
        tmp = tf.name
    cmd = [
        "hb-view", "-O", "png",
        f"--font-size={size}",
        f"--foreground=#{fg}",
        f"--background=#{bg}",
        f"--margin={margin}",
    ]
    if any(0x0900 <= ord(ch) <= 0x097F for ch in text):
        cmd.append("--script=deva")
    cmd.extend([str(font_path), text, "-o", tmp])
    subprocess.run(cmd, check=True, capture_output=True)
    im = Image.open(tmp).convert("RGB")
    os.unlink(tmp)
    return im


def build_weights_specimen() -> Path:
    W, H = 1420, 700
    canvas = Image.new("RGB", (W, H), IVORY_RGB)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, 14], fill=CRIMSON_RGB)

    t_main = hb_render(TTF_DIR / "Saurabh-Bold.ttf", "सौरभ — Saurabh Font Family", 54, INK_HEX, IVORY_HEX, 2)
    t_sub = hb_render(TTF_DIR / "Saurabh-Regular.ttf", "पारम्परिक गीता तथा नेपाली पुस्तक शैली  •  ५ तौल (Light – Bold)  •  SIL Open Font License 1.1", 21, MUTED_HEX, IVORY_HEX, 2)
    canvas.paste(t_main, (50, 44))
    canvas.paste(t_sub, (52, 128))
    draw.line([(48, 178), (W - 48, 178)], fill=RULE_RGB, width=2)

    weights = [
        ("Light (300)", "Saurabh-Light.ttf"),
        ("Regular (400)", "Saurabh-Regular.ttf"),
        ("Medium (500)", "Saurabh-Medium.ttf"),
        ("SemiBold (600)", "Saurabh-SemiBold.ttf"),
        ("Bold (700)", "Saurabh-Bold.ttf"),
    ]
    sample = "सौरभ नेपाली युनिकोड — श्रीमद्भगवद्गीता, झण्डा ५८९, संविधान २०८३।  Saurabh 2026"
    y = 196
    for lbl, fn in weights:
        im_lbl = hb_render(TTF_DIR / "Saurabh-SemiBold.ttf", lbl, 19, CRIMSON_HEX, IVORY_HEX, 2)
        im_txt = hb_render(TTF_DIR / fn, sample, 32, INK_HEX, IVORY_HEX, 4)
        row_h = max(im_txt.height, im_lbl.height) + 18
        if im_txt.width > W - 260:
            sc = (W - 260) / im_txt.width
            im_txt = im_txt.resize((int(im_txt.width * sc), int(im_txt.height * sc)), Image.Resampling.LANCZOS)
        canvas.paste(im_lbl, (52, y + (row_h - im_lbl.height) // 2))
        canvas.paste(im_txt, (218, y + (row_h - im_txt.height) // 2))
        y += row_h
        draw.line([(48, y), (W - 48, y)], fill=(235, 228, 214), width=1)
        y += 12

    out = DOCS_DIR / "specimen-weights.png"
    canvas.save(out)
    print(f"Saved {out} ({canvas.size[0]}x{canvas.size[1]})")
    return out


def build_document_specimen() -> Path:
    W, H = 1020, 600
    canvas = Image.new("RGB", (W, H), IVORY_RGB)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([42, 32, W - 42, 39], fill=CRIMSON_RGB)

    im_title = hb_render(TTF_DIR / "Saurabh-Bold.ttf", "श्रीमद्भगवद्गीता तथा नेपाली साहित्यिक दस्तावेज — सौरभ v2.0", 35, INK_HEX, IVORY_HEX, 2)
    im_sub = hb_render(TTF_DIR / "Saurabh-Medium.ttf", "द्वितीय अध्याय · श्लोक ४७–४८   |   Saurabh 5-Weight Book Serif Family", 22, CRIMSON_HEX, IVORY_HEX, 2)
    canvas.paste(im_title, (46, 62))
    canvas.paste(im_sub, (48, 126))
    draw.line([(42, 174), (W - 42, 174)], fill=RULE_RGB, width=2)

    shloka1 = hb_render(TTF_DIR / "Saurabh-Regular.ttf", "कर्मण्येवाधिकारस्ते मा फलेषु कदाचन।", 29, INK_HEX, IVORY_HEX, 2)
    shloka2 = hb_render(TTF_DIR / "Saurabh-Regular.ttf", "मा कर्मफलहेतुर्भूर्मा ते सङ्गोऽस्त्वकर्मणि॥ ४७ ॥", 29, INK_HEX, IVORY_HEX, 2)
    canvas.paste(shloka1, (54, 198))
    canvas.paste(shloka2, (54, 248))

    para_lines = [
        "सौरभ (Saurabh) नेपाली देवनागरी युनिकोडका लागि तयार पारिएको पारम्परिक गीता तथा",
        "पुस्तक-शैलीको ५-तौल फन्ट परिवार हो। यसमा शुद्ध नेपाली रूपका झ, ५, ८, ९ लगायत सम्पूर्ण",
        "संयुक्ताक्षरहरू (क्षत्रिय, त्रिशूल, ज्ञानी, श्रम, प्रकृति, द्वन्द्व, विद्यालय, राष्ट्र, काठमाडौँ)",
        "कुनै अतिरिक्त सेटिङ बिना नै स्वचालित रूपमा सुन्दर र स्पष्ट देखिन्छन्।",
    ]
    py = 318
    for ln in para_lines:
        im_p = hb_render(TTF_DIR / "Saurabh-Regular.ttf", ln, 25, INK_HEX, IVORY_HEX, 2)
        canvas.paste(im_p, (54, py))
        py += 44

    draw.line([(42, 514), (W - 42, 514)], fill=RULE_RGB, width=1)
    im_foot = hb_render(TTF_DIR / "Saurabh-Light.ttf", "अङ्क र अङ्ग्रेजी (Light 300):  ० १ २ ३ ४ ५ ६ ७ ८ ९   |   0 1 2 3 4 5 6 7 8 9   |   वि.सं. २०८३ · रु. १,२५,६७८.९०", 20, MUTED_HEX, IVORY_HEX, 2)
    if im_foot.width > W - 96:
        sc = (W - 96) / im_foot.width
        im_foot = im_foot.resize((int(im_foot.width * sc), int(im_foot.height * sc)), Image.Resampling.LANCZOS)
    canvas.paste(im_foot, (48, 534))

    out = DOCS_DIR / "specimen-document.png"
    canvas.save(out)
    print(f"Saved {out} ({canvas.size[0]}x{canvas.size[1]})")
    return out


def build_digits_showcase(out_path: Path) -> Path:
    W, H = 1600, 740
    canvas = Image.new("RGB", (W, H), IVORY_RGB)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, 12], fill=CRIMSON_RGB)

    im_h = hb_render(TTF_DIR / "Saurabh-Bold.ttf", "सौरभ v2.0 — परिमार्जित नेपाली र अङ्ग्रेजी अङ्क नमुना (Digits Showcase)", 38, INK_HEX, IVORY_HEX, 2)
    im_sub = hb_render(TTF_DIR / "Saurabh-Regular.ttf", "नयाँ सन्तुलित ०, शुद्ध नेपाली ५, कलात्मक कलम ८, स्पष्ट ९ र पुस्तक-शैलीका 0–9", 21, MUTED_HEX, IVORY_HEX, 2)
    canvas.paste(im_h, (48, 36))
    canvas.paste(im_sub, (50, 98))
    draw.line([(44, 142), (W - 44, 142)], fill=RULE_RGB, width=2)

    # Big hero comparison row for Regular & Bold digits
    im_big = hb_render(TTF_DIR / "Saurabh-Regular.ttf", "०  १  २  ३  ४  ५  ६  ७  ८  ९", 78, CRIMSON_HEX, IVORY_HEX, 4)
    im_big_lat = hb_render(TTF_DIR / "Saurabh-Regular.ttf", "0  1  2  3  4  5  6  7  8  9", 62, INK_HEX, IVORY_HEX, 4)
    canvas.paste(im_big, ((W - im_big.width) // 2, 160))
    canvas.paste(im_big_lat, ((W - im_big_lat.width) // 2, 266))
    draw.line([(44, 352), (W - 44, 352)], fill=RULE_RGB, width=1)

    rows = [
        ("Light 300", "Saurabh-Light.ttf"),
        ("Regular 400", "Saurabh-Regular.ttf"),
        ("Medium 500", "Saurabh-Medium.ttf"),
        ("SemiBold 600", "Saurabh-SemiBold.ttf"),
        ("Bold 700", "Saurabh-Bold.ttf"),
    ]
    line_txt = "वि.सं. २०८३  •  श्लोक ४७–४८  •  झण्डा ५८९  •  रु. १,२५,६७८.९०/-  •  २०८२/८३  •  2026"
    y = 372
    for lbl, fn in rows:
        im_l = hb_render(TTF_DIR / "Saurabh-SemiBold.ttf", lbl, 18, CRIMSON_HEX, IVORY_HEX, 2)
        im_t = hb_render(TTF_DIR / fn, line_txt, 31, INK_HEX, IVORY_HEX, 4)
        rh = max(im_t.height, im_l.height) + 14
        if im_t.width > W - 240:
            sc = (W - 240) / im_t.width
            im_t = im_t.resize((int(im_t.width * sc), int(im_t.height * sc)), Image.Resampling.LANCZOS)
        canvas.paste(im_l, (48, y + (rh - im_l.height) // 2))
        canvas.paste(im_t, (206, y + (rh - im_t.height) // 2))
        y += rh
        draw.line([(48, y), (W - 48, y)], fill=(235, 228, 214), width=1)
        y += 8

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path)
    print(f"Saved {out_path} ({canvas.size[0]}x{canvas.size[1]})")
    return out_path


if __name__ == "__main__":
    p_w = build_weights_specimen()
    p_d = build_document_specimen()
    art_dir = os.environ.get("SANTU_ART_DIR")
    if art_dir:
        ad = Path(art_dir)
        shutil.copy2(p_w, ad / "saurabh-specimen-weights.png")
        shutil.copy2(p_d, ad / "saurabh-specimen-document.png")
        build_digits_showcase(ad / "saurabh_digits_showcase.png")
