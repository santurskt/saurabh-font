#!/usr/bin/env python3
"""
Saurabh (सौरभ) v2.0 — 5-Weight Classical Calligraphic Nepali Unicode Book Serif Builder
Builds the complete 5-weight Saurabh font family (.ttf and .woff2):
  - Saurabh-Light    (300)
  - Saurabh-Regular  (400)
  - Saurabh-Medium   (500)
  - Saurabh-SemiBold (600)
  - Saurabh-Bold     (700)

Features:
  - Tight, cohesive classical Gita / Nepali literary book spacing
  - 32-degree bamboo kalam (reed-pen) calligraphic stroke contrast
  - Lyrical sweeping vowel matra arches & subtle kalam-flick stem feet
  - Signature calligraphic Purna Biram (।) and Double Danda (॥)
  - Automatic pure Nepali defaults (झ, ५, ८, ९, Nepali conjuncts/rakar)
  - Full English / Latin book-serif character set (ASCII + Latin Extended)
  - Microsoft RIBBI + Typographic (nameID 1/2/16/17) compliant 5-weight naming
  - Balanced compact document vertical metrics (USE_TYPO_METRICS)

Licensed under the SIL Open Font License 1.1 (see OFL.txt).
"""

import copy
import json
import math
import os
import zipfile
import numpy as np
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import ttProgram
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates

SRC_REGULAR = "/usr/share/fonts/truetype/annapurna/AnnapurnaSIL-Regular.ttf"
SRC_BOLD = "/usr/share/fonts/truetype/annapurna/AnnapurnaSIL-Bold.ttf"

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
DIGITS_JSON = os.path.join(REPO_ROOT, "saurabh_digits.json")
TTF_DIR = os.path.join(REPO_ROOT, "fonts", "ttf")
WEB_DIR = os.path.join(REPO_ROOT, "fonts", "webfonts")
REL_DIR = os.path.join(REPO_ROOT, "releases")

SY = 1.000

STRIP_TABLES = (
    "fpgm", "prep", "cvt ", "VDMX", "hdmx", "LTSH",
    "Feat", "Glat", "Gloc", "Silf", "Sill", "Silt",
)

COPYRIGHT_STR = (
    "Copyright (c) 2026 Saurabh Font Project. "
    "Copyright (c) 2007-2023 SIL International. "
    "Copyright 2022 The Noto Project Authors (https://github.com/notofonts/devanagari). "
    "Copyright (c) 2014, Eduardo Rodriguez Tunni. Copyright (c) 2000, Modular Infotech, Pune, INDIA. All rights reserved. "
    "Copyright (c) 2011 by Brian J. Bonislawsky DBA Astigmatic (AOETI)."
)
LICENSE_SHORT = (
    "This Font Software is licensed under the SIL Open Font License, Version 1.1. "
    "This license is available with a FAQ at: https://scripts.sil.org/OFL"
)
LICENSE_URL = "https://scripts.sil.org/OFL"

# 5-Weight Family Specifications (smooth optical staircase from Light 300 -> Bold 700)
WEIGHT_SPECS = [
    {
        "style": "Light",
        "weight_class": 300,
        "legacy_family": "Saurabh Light",
        "legacy_subfamily": "Regular",
        "full_name": "Saurabh Light",
        "ps_name": "Saurabh-Light",
        "is_bold_flag": False,
        "src": SRC_REGULAR,
        "sx": 0.954,
        # (wx, wy, angle, dot_boost, arch_stretch, foot_flare, allow_foot_flare)
        "params_deva": (2.5, -12.5, 32.0, 2.0, 1.10, 13.0, True),
        "params_mark": (2.0, -5.0, 26.0, 2.0, 1.09, 0.0, False),
        "params_latn": (1.5, -8.0, 16.0, 2.0, 1.00, 0.0, False),
        "shirorekha_nudge": -12,
        "danda_stem_w": 140,
        "danda_top_y": 1312,
        "danda_bot_y": -14,
        "danda_flare": 9,
    },
    {
        "style": "Regular",
        "weight_class": 400,
        "legacy_family": "Saurabh",
        "legacy_subfamily": "Regular",
        "full_name": "Saurabh",
        "ps_name": "Saurabh-Regular",
        "is_bold_flag": False,
        "src": SRC_REGULAR,
        "sx": 0.948,
        "params_deva": (23.0, 2.5, 32.0, 7.0, 1.10, 17.5, True),
        "params_mark": (16.0, 2.0, 26.0, 6.5, 1.09, 0.0, False),
        "params_latn": (15.5, 1.5, 16.0, 5.5, 1.00, 0.0, False),
        "shirorekha_nudge": 2,
        "danda_stem_w": 180,
        "danda_top_y": 1336,
        "danda_bot_y": -20,
        "danda_flare": 12,
    },
    {
        "style": "Medium",
        "weight_class": 500,
        "legacy_family": "Saurabh Medium",
        "legacy_subfamily": "Regular",
        "full_name": "Saurabh Medium",
        "ps_name": "Saurabh-Medium",
        "is_bold_flag": False,
        "src": SRC_BOLD,
        "sx": 0.952,
        "params_deva": (4.0, -14.0, 32.0, 3.0, 1.10, 17.5, True),
        "params_mark": (3.0, -6.0, 26.0, 3.0, 1.09, 0.0, False),
        "params_latn": (3.0, -9.0, 16.0, 2.5, 1.00, 0.0, False),
        "shirorekha_nudge": -13,
        "danda_stem_w": 196,
        "danda_top_y": 1344,
        "danda_bot_y": -24,
        "danda_flare": 13,
    },
    {
        "style": "SemiBold",
        "weight_class": 600,
        "legacy_family": "Saurabh SemiBold",
        "legacy_subfamily": "Regular",
        "full_name": "Saurabh SemiBold",
        "ps_name": "Saurabh-SemiBold",
        "is_bold_flag": False,
        "src": SRC_BOLD,
        "sx": 0.955,
        "params_deva": (12.5, -5.5, 32.0, 5.0, 1.10, 18.5, True),
        "params_mark": (9.0, -2.0, 26.0, 4.5, 1.09, 0.0, False),
        "params_latn": (9.0, -3.5, 16.0, 4.0, 1.00, 0.0, False),
        "shirorekha_nudge": -5,
        "danda_stem_w": 212,
        "danda_top_y": 1354,
        "danda_bot_y": -28,
        "danda_flare": 14,
    },
    {
        "style": "Bold",
        "weight_class": 700,
        "legacy_family": "Saurabh",
        "legacy_subfamily": "Bold",
        "full_name": "Saurabh Bold",
        "ps_name": "Saurabh-Bold",
        "is_bold_flag": True,
        "src": SRC_BOLD,
        "sx": 0.958,
        "params_deva": (21.0, 2.5, 32.0, 6.5, 1.10, 19.5, True),
        "params_mark": (14.5, 1.5, 26.0, 6.0, 1.09, 0.0, False),
        "params_latn": (14.5, 1.5, 16.0, 5.0, 1.00, 0.0, False),
        "shirorekha_nudge": 2,
        "danda_stem_w": 228,
        "danda_top_y": 1364,
        "danda_bot_y": -32,
        "danda_flare": 15,
    },
]


def get_glyph_categories(font):
    """Classify glyphs into Devanagari bases/spacing matras, zero-width marks, and Latin."""
    cmap = font.getBestCmap()
    rev_cmap = {}
    for cp, gn in cmap.items():
        rev_cmap.setdefault(gn, []).append(cp)

    hmtx = font["hmtx"]
    marks = set()
    latin = set()
    devanagari = set()

    for gn in font.getGlyphOrder():
        adv, _ = hmtx[gn]
        cps = rev_cmap.get(gn, [])
        is_deva = (
            gn.startswith("uni09")
            or gn.startswith("uniA8E")
            or gn.startswith("uniA8F")
            or gn.startswith("uni1CD")
            or gn.startswith("uni1CE")
            or gn.startswith("uni1CF")
            or any(0x0900 <= cp <= 0x097F or 0xA8E0 <= cp <= 0xA8FF for cp in cps)
        )
        if adv == 0:
            marks.add(gn)
        elif is_deva:
            devanagari.add(gn)
        else:
            latin.add(gn)

    # Keep only non-shirorekha marks in marks; spacing uni093F (ि) & uni0940 (ी)
    # carry a shirorekha bar and stay in devanagari for exact 1-unit alignment.
    for gn in list(devanagari):
        if (
            gn.startswith("uni0941")
            or gn.startswith("uni0942")
            or gn.startswith("uni0943")
            or gn.startswith("uni0944")
            or gn.startswith("uni0947")
            or gn.startswith("uni0948")
            or gn.startswith("uni094D")
        ):
            marks.add(gn)

    return devanagari, marks, latin


def sculpt_artistic_contour(
    pts,
    wx,
    wy,
    angle_deg,
    sx,
    sy,
    dot_boost=6.5,
    arch_stretch=1.10,
    foot_flare=17.0,
    is_deva=True,
    allow_foot_flare=True,
):
    """
    Miter-joined 32-degree kalam (reed-pen) calligraphic contour sculpting in Y-up space,
    with lyrical upward sweep on above-shirorekha vowel arches and classical kalam-flick
    stem feet near the baseline.
    """
    n = len(pts)
    if n < 3:
        return [(int(round(x * sx)), int(round(y * sy))) for x, y in pts]

    arr = np.array(pts, dtype=np.float64)
    bw = float(arr[:, 0].max() - arr[:, 0].min())
    bh = float(arr[:, 1].max() - arr[:, 1].min())

    if bw < 265.0 and bh < 265.0:
        loc_wx = dot_boost
        loc_wy = dot_boost
        rad = 0.0
    else:
        loc_wx = wx
        loc_wy = wy
        rad = math.radians(angle_deg)

    ux, uy = math.cos(rad), math.sin(rad)
    vx, vy = -math.sin(rad), math.cos(rad)

    def support(nx, ny):
        du = nx * ux + ny * uy
        dv = nx * vx + ny * vy
        return loc_wx * (du * du) + loc_wy * (dv * dv)

    edge_normals = []
    for i in range(n):
        p0 = arr[i]
        j = (i + 1) % n
        steps = 0
        while np.hypot(arr[j][0] - p0[0], arr[j][1] - p0[1]) < 1e-6 and steps < n:
            j = (j + 1) % n
            steps += 1
        d = arr[j] - p0
        L = math.hypot(d[0], d[1])
        edge_normals.append((0.0, 0.0) if L < 1e-6 else (-d[1] / L, d[0] / L))

    max_shift = 1.55 * max(abs(loc_wx), abs(loc_wy), 1.0)
    new_pts = []

    for i in range(n):
        prev_idx = (i - 1) % n
        steps = 0
        while np.hypot(arr[i][0] - arr[prev_idx][0], arr[i][1] - arr[prev_idx][1]) < 1e-6 and steps < n:
            prev_idx = (prev_idx - 1) % n
            steps += 1

        n1x, n1y = edge_normals[prev_idx]
        n2x, n2y = edge_normals[i]

        s1 = support(n1x, n1y)
        s2 = support(n2x, n2y)

        det = n1x * n2y - n1y * n2x
        dot = n1x * n2x + n1y * n2y

        if abs(det) > 0.24 and dot > -0.82:
            dx = (s1 * n2y - s2 * n1y) / det
            dy = (n1x * s2 - n2x * s1) / det
            mag = math.hypot(dx, dy)
            if mag > max_shift:
                sc = max_shift / mag
                dx *= sc
                dy *= sc
        else:
            nx = n1x + n2x
            ny = n1y + n2y
            L = math.hypot(nx, ny)
            if L > 1e-6:
                nx /= L
                ny /= L
                s = support(nx, ny)
                dx, dy = s * nx, s * ny
            else:
                dx, dy = 0.0, 0.0

        px = arr[i][0] + dx
        py = arr[i][1] + dy

        if is_deva:
            if py > 1340.0 and arch_stretch != 1.0:
                py = 1340.0 + (py - 1340.0) * arch_stretch

            if allow_foot_flare and foot_flare > 0.0 and -35.0 <= arr[i][1] <= 118.0:
                nx_avg = n1x + n2x
                t = max(0.0, 1.0 - max(0.0, arr[i][1]) / 118.0)
                if nx_avg < -0.35:
                    px -= foot_flare * t * 0.42
                elif nx_avg > 0.35:
                    px += foot_flare * t * 0.68
                    py -= foot_flare * t * 0.34

        new_pts.append((int(round(px * sx)), int(round(py * sy))))

    return new_pts


def refine_dandas(font, spec):
    """Signature calligraphic Nepali Purna Biram (।) and Double Danda (॥)."""
    glyf = font["glyf"]
    hmtx = font["hmtx"]

    sx = spec["sx"]
    stem_w = spec["danda_stem_w"]
    top_y = spec["danda_top_y"]
    bot_y = spec["danda_bot_y"]
    flare = spec["danda_flare"]
    bevel = int(round(stem_w * 0.64))

    def make_kalam_bar(x0):
        x1 = x0 + stem_w
        return [
            (x0 - flare // 2, top_y),
            (x1 + flare // 3, top_y - bevel),
            (x1, top_y - bevel - 85),
            (x1, bot_y + 110),
            (x1 + flare, bot_y - 6),
            (x0 - flare // 3, bot_y + bevel),
            (x0, bot_y + bevel + 90),
            (x0, top_y - 90),
        ]

    if "uni0964" in glyf:
        g = glyf["uni0964"]
        if g.numberOfContours > 0:
            adv = int(round(740 * sx))
            x0 = (adv - stem_w) // 2 + 25
            pts = make_kalam_bar(x0)
            g.coordinates = type(g.coordinates)(pts)
            g.endPtsOfContours = [len(pts) - 1]
            g.flags = bytearray([1] * len(pts))
            g.numberOfContours = 1
            g.program = ttProgram.Program()
            g.recalcBounds(glyf)
            hmtx["uni0964"] = (adv, g.xMin)

    if "uni0965" in glyf:
        g = glyf["uni0965"]
        if g.numberOfContours > 0:
            gap = 172 + (spec["weight_class"] - 300) // 25
            adv = int(round(1040 * sx))
            total_w = 2 * stem_w + gap
            x0 = (adv - total_w) // 2 + 20
            p1 = make_kalam_bar(x0)
            p2 = make_kalam_bar(x0 + stem_w + gap)
            pts = p1 + p2
            g.coordinates = type(g.coordinates)(pts)
            g.endPtsOfContours = [len(p1) - 1, len(pts) - 1]
            g.flags = bytearray([1] * len(pts))
            g.numberOfContours = 2
            g.program = ttProgram.Program()
            g.recalcBounds(glyf)
            hmtx["uni0965"] = (adv, g.xMin)


def transform_gpos(font, sx, sy, shirorekha_y_shift):
    """Synchronize all GPOS anchors and ValueRecords with (sx, sy) and shirorekha top edge."""
    if "GPOS" not in font:
        return
    gpos = font["GPOS"].table

    abvm_lookups = set()
    for fr in gpos.FeatureList.FeatureRecord:
        if fr.FeatureTag == "abvm":
            abvm_lookups.update(fr.Feature.LookupListIndex)

    def fix_anchor(a, y_nudge=0):
        if a is None:
            return
        a.XCoordinate = int(round(a.XCoordinate * sx))
        new_y = int(round(a.YCoordinate * sy))
        if y_nudge and a.YCoordinate >= 1120:
            new_y += y_nudge
        a.YCoordinate = new_y

    def fix_val(v):
        if v is None:
            return
        if getattr(v, "XPlacement", None):
            v.XPlacement = int(round(v.XPlacement * sx))
        if getattr(v, "YPlacement", None):
            v.YPlacement = int(round(v.YPlacement * sy))
        if getattr(v, "XAdvance", None):
            v.XAdvance = int(round(v.XAdvance * sx))
        if getattr(v, "YAdvance", None):
            v.YAdvance = int(round(v.YAdvance * sy))

    for lk_idx, lk in enumerate(gpos.LookupList.Lookup):
        y_nudge = shirorekha_y_shift if lk_idx in abvm_lookups else 0
        for st in lk.SubTable:
            ltype = lk.LookupType
            if ltype == 1:
                if isinstance(getattr(st, "Value", None), list):
                    for v in st.Value:
                        fix_val(v)
                else:
                    fix_val(getattr(st, "Value", None))
            elif ltype == 2:
                if st.Format == 1:
                    for pset in st.PairSet:
                        for pvr in pset.PairValueRecord:
                            fix_val(pvr.Value1)
                            fix_val(pvr.Value2)
                elif st.Format == 2:
                    for c1 in st.Class1Record:
                        for c2 in c1.Class2Record:
                            fix_val(c2.Value1)
                            fix_val(c2.Value2)
            elif ltype == 3:
                for er in st.EntryExitRecord:
                    fix_anchor(er.EntryAnchor)
                    fix_anchor(er.ExitAnchor)
            elif ltype == 4:
                for mr in st.MarkArray.MarkRecord:
                    fix_anchor(mr.MarkAnchor)
                for br in st.BaseArray.BaseRecord:
                    for a in br.BaseAnchor:
                        fix_anchor(a, y_nudge=y_nudge)
            elif ltype == 5:
                for mr in st.MarkArray.MarkRecord:
                    fix_anchor(mr.MarkAnchor)
                for la in st.LigatureArray.LigatureAttach:
                    for cr in la.ComponentRecord:
                        for a in cr.LigatureAnchor:
                            fix_anchor(a, y_nudge=y_nudge)
            elif ltype == 6:
                for mr in st.Mark1Array.MarkRecord:
                    fix_anchor(mr.MarkAnchor)
                for m2 in st.Mark2Array.Mark2Record:
                    for a in m2.Mark2Anchor:
                        fix_anchor(a)


def set_nepali_defaults_in_gsub(font):
    """Enable pure Nepali (NEP) typography by default across dev2, deva, and DFLT."""
    if "GSUB" not in font:
        return
    gsub = font["GSUB"].table

    nep_feature_indices = None
    nep_locl_idx = None

    for sr in gsub.ScriptList.ScriptRecord:
        if sr.ScriptTag == "dev2":
            for lr in sr.Script.LangSysRecord:
                if lr.LangSysTag == "NEP ":
                    nep_feature_indices = list(lr.LangSys.FeatureIndex)
                    for fi in nep_feature_indices:
                        if gsub.FeatureList.FeatureRecord[fi].FeatureTag == "locl":
                            nep_locl_idx = fi
                    break

    if nep_feature_indices is None:
        raise RuntimeError("Could not find dev2 NEP LangSys in GSUB")

    for sr in gsub.ScriptList.ScriptRecord:
        if sr.ScriptTag == "dev2":
            extra_opt = []
            for fi in sr.Script.DefaultLangSys.FeatureIndex:
                tag = gsub.FeatureList.FeatureRecord[fi].FeatureTag
                if tag in ("cv22", "ss17") and fi not in nep_feature_indices:
                    extra_opt.append(fi)
            sr.Script.DefaultLangSys.FeatureIndex = sorted(set(nep_feature_indices + extra_opt))
            sr.Script.DefaultLangSys.FeatureCount = len(sr.Script.DefaultLangSys.FeatureIndex)
        elif sr.ScriptTag in ("deva", "DFLT"):
            if nep_locl_idx is not None and nep_locl_idx not in sr.Script.DefaultLangSys.FeatureIndex:
                sr.Script.DefaultLangSys.FeatureIndex = sorted(
                    set(list(sr.Script.DefaultLangSys.FeatureIndex) + [nep_locl_idx])
                )
                sr.Script.DefaultLangSys.FeatureCount = len(sr.Script.DefaultLangSys.FeatureIndex)


def update_metadata_and_metrics(font, spec):
    """Set RIBBI + Typographic 5-weight naming, SIL OFL 1.1 attribution, and book metrics."""
    style = spec["style"]
    ps_name = spec["ps_name"]
    is_bold_flag = spec["is_bold_flag"]
    unique_id = f"2.000;SRBH;{ps_name}"
    version_str = "Version 2.000"
    desc_str = (
        "Saurabh (सौरभ) v2.0 is a 5-weight classical calligraphic Nepali Unicode Devanagari "
        "book serif family (Light, Regular, Medium, SemiBold, Bold) with tight book spacing, "
        "32-degree kalam stroke contrast, automatic Nepali forms (झ, ५, ८, ९), and full English support."
    )

    name_table = newTable("name")
    name_table.names = []

    records = {
        0: COPYRIGHT_STR,
        1: spec["legacy_family"],
        2: spec["legacy_subfamily"],
        3: unique_id,
        4: spec["full_name"],
        5: version_str,
        6: ps_name,
        8: "Saurabh Font Project",
        9: "Saurabh Font Project",
        10: desc_str,
        13: LICENSE_SHORT,
        14: LICENSE_URL,
        16: "Saurabh",
        17: style,
        19: "सौरभ नेपाली युनिकोड फन्ट — श्रीमद्भगवद्गीता, साहित्य र दस्तावेज। ०१२३४५६७८९",
    }

    orig_name = font["name"]
    for rec in orig_name.names:
        if rec.nameID >= 256 and rec.platformID == 3 and rec.platEncID == 1 and rec.langID == 0x0409:
            records[rec.nameID] = rec.toUnicode()

    for nid, text in sorted(records.items()):
        name_table.setName(text, nid, 3, 1, 0x0409)
        if nid in (0, 1, 2, 3, 4, 5, 6, 8, 9, 13, 14, 16, 17):
            ascii_text = text.encode("ascii", "ignore").decode("ascii")
            name_table.setName(ascii_text, nid, 1, 0, 0)

    font["name"] = name_table

    # Compact, cohesive Gita / printed book vertical rhythm (~1.29x UPM)
    typo_asc = 1850
    typo_desc = -730
    typo_gap = 60
    win_asc = 2280
    win_desc = 940

    hhea = font["hhea"]
    hhea.ascent = typo_asc
    hhea.descent = typo_desc
    hhea.lineGap = typo_gap

    os2 = font["OS/2"]
    if os2.version < 4:
        os2.version = 4
    os2.achVendID = "SRBH"
    os2.usWeightClass = spec["weight_class"]
    os2.sTypoAscender = typo_asc
    os2.sTypoDescender = typo_desc
    os2.sTypoLineGap = typo_gap
    os2.usWinAscent = win_asc
    os2.usWinDescent = win_desc
    # USE_TYPO_METRICS (bit 7) + BOLD (bit 5) only for Bold 700, else REGULAR (bit 6)
    os2.fsSelection = (1 << 7) | ((1 << 5) if is_bold_flag else (1 << 6))
    os2.fsType = 0

    head = font["head"]
    head.fontRevision = 2.0
    head.macStyle = 1 if is_bold_flag else 0

    gasp = newTable("gasp")
    gasp.gaspRange = {0xFFFF: 0x000F}
    font["gasp"] = gasp


_DIGITS_CACHE = None


def refine_digits(font, spec):
    """Install redesigned classical book-serif Devanagari (०–९), Nepali ८/५/९, fractions & English (0–9)."""
    global _DIGITS_CACHE
    if _DIGITS_CACHE is None:
        with open(DIGITS_JSON, "r", encoding="utf-8") as fp:
            _DIGITS_CACHE = json.load(fp)

    w_data = _DIGITS_CACHE[spec["style"]]
    glyf = font["glyf"]
    hmtx = font["hmtx"]

    for gn, data in w_data.items():
        if gn not in glyf:
            continue
        g = glyf[gn]
        g.numberOfContours = len(data["ends"])
        g.coordinates = GlyphCoordinates([tuple(p) for p in data["pts"]])
        g.endPtsOfContours = list(data["ends"])
        g.flags = bytearray(data["flags"])
        g.program = ttProgram.Program()
        g.recalcBounds(glyf)
        hmtx[gn] = (int(data["adv"]), int(g.xMin))

    # Prevent standard ligatures (`liga`) from auto-converting slash dates (e.g. १/२/२०८३)
    # into vulgar fractions while preserving `frac` for both `fraction` (U+2044) and `slash`.
    if "GSUB" in font:
        gsub = font["GSUB"].table
        liga_recs = [fr for fr in gsub.FeatureList.FeatureRecord if fr.FeatureTag == "liga"]
        frac_lks = set()
        for fr in gsub.FeatureList.FeatureRecord:
            if fr.FeatureTag == "frac":
                frac_lks.update(fr.Feature.LookupListIndex)

        cloned_map = {}
        for fr in liga_recs:
            new_indices = []
            for li in fr.Feature.LookupListIndex:
                lk = gsub.LookupList.Lookup[li]
                has_digit_slash = False
                for st in lk.SubTable:
                    sub = st.ExtSubTable if lk.LookupType == 7 else st
                    if hasattr(sub, "ligatures"):
                        for k, ligs in sub.ligatures.items():
                            if "096" in k and any("slash" in lig.Component for lig in ligs):
                                has_digit_slash = True
                                break
                if has_digit_slash:
                    if li in frac_lks:
                        if li not in cloned_map:
                            new_lk = copy.deepcopy(lk)
                            for st in new_lk.SubTable:
                                sub = st.ExtSubTable if new_lk.LookupType == 7 else st
                                if hasattr(sub, "ligatures"):
                                    for k in list(sub.ligatures.keys()):
                                        if "096" in k:
                                            kept = [lig for lig in sub.ligatures[k] if "slash" not in lig.Component]
                                            if kept:
                                                sub.ligatures[k] = kept
                                            else:
                                                del sub.ligatures[k]
                            new_li = len(gsub.LookupList.Lookup)
                            gsub.LookupList.Lookup.append(new_lk)
                            gsub.LookupList.LookupCount = len(gsub.LookupList.Lookup)
                            cloned_map[li] = new_li
                        new_indices.append(cloned_map[li])
                    else:
                        for st in lk.SubTable:
                            sub = st.ExtSubTable if lk.LookupType == 7 else st
                            if hasattr(sub, "ligatures"):
                                for k in list(sub.ligatures.keys()):
                                    if "096" in k:
                                        kept = [lig for lig in sub.ligatures[k] if "slash" not in lig.Component]
                                        if kept:
                                            sub.ligatures[k] = kept
                                        else:
                                            del sub.ligatures[k]
                        new_indices.append(li)
                else:
                    new_indices.append(li)
            fr.Feature.LookupListIndex = new_indices
            fr.Feature.LookupCount = len(new_indices)


def build_weight(spec):
    ps_name = spec["ps_name"]
    sx = spec["sx"]
    print(f"Building {ps_name} (weight={spec['weight_class']})...")
    font = TTFont(spec["src"])

    for tbl in STRIP_TABLES:
        if tbl in font:
            del font[tbl]

    devanagari, marks, latin = get_glyph_categories(font)

    params_deva = spec["params_deva"]
    params_mark = spec["params_mark"]
    params_latn = spec["params_latn"]

    glyf = font["glyf"]
    hmtx = font["hmtx"]

    for gn in font.getGlyphOrder():
        g = glyf[gn]
        if hasattr(g, "program"):
            g.program = ttProgram.Program()

        if gn == ".notdef":
            continue

        is_deva = gn in devanagari or gn in marks
        if gn in marks:
            wx, wy, ang, dot_b, arch_s, flare, allow_fl = params_mark
        elif gn in devanagari:
            wx, wy, ang, dot_b, arch_s, flare, allow_fl = params_deva
        else:
            wx, wy, ang, dot_b, arch_s, flare, allow_fl = params_latn

        if g.numberOfContours > 0:
            coords = list(g.coordinates)
            new_coords = []
            start = 0
            for end in g.endPtsOfContours:
                contour = coords[start : end + 1]
                new_coords.extend(
                    sculpt_artistic_contour(
                        contour,
                        wx,
                        wy,
                        ang,
                        sx,
                        SY,
                        dot_boost=dot_b,
                        arch_stretch=arch_s,
                        foot_flare=flare,
                        is_deva=is_deva,
                        allow_foot_flare=allow_fl,
                    )
                )
                start = end + 1
            for idx, (nx, ny) in enumerate(new_coords):
                g.coordinates[idx] = (nx, ny)
            g.recalcBounds(glyf)
        elif g.isComposite():
            for comp in g.components:
                if hasattr(comp, "x") and hasattr(comp, "y"):
                    comp.x = int(round(comp.x * sx))
                    comp.y = int(round(comp.y * SY))
            g.recalcBounds(glyf)

        adv, lsb = hmtx[gn]
        if gn == "space":
            new_adv = int(round(adv * sx * 0.84))
        elif adv > 0:
            new_adv = int(round(adv * sx))
        else:
            new_adv = 0
        new_lsb = g.xMin if g.numberOfContours != 0 else int(round(lsb * sx))
        hmtx[gn] = (new_adv, new_lsb)

    refine_dandas(font, spec)
    refine_digits(font, spec)
    transform_gpos(font, sx, SY, spec["shirorekha_nudge"])
    set_nepali_defaults_in_gsub(font)
    update_metadata_and_metrics(font, spec)

    os.makedirs(TTF_DIR, exist_ok=True)
    os.makedirs(WEB_DIR, exist_ok=True)

    ttf_path = os.path.join(TTF_DIR, f"{ps_name}.ttf")
    woff2_path = os.path.join(WEB_DIR, f"{ps_name}.woff2")

    font.save(ttf_path)
    font.flavor = "woff2"
    font.save(woff2_path)
    font.close()

    print(f"  -> {ttf_path} ({os.path.getsize(ttf_path):,} bytes)")
    print(f"  -> {woff2_path} ({os.path.getsize(woff2_path):,} bytes)")


def write_web_css():
    blocks = []
    for spec in WEIGHT_SPECS:
        ps = spec["ps_name"]
        wc = spec["weight_class"]
        blocks.append(
            f"""@font-face {{
  font-family: 'Saurabh';
  src: url('./{ps}.woff2') format('woff2');
  font-weight: {wc};
  font-style: normal;
  font-display: swap;
}}"""
        )
    css_path = os.path.join(WEB_DIR, "saurabh.css")
    with open(css_path, "w", encoding="utf-8") as fp:
        fp.write("/* Saurabh (सौरभ) v2.0 — 5-Weight Nepali Unicode Book Serif */\n\n" + "\n\n".join(blocks) + "\n")
    print(f"  -> {css_path}")


def write_ofl_license():
    ofl_text = """Copyright (c) 2026 Saurabh Font Project
Copyright (c) 2007-2023 SIL International.
Copyright 2022 The Noto Project Authors (https://github.com/notofonts/devanagari)
Copyright (c) 2014, Eduardo Rodriguez Tunni. Copyright (c) 2000, Modular Infotech, Pune, INDIA. All rights reserved. Copyright (c) 2011 by Brian J. Bonislawsky DBA Astigmatic (AOETI) (astigma@astigmatic.com). All rights reserved.

This Font Software is licensed under the SIL Open Font License, Version 1.1.
This license is copied below, and is also available with a FAQ at:
https://scripts.sil.org/OFL


-----------------------------------------------------------
SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
-----------------------------------------------------------

PREAMBLE
The goals of the Open Font License (OFL) are to stimulate worldwide
development of collaborative font projects, to support the font creation
efforts of academic and linguistic communities, and to provide a free and
open framework in which fonts may be shared and improved in partnership
with others.

The OFL allows the licensed fonts to be used, studied, modified and
redistributed freely as long as they are not sold by themselves. The
fonts, including any derivative works, can be bundled, embedded,
redistributed and/or sold with any software provided that any reserved
names are not used by derivative works. The fonts and derivatives,
however, cannot be released under any other type of license. The
requirement for fonts to remain under this license does not apply
to any document created using the fonts or their derivatives.

DEFINITIONS
"Font Software" refers to the set of files released by the Copyright
Holder(s) under this license and clearly marked as such. This may
include source files, build scripts and documentation.

"Reserved Font Name" refers to any names specified as such after the
copyright statement(s).

"Original Version" refers to the collection of Font Software components as
distributed by the Copyright Holder(s).

"Modified Version" refers to any derivative made by adding to, deleting,
or substituting -- in part or in whole -- any of the components of the
Original Version, by changing formats or by porting the Font Software to a
new environment.

"Author" refers to any designer, engineer, programmer, technical
writer or other person who contributed to the Font Software.

PERMISSION & CONDITIONS
Permission is hereby granted, free of charge, to any person obtaining
a copy of the Font Software, to use, study, copy, merge, embed, modify,
redistribute, and sell modified and unmodified copies of the Font
Software, subject to the following conditions:

1) Neither the Font Software nor any of its individual components,
in Original or Modified Versions, may be sold by itself.

2) Original or Modified Versions of the Font Software may be bundled,
redistributed and/or sold with any software, provided that each copy
contains the above copyright notice and this license. These can be
included either as stand-alone text files, human-readable headers or
in the appropriate machine-readable metadata fields within text or
binary files as long as those fields can be easily viewed by the user.

3) No Modified Version of the Font Software may use the Reserved Font
Name(s) unless explicit written permission is granted by the corresponding
Copyright Holder. This restriction only applies to the primary font name as
presented to the users.

4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
Software shall not be used to promote, endorse or advertise any
Modified Version, except to acknowledge the contribution(s) of the
Copyright Holder(s) and the Author(s) or with their explicit written
permission.

5) The Font Software, modified or unmodified, in part or in whole,
must be distributed entirely under this license, and must not be
distributed under any other license. The requirement for fonts to
remain under this license does not apply to any document created
using the Font Software.

TERMINATION
This license becomes null and void if any of the above conditions are
not met.

DISCLAIMER
THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
INCLUDING ANY GENERAL, SPECIAL, DIRECT, INDIRECT, INCIDENTAL, SPECIAL,
EXEMPLARY, OR CONSEQUENTIAL DAMAGES ARISING FROM, OUT OF OR IN CONNECTION
WITH THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM OTHER DEALINGS
IN THE FONT SOFTWARE.
"""
    ofl_path = os.path.join(REPO_ROOT, "OFL.txt")
    with open(ofl_path, "w", encoding="utf-8") as fp:
        fp.write(ofl_text)
    print(f"  -> {ofl_path}")


def package_release_zip():
    os.makedirs(REL_DIR, exist_ok=True)
    zip_path = os.path.join(REL_DIR, "Saurabh-Font-v2.0.0.zip")
    prefix = "Saurabh-Font-v2.0.0"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for spec in WEIGHT_SPECS:
            ps = spec["ps_name"]
            zf.write(os.path.join(TTF_DIR, f"{ps}.ttf"), f"{prefix}/ttf/{ps}.ttf")
            zf.write(os.path.join(WEB_DIR, f"{ps}.woff2"), f"{prefix}/webfonts/{ps}.woff2")
        zf.write(os.path.join(WEB_DIR, "saurabh.css"), f"{prefix}/webfonts/saurabh.css")
        zf.write(os.path.join(REPO_ROOT, "OFL.txt"), f"{prefix}/OFL.txt")
        zf.write(os.path.join(REPO_ROOT, "README.md"), f"{prefix}/README.md")
    print(f"  -> {zip_path} ({os.path.getsize(zip_path):,} bytes)")


if __name__ == "__main__":
    for spec in WEIGHT_SPECS:
        build_weight(spec)
    write_web_css()
    write_ofl_license()
    package_release_zip()
    print("\nSaurabh v2.0 5-weight family build complete!")
