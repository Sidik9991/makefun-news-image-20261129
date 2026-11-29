# render.py — atlas page renderer for news-image-20261129.
# Written fresh in this session. Layout: masthead, KPI strip, 3 pictured
# leads, 12 pictured panels (4x3), UTC timeline, numbered pin map +
# region bar, 2-column digest, DATE CHECK, footer. Hard audit: any text
# that cannot fit its box after shrinking to its floor, any pin pair
# closer than 18 px, or a PNG over 1 MiB FAILS the build — nothing is
# silently truncated. Deterministic: no randomness, no network, no clock.
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

import data29 as D

PAGE_W, PAGE_H = 1024, 1024
PAD = 16
INNER = PAGE_W - 2 * PAD  # 992

INK = (18, 18, 20)
PAPER = (250, 248, 243)
RED = (178, 24, 24)
NAVY = (24, 38, 62)
GREY = (110, 108, 102)
RULE = (205, 200, 190)
KPI_FILL = (238, 234, 226)
CARD = (255, 255, 255)
SEA = (214, 226, 232)
LAND = (232, 222, 200)
TAG_FILL = {"CLAIM": (178, 24, 24), "REPORTED": (146, 96, 0),
            "OFFICIAL": (24, 90, 52)}

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

_cache = {}


class AuditFail(Exception):
    pass


def fnt(path, size):
    k = (path, size)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(path, size)
    return _cache[k]


def width_of(dr, s, f):
    return dr.textlength(s, font=f)


def greedy_wrap(dr, s, f, max_w):
    out, cur = [], ""
    for w in s.split():
        trial = (cur + " " + w).strip()
        if width_of(dr, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            if width_of(dr, w, f) > max_w:
                raise AuditFail(f"single word wider than box: {w!r}")
            cur = w
    if cur:
        out.append(cur)
    return out


def shrink_fit(dr, s, path, top, bottom, max_w, max_lines):
    """Shrink font until text wraps into max_lines. Raises, never clips."""
    for size in range(top, bottom - 1, -1):
        f = fnt(path, size)
        lines = greedy_wrap(dr, s, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
    raise AuditFail(f"cannot fit in {max_lines} lines: {s!r}")


def draw_wrapped(dr, x, y, s, path, top, bottom, max_w, max_lines,
                 fill=INK, lh=None):
    f, lines = shrink_fit(dr, s, path, top, bottom, max_w, max_lines)
    step = lh or int(f.size * 1.18)
    for i, ln in enumerate(lines):
        dr.text((x, y + i * step), ln, font=f, fill=fill)
    return y + len(lines) * step


# ------------------------------------------------------------------ scenes
# Each pictogram is drawn on its own tile and pasted (hard clip), then
# zoomed 1.6x about the centre so the art fills the tile.

def pictogram(kind, w, h):
    tile = Image.new("RGB", (w, h), (232, 228, 220))
    dr = ImageDraw.Draw(tile)
    cx, cy = w // 2, h // 2
    if kind == "ballot":
        dr.rectangle([0, 0, w, h], fill=(36, 68, 110))
        dr.rectangle([cx - 36, cy - 6, cx + 36, cy + 32], fill=PAPER)
        dr.rectangle([cx - 36, cy - 6, cx + 36, cy + 4], fill=RED)
        dr.polygon([(cx - 22, cy + 14), (cx - 12, cy + 24), (cx + 22, cy)],
                   fill=(24, 90, 52))
        dr.rectangle([cx - 8, cy - 34, cx + 8, cy - 12], fill=(220, 214, 200))
    elif kind == "tanker":
        dr.rectangle([0, 0, w, h], fill=(28, 52, 74))
        dr.polygon([(cx - 44, cy - 2), (cx + 44, cy - 2), (cx + 36, cy + 16),
                    (cx - 36, cy + 16)], fill=(180, 60, 40))
        dr.rectangle([cx - 14, cy - 18, cx + 14, cy - 2], fill=(220, 214, 200))
        dr.rectangle([cx - 2, cy - 28, cx + 2, cy - 18], fill=(220, 214, 200))
        for yy in (cy + 24, cy + 32):
            pts = [(x, yy + 3 * math.sin(x / 7.0)) for x in range(0, w + 4, 4)]
            pts += [(w, h), (0, h)]
            dr.polygon(pts, fill=(120, 180, 210))
        dr.ellipse([cx - 40, cy - 40, cx - 26, cy - 26], fill=(240, 180, 60))
        for ang in range(0, 360, 45):
            a = math.radians(ang)
            dr.line([cx - 33 + 8 * math.cos(a), cy - 33 + 8 * math.sin(a),
                     cx - 33 + 12 * math.cos(a), cy - 33 + 12 * math.sin(a)],
                    fill=(240, 180, 60), width=2)
    elif kind == "troops":
        dr.rectangle([0, 0, w, h], fill=(52, 66, 48))
        dr.ellipse([cx - 30, cy - 30, cx + 30, cy + 6], fill=(90, 110, 80))
        dr.rectangle([cx - 34, cy + 2, cx + 34, cy + 8], fill=(60, 76, 56))
        dr.rectangle([cx - 22, cy + 8, cx + 22, cy + 40], fill=(120, 130, 100))
        dr.rectangle([cx - 4, cy + 8, cx + 4, cy + 40], fill=(178, 24, 24))
        dr.line([cx + 34, cy - 30, cx + 34, cy + 2], fill=(240, 180, 60),
                width=3)
        dr.polygon([(cx + 34, cy - 30), (cx + 48, cy - 24), (cx + 34, cy - 18)],
                   fill=(240, 180, 60))
    elif kind == "handshake":
        dr.rectangle([0, 0, w, h], fill=(38, 70, 60))
        dr.ellipse([cx - 36, cy - 16, cx - 2, cy + 14], fill=(240, 210, 180))
        dr.ellipse([cx + 2, cy - 16, cx + 36, cy + 14], fill=(210, 180, 150))
        dr.polygon([(cx - 12, cy - 8), (cx + 12, cy - 8), (cx, cy + 12)],
                   fill=PAPER)
        dr.rectangle([cx - 40, cy + 22, cx + 40, cy + 26], fill=RED)
    elif kind == "drone":
        dr.rectangle([0, 0, w, h], fill=(44, 52, 66))
        dr.ellipse([cx - 26, cy - 8, cx + 26, cy + 8], fill=(220, 220, 215))
        dr.ellipse([cx - 6, cy - 4, cx + 6, cy + 4], fill=RED)
        for sx in (-30, 30):
            dr.line([cx + sx - 16, cy - 14, cx + sx + 16, cy - 14],
                    fill=(240, 240, 235), width=3)
            dr.line([cx + sx, cy - 8, cx + sx, cy + 10], fill=(200, 200, 195),
                    width=3)
        dr.line([cx, cy + 8, cx, cy + 26], fill=(240, 240, 235), width=3)
        dr.ellipse([cx - 5, cy + 24, cx + 5, cy + 34], fill=(240, 180, 60))
    elif kind == "blast":
        dr.rectangle([0, 0, w, h], fill=(66, 44, 30))
        for r, col in ((34, (240, 180, 60)), (24, (240, 120, 40)),
                       (14, (250, 240, 220))):
            pts = []
            for k in range(16):
                ang = math.pi * k / 8
                rr = r if k % 2 == 0 else r * 0.55
                pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
            dr.polygon(pts, fill=col)
        dr.ellipse([cx - 46, cy + 22, cx - 22, cy + 38], fill=(200, 195, 185))
        dr.ellipse([cx + 18, cy + 24, cx + 44, cy + 40], fill=(180, 175, 165))
    elif kind == "cross":
        dr.rectangle([0, 0, w, h], fill=(250, 250, 248))
        dr.rectangle([cx - 8, cy - 26, cx + 8, cy + 26], fill=RED)
        dr.rectangle([cx - 26, cy - 8, cx + 26, cy + 8], fill=RED)
        dr.rectangle([cx - 34, cy + 28, cx + 34, cy + 32], fill=GREY)
    elif kind == "hack":
        dr.rectangle([0, 0, w, h], fill=(30, 34, 44))
        dr.rectangle([cx - 34, cy - 24, cx + 34, cy + 18], fill=(220, 226, 232))
        dr.rectangle([cx - 40, cy + 18, cx + 40, cy + 24], fill=(150, 158, 166))
        dr.ellipse([cx - 12, cy - 14, cx + 12, cy + 10], fill=(24, 90, 52))
        dr.rectangle([cx - 4, cy - 2, cx + 4, cy + 8], fill=(250, 250, 248))
        dr.line([cx - 20, cy - 30, cx + 20, cy + 26], fill=RED, width=4)
    elif kind == "note":
        dr.rectangle([0, 0, w, h], fill=(24, 38, 62))
        dr.ellipse([cx - 22, cy + 8, cx - 2, cy + 24], fill=(240, 180, 60))
        dr.ellipse([cx + 14, cy - 2, cx + 34, cy + 14], fill=(240, 180, 60))
        dr.line([cx - 4, cy + 14, cx - 4, cy - 26], fill=(240, 180, 60),
                width=4)
        dr.line([cx + 32, cy + 4, cx + 32, cy - 32], fill=(240, 180, 60),
                width=4)
        dr.line([cx - 4, cy - 26, cx + 32, cy - 32], fill=(240, 180, 60),
                width=4)
    elif kind == "vote":
        dr.rectangle([0, 0, w, h], fill=(250, 248, 243))
        dr.rectangle([cx - 30, cy - 30, cx + 30, cy + 30], fill=CARD,
                     outline=NAVY, width=3)
        dr.rectangle([cx - 22, cy - 22, cx + 22, cy + 22], fill=(238, 234, 226))
        dr.polygon([(cx - 16, cy + 2), (cx - 6, cy + 12), (cx + 18, cy - 12)],
                   fill=(24, 90, 52))
    elif kind == "coin":
        dr.rectangle([0, 0, w, h], fill=(24, 38, 62))
        dr.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], fill=(240, 180, 60))
        dr.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], outline=NAVY, width=2)
        dr.text((cx - 9, cy - 18), "$", font=fnt(SANS_B, 34), fill=NAVY)
    elif kind == "oil":
        dr.rectangle([0, 0, w, h], fill=(40, 44, 52))
        dr.rectangle([cx - 26, cy - 28, cx + 26, cy + 30], fill=(60, 70, 84))
        dr.rectangle([cx - 26, cy - 28, cx + 26, cy - 20], fill=(90, 100, 116))
        dr.rectangle([cx - 26, cy - 4, cx + 26, cy + 2], fill=(90, 100, 116))
        dr.rectangle([cx - 26, cy + 20, cx + 26, cy + 26], fill=(90, 100, 116))
        dr.text((cx - 20, cy - 16), "OIL", font=fnt(SANS_B, 13),
                fill=(240, 180, 60))
    elif kind == "march":
        dr.rectangle([0, 0, w, h], fill=(96, 44, 44))
        for i, (ox, col) in enumerate(((-26, (250, 248, 243)),
                                       (0, (240, 180, 60)),
                                       (26, (220, 214, 200)))):
            dr.ellipse([cx + ox - 8, cy - 22, cx + ox + 8, cy - 6], fill=col)
            dr.polygon([(cx + ox - 10, cy - 2), (cx + ox + 10, cy - 2),
                        (cx + ox + 14, cy + 34), (cx + ox - 14, cy + 34)],
                       fill=col)
        dr.rectangle([cx - 40, cy - 34, cx + 40, cy - 28], fill=RED)
    elif kind == "boat":
        dr.rectangle([0, 0, w, h], fill=(30, 70, 96))
        dr.polygon([(cx - 36, cy - 4), (cx + 36, cy - 4), (cx + 26, cy + 14),
                    (cx - 26, cy + 14)], fill=(200, 140, 60))
        dr.polygon([(cx, cy - 4), (cx, cy - 30), (cx + 22, cy - 4)],
                   fill=(250, 248, 243))
        for yy in (cy + 22, cy + 32):
            pts = [(x, yy + 3 * math.sin(x / 8.0)) for x in range(0, w + 4, 4)]
            pts += [(w, h), (0, h)]
            dr.polygon(pts, fill=(160, 205, 230))
    elif kind == "ball":
        dr.rectangle([0, 0, w, h], fill=(38, 90, 52))
        dr.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], fill=(250, 250, 248))
        dr.polygon([(cx, cy - 12), (cx + 11, cy - 4), (cx + 7, cy + 10),
                    (cx - 7, cy + 10), (cx - 11, cy - 4)], fill=INK)
        for ang in (90, 210, 330):
            a = math.radians(ang)
            dr.line([cx, cy, cx + 26 * math.cos(a), cy + 26 * math.sin(a)],
                    fill=GREY, width=2)
    else:
        raise AuditFail(f"unknown pictogram {kind!r}")
    zoom = tile.resize((int(w * 1.6), int(h * 1.6)), Image.LANCZOS)
    return zoom.crop(((zoom.width - w) // 2, (zoom.height - h) // 2,
                      (zoom.width + w) // 2, (zoom.height + h) // 2))


# -------------------------------------------------------------------- map
# Simplified continent outlines (my own coordinates, equirectangular).
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-85, 80), (-80, 73),
     (-65, 60), (-55, 47), (-60, 45), (-70, 42), (-75, 35), (-80, 32),
     (-81, 26), (-90, 21), (-95, 19), (-105, 20), (-110, 23), (-115, 30),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-65, -28), (-62, -35), (-58, -38), (-65, -45), (-68, -52),
     (-66, -55), (-70, -54), (-73, -50), (-73, -40), (-72, -30), (-70, -18),
     (-75, -15), (-79, -8), (-80, 1)],
    [(-17, 15), (-17, 21), (-10, 31), (-5, 35), (10, 37), (20, 32),
     (30, 31), (32, 31), (35, 28), (37, 22), (40, 15), (43, 12), (48, 11),
     (51, 12), (48, 5), (42, -1), (40, -10), (38, -18), (35, -25),
     (32, -29), (28, -33), (20, -35), (17, -32), (15, -27), (12, -18),
     (13, -10), (12, -5), (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 12)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 50), (2, 51),
     (5, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62), (10, 64),
     (13, 68), (18, 70), (25, 71), (30, 70), (35, 68), (40, 68), (50, 69),
     (60, 69), (70, 72), (80, 73), (90, 75), (100, 76), (110, 74),
     (120, 73), (130, 72), (140, 72), (150, 70), (160, 70), (170, 67),
     (178, 65), (178, 62), (170, 60), (162, 56), (158, 52), (150, 59),
     (142, 54), (142, 45), (135, 43), (130, 42), (127, 40), (126, 38),
     (122, 38), (120, 32), (118, 25), (110, 20), (108, 12), (105, 9),
     (103, 7), (100, 8), (98, 10), (95, 16), (92, 21), (89, 22), (86, 20),
     (80, 15), (77, 8), (75, 12), (72, 20), (68, 23), (62, 25), (58, 25),
     (55, 26), (52, 28), (50, 29), (48, 30), (44, 29), (40, 32), (36, 36),
     (33, 36), (30, 36), (26, 38), (23, 36), (20, 40), (18, 40), (15, 44),
     (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 38)],
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10),
     (125, -9), (130, -4), (128, 0), (125, 2), (120, 0), (115, 3),
     (110, 1), (105, 2), (100, 5)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (114, -21)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 35), (140, 38),
     (141, 41), (143, 43), (145, 44), (142, 44), (140, 42), (139, 37),
     (137, 36), (133, 35), (131, 33)],
    [(167, -45), (170, -42), (173, -40), (175, -38), (177, -38),
     (175, -41), (172, -43), (168, -46)],
    [(120, 22), (121, 23), (122, 25), (121, 25), (120, 24)],
]


def project(lon, lat, box):
    mx, my, mw, mh = box
    x = mx + (lon + 180.0) / 360.0 * mw
    y = my + (85.0 - lat) / 143.0 * mh
    return (int(round(x)), int(round(y)))


def spread(points, min_d, box, iters=300):
    mx, my, mw, mh = box
    pts = [[p[0], p[1]] for p in points]
    for _ in range(iters):
        moved = False
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[j][0] - pts[i][0]
                dy = pts[j][1] - pts[i][1]
                dist = math.hypot(dx, dy)
                if 0.01 < dist < min_d:
                    push = (min_d - dist) / 2.0
                    ux, uy = dx / dist, dy / dist
                    pts[i][0] -= ux * push
                    pts[i][1] -= uy * push
                    pts[j][0] += ux * push
                    pts[j][1] += uy * push
                    moved = True
                elif dist <= 0.01:
                    pts[j][0] += 1.0
                    moved = True
        for p in pts:
            p[0] = max(mx + 9, min(mx + mw - 9, p[0]))
            p[1] = max(my + 9, min(my + mh - 9, p[1]))
        if not moved:
            break
    return pts


def closest_pair(pts):
    best = 1e9
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            best = min(best, math.hypot(pts[j][0] - pts[i][0],
                                        pts[j][1] - pts[i][1]))
    return best


# ------------------------------------------------------------------- page
def render(out_path):
    counts = D.validate()
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    dr = ImageDraw.Draw(img)
    x0 = PAD

    # ---- masthead
    y = 10
    dr.text((x0, y), "THE WORLD IN ONE DAY  ·  MAKE.FUN NEWS ATLAS",
            font=fnt(SANS_B, 11), fill=GREY)
    y = 26
    f, lines = shrink_fit(dr, D.DATE_LINE, SERIF_B, 54, 40, INNER, 1)
    dr.text((x0, y), lines[0], font=f, fill=INK)
    y = 84
    f, lines = shrink_fit(dr, D.SUBHEAD, SANS_B, 15, 11, INNER, 1)
    dr.text((x0, y), lines[0], font=f, fill=RED)
    dr.line([x0, 108, x0 + INNER, 108], fill=INK, width=2)
    badge = "37 STORIES · 10 REGIONS · 15 PICTURED"
    bw = int(width_of(dr, badge, fnt(SANS_B, 10))) + 16
    dr.rectangle([x0 + INNER - bw, 8, x0 + INNER, 24], fill=NAVY)
    dr.text((x0 + INNER - bw + 8, 10), badge, font=fnt(SANS_B, 10),
            fill=(255, 255, 255))

    # ---- KPI strip
    y = 116
    kw = (INNER - 5 * 6) // 6
    for i, (val, lab) in enumerate(D.KPI):
        bx = x0 + i * (kw + 6)
        dr.rectangle([bx, y, bx + kw, y + 34], fill=KPI_FILL)
        vf, vl = shrink_fit(dr, val, SANS_B, 14, 10, kw - 10, 1)
        dr.text((bx + (kw - width_of(dr, vl[0], vf)) / 2, y + 3), vl[0],
                font=vf, fill=INK)
        lf = fnt(SANS, 8)
        dr.text((bx + (kw - width_of(dr, lab, lf)) / 2, y + 21), lab,
                font=lf, fill=GREY)

    # ---- leads
    y = 158
    lw = (INNER - 2 * 7) // 3
    lead_h = 330
    for i, L in enumerate(D.LEADS):
        lx = x0 + i * (lw + 7)
        dr.rectangle([lx, y, lx + lw, y + lead_h], fill=CARD,
                     outline=RULE, width=1)
        img.paste(pictogram(L["art"], lw, 148), (lx, y))
        dr.rectangle([lx, y + 148, lx + lw, y + 148], fill=RULE)
        ty = y + 154
        dr.text((lx + 8, ty), L["kicker"], font=fnt(SANS_B, 10), fill=RED)
        ty += 16
        ty = draw_wrapped(dr, lx + 8, ty, L["headline"], SERIF_B, 21, 17,
                          lw - 16, 2, lh=24)
        ty = draw_wrapped(dr, lx + 8, ty + 2, L["deck"], SANS, 12, 10,
                          lw - 16, 2, lh=15)
        by = y + lead_h - 40
        dr.rectangle([lx, by, lx + lw, by + 24], fill=RED)
        bf, bl = shrink_fit(dr, L["banner"], SANS_B, 12, 9, lw - 12, 1)
        dr.text((lx + (lw - width_of(dr, bl[0], bf)) / 2, by + 5), bl[0],
                font=bf, fill=(255, 255, 255))
        dr.text((lx + 8, by + 27), "Source: " + L["source"],
                font=fnt(SANS, 8), fill=GREY)
        dr.text((lx + lw - 14, by + 27), f"#{L['n']}",
                font=fnt(SANS_B, 9), fill=RED)

    # ---- panels: 4 columns x 3 rows
    y = 496
    pw = (INNER - 3 * 8) // 4
    ph, pgap = 92, 6
    for r in range(3):
        for c in range(4):
            p = D.PANELS[r * 4 + c]
            px = x0 + c * (pw + 8)
            py = y + r * (ph + pgap)
            dr.rectangle([px, py, px + pw, py + ph], fill=CARD,
                         outline=RULE, width=1)
            img.paste(pictogram(p["art"], 64, ph), (px, py))
            tx = px + 72
            tw = pw - 80
            tag = p["tag"]
            tf = fnt(SANS_B, 8)
            twd = int(width_of(dr, tag, tf)) + 8
            dr.rectangle([tx, py + 5, tx + twd, py + 16],
                         fill=TAG_FILL[tag])
            dr.text((tx + 4, py + 6), tag, font=tf, fill=(255, 255, 255))
            dr.text((tx + twd + 5, py + 6), f"#{p['n']}",
                    font=fnt(SANS_B, 9), fill=RED)
            ty = py + 20
            ty = draw_wrapped(dr, tx, ty, p["headline"], SANS_B, 11, 10,
                              tw, 2, lh=13)
            ty = draw_wrapped(dr, tx, ty + 1, p["line"], SANS, 9, 8, tw, 2,
                              lh=11)
            dr.text((tx, py + ph - 12), p["source"], font=fnt(SANS, 7),
                    fill=GREY)

    # ---- UTC timeline
    y = 790
    dr.rectangle([x0, y, x0 + INNER, y + 28], fill=NAVY)
    dr.text((x0 + 6, y + 8), "UTC", font=fnt(SANS_B, 9),
            fill=(240, 180, 60))
    tx = x0 + 40
    tw = (INNER - 40) // 7
    for t, ev in D.TIMELINE:
        s = f"{t}  {ev}"
        f, lines = shrink_fit(dr, s, SANS, 9, 8, tw - 6, 1)
        dr.text((tx, y + 8), lines[0], font=f, fill=(255, 255, 255))
        tx += tw

    # ---- map + digest
    y = 824
    map_w, map_h = 300, 126
    dr.rectangle([x0, y, x0 + map_w, y + map_h], fill=SEA, outline=RULE)
    dr.text((x0 + 6, y + 3), "WHERE IT HAPPENED — 15 PINNED",
            font=fnt(SANS_B, 9), fill=NAVY)
    box = (x0 + 4, y + 16, map_w - 8, map_h - 44)
    for poly in CONTINENTS:
        dr.polygon([project(lon, lat, box) for lon, lat in poly], fill=LAND)
    raw = [project(s["pin"][0], s["pin"][1], box)
           for s in D.LEADS + D.PANELS]
    pts = spread(raw, 22, box)
    md = closest_pair(pts)
    if md < 18:
        raise AuditFail(f"map pins too close after repulsion: {md:.1f}px")
    for (s, p) in zip(D.LEADS + D.PANELS, pts):
        dr.ellipse([p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7], fill=RED,
                   outline=(255, 255, 255), width=1)
        nf = fnt(SANS_B, 8)
        ns = str(s["n"])
        dr.text((p[0] - width_of(dr, ns, nf) / 2, p[1] - 6), ns, font=nf,
                fill=(255, 255, 255))
    present = [(r, counts[r]) for r in D.REGION_BAR_ORDER if counts[r]]
    half = (len(present) + 1) // 2
    for li, chunk in enumerate((present[:half], present[half:])):
        rb = "  ·  ".join(f"{r} {v}" for r, v in chunk)
        rf, rl = shrink_fit(dr, rb, SANS, 8, 7, map_w - 8, 1)
        dr.text((x0 + 4, y + map_h - 27 + li * 12), rl[0], font=rf, fill=NAVY)

    # digest, 2 columns x 11 rows
    dx = x0 + map_w + 12
    dw = (INNER - map_w - 12) // 2
    dr.text((dx, y), "THE REST OF THE DAY", font=fnt(SANS_B, 10), fill=INK)
    dr.line([dx, y + 14, x0 + INNER, y + 14], fill=RULE, width=1)
    rows = 11
    rh = (map_h - 18) / rows
    for i, (t, src, _r) in enumerate(D.DIGEST):
        col = i // rows
        row = i % rows
        ex = dx + col * dw
        ey = y + 18 + row * rh
        s = f"• {t} — {src}"
        f, lines = shrink_fit(dr, s, SANS, 9, 8, dw - 6, 1)
        dr.text((ex, ey), lines[0], font=f, fill=INK)

    # ---- DATE CHECK
    y = 956
    dr.rectangle([x0, y, x0 + INNER, y + 34], fill=(244, 238, 228),
                 outline=RULE)
    items = "   ·   ".join(t for t, _when in D.DATE_CHECK)
    s = "DATE CHECK — NOT 29 NOV:  " + items
    f, lines = shrink_fit(dr, s, SANS, 9, 8, INNER - 12, 2)
    if len(lines) != 2:
        raise AuditFail(f"DATE CHECK must be exactly 2 lines, got "
                        f"{len(lines)}")
    for i, ln in enumerate(lines):
        dr.text((x0 + 6, y + 3 + i * 15), ln, font=f, fill=INK)

    # ---- footer
    y = 994
    ftr = ("KEY:  CLAIM = unverified claim  ·  REPORTED = reported, not "
           "independently confirmed  ·  OFFICIAL = official statement or "
           "court record")
    ff, fl = shrink_fit(dr, ftr, SANS, 9, 8, INNER, 1)
    dr.text((x0, y), fl[0], font=ff, fill=GREY)
    srcs = ("SOURCES: EL PAÍS · FRANCE 24 · XINHUA · ANADOLU · AP · "
            "AL JAZEERA · NPR · EURONEWS · H.UA · CBS · AFP · STRAITS "
            "TIMES · ITV · AV CLUB · BBC · LE MONDE · YONHAP · CNBC · "
            "SCMP · REUTERS · FIFA · SKY · CBC · GUARDIAN · RFI")
    sf, sl = shrink_fit(dr, srcs, SANS, 8, 7, INNER, 1)
    dr.text((x0, y + 13), sl[0], font=sf, fill=GREY)

    img.save(out_path, "PNG", optimize=True)
    size = os.path.getsize(out_path)
    if size > 1048576:
        raise AuditFail(f"PNG too big: {size} bytes")
    print(f"OK {out_path} {img.size} {size} bytes; "
          f"min pin distance {md:.1f}px; regions {counts}")


if __name__ == "__main__":
    render(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
