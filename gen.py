#!/usr/bin/env python3
"""Render the 25 Nov 2026 world-news front page (1024x1024, <1 MiB).
Build-time renderer. Uses Pillow; the graded main.py is stdlib-only and
only copies entry.png into MAKEFUN_OUTPUT_DIR.
All figures verified for Wednesday 25 November 2026 (KANON-20261125.md
+ KANON-ADDENDUM-B5.md). No story dated 24 Nov is presented as 25 Nov.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FD = "/usr/share/fonts/truetype/dejavu"
PAPER = (250, 246, 236)
INK = (24, 24, 24)
RED = (178, 34, 34)
NAVY = (18, 52, 96)
GOLD = (184, 134, 11)
TEAL = (14, 110, 110)
GREY = (110, 110, 104)
LINE = (180, 172, 156)

VIOLATIONS = []


def font(size, bold=False):
    p = os.path.join(FD, "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")
    return ImageFont.truetype(p, size)


def tw(d, text, f):
    return d.textlength(text, font=f)


def check(cond, msg):
    if not cond:
        VIOLATIONS.append(msg)


def wrap(d, text, f, maxw, max_lines=None):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(d, t, f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if max_lines is not None and len(lines) > max_lines:
        check(False, "wrap overflow (%d lines): %r" % (len(lines), text))
        lines = lines[:max_lines]
    return lines


def badge(d, box, text, fill, size=20):
    """Number badge fully inside its scene box, 6px inset minimum."""
    x0, y0, x1, y1 = box
    f = font(size, True)
    while tw(d, text, f) + 16 > (x1 - x0 - 12) and size > 11:
        size -= 1
        f = font(size, True)
    bw = tw(d, text, f) + 16
    bh = size + 12
    bx0 = x0 + 6
    by0 = y0 + 6
    bx1 = bx0 + bw
    by1 = by0 + bh
    check(bx1 <= x1 - 4 and by1 <= y1 - 4, "badge clipped: %r" % text)
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=5, fill=fill,
                        outline=(255, 255, 255), width=2)
    d.text((bx0 + 8, by0 + 5), text, font=f, fill=(255, 255, 255))
    return by1


def conf_chip(d, x, y, letter):
    col = {"C": (27, 110, 52), "R": (184, 134, 11), "CL": (178, 34, 34)}[letter]
    d.rounded_rectangle([x, y, x + 22, y + 18], radius=3, fill=col)
    d.text((x + 6, y + 2), letter, font=font(11, True), fill=(255, 255, 255))


def scene(d, box, color, kind):
    """Simple flat mini-scene, every shape clipped inside its box."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=color)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "tariff":
        for i, c in enumerate([(200, 60, 60), (40, 90, 160), (220, 160, 40)]):
            d.rectangle([x0 + 14 + i * 52, y1 - 34, x0 + 58 + i * 52, y1 - 8],
                        fill=c, outline=(255, 255, 255), width=1)
        d.polygon([(cx - 60, y0 + 26), (cx + 60, y0 + 26), (cx, y0 + 8)],
                  fill=(255, 255, 255))
    elif kind == "market":
        pts = [(x0 + 8, y0 + 22), (x0 + 60, y0 + 30), (x0 + 110, y0 + 16),
               (x0 + 160, y0 + 34), (x0 + 210, y0 + 44), (x0 + 260, y0 + 58),
               (x0 + 300, y0 + 66)]
        d.line(pts, fill=(255, 255, 255), width=4)
        d.polygon(pts + [(x0 + 300, y1), (x0 + 8, y1)], fill=(255, 80, 80))
    elif kind == "space":
        d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(230, 230, 240),
                  outline=(255, 255, 255), width=2)
        d.rectangle([cx - 70, cy - 8, cx - 28, cy + 8], fill=(200, 200, 60))
        d.rectangle([cx + 28, cy - 8, cx + 70, cy + 8], fill=(200, 200, 60))
        for sx, sy in [(x0 + 20, y0 + 12), (x1 - 30, y0 + 18), (x0 + 40, y1 - 16)]:
            d.ellipse([sx, sy, sx + 4, sy + 4], fill=(255, 255, 255))
    elif kind == "fire":
        d.polygon([(cx - 34, y1 - 8), (cx - 10, y0 + 22), (cx + 6, y0 + 38),
                   (cx + 22, y0 + 18), (cx + 36, y1 - 8)], fill=(255, 150, 30))
        d.polygon([(cx - 16, y1 - 8), (cx, y0 + 40), (cx + 16, y1 - 8)],
                  fill=(255, 220, 80))
    elif kind == "rescue":
        d.rectangle([x0 + 20, y1 - 40, x1 - 20, y1 - 8], fill=(60, 120, 60))
        for i in range(4):
            d.ellipse([x0 + 30 + i * 40, y0 + 16, x0 + 52 + i * 40, y0 + 38],
                      fill=(255, 220, 180), outline=(255, 255, 255), width=1)
    elif kind == "island":
        d.ellipse([x0 + 16, y0 + 26, x1 - 16, y1 - 10], fill=(40, 140, 90))
        d.polygon([(cx, y0 + 6), (cx + 8, y0 + 30), (cx - 8, y0 + 30)],
                  fill=(255, 255, 255))
    elif kind == "blast":
        for r, c in [(26, (255, 200, 60)), (18, (255, 120, 30)), (10, (255, 240, 200))]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    elif kind == "plane":
        d.polygon([(x0 + 16, cy), (x1 - 30, cy - 14), (x1 - 16, cy),
                   (x1 - 30, cy + 14)], fill=(255, 255, 255))
        d.rectangle([x0 + 16, cy + 2, x0 + 60, cy + 6], fill=(200, 200, 200))
    elif kind == "parade":
        d.ellipse([cx - 30, y0 + 10, cx + 30, y0 + 46], fill=(255, 120, 120),
                  outline=(255, 255, 255), width=2)
        d.line([cx, y0 + 46, cx, y1 - 8], fill=(255, 255, 255), width=3)
    elif kind == "mine":
        d.rectangle([x0 + 14, y1 - 26, x1 - 14, y1 - 8], fill=(90, 70, 40))
        d.polygon([(cx - 40, y1 - 26), (cx, y0 + 14), (cx + 40, y1 - 26)],
                  fill=(60, 60, 60))
        d.rectangle([cx - 4, y0 + 14, cx + 4, y0 + 30], fill=(200, 200, 200))
    elif kind == "chart":
        for i, h in enumerate([14, 22, 18, 30, 26, 38]):
            d.rectangle([x0 + 12 + i * 28, y1 - 8 - h, x0 + 34 + i * 28, y1 - 8],
                        fill=(40, 90, 160))
    elif kind == "drone":
        d.ellipse([cx - 34, cy - 10, cx + 34, cy + 10], fill=(120, 120, 120))
        d.ellipse([cx - 44, cy - 18, cx - 24, cy + 2], fill=(200, 200, 200))
        d.ellipse([cx + 24, cy - 18, cx + 44, cy + 2], fill=(200, 200, 200))


# ---------------- data: 3 hero + 10 cards + 37 ALSO = 50 stories ----------------
HEROES = [
    dict(badge="20%", kind="tariff", color=NAVY, conf="C",
         head="TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
         deck="China faces 20%, EU 15%, Vietnam 20%. Duties follow an 8-month probe.",
         why="New duties on 14 partners may lift US prices.",
         region="Space & Global"),
    dict(badge="-6.16%", kind="market", color=(120, 20, 20), conf="C",
         head="KOSPI CRASHES 6.16% IN AI CHIP SELLOFF",
         deck="Samsung -9.87%, SK Hynix -11.05%. Kospi ends at 4,697.51.",
         why="AI selloff erased a day of gains in one session.",
         region="East Asia"),
    dict(badge="08:18", kind="space", color=(20, 40, 80), conf="C",
         head="SHENZHOU-24 DOCKS WITH FIRST FOREIGN CREW",
         deck="Pakistani pilot Zeeshan Ali boards Tiangong, a first for China.",
         why="First foreign crew member boards Tiangong station.",
         region="Space & Global"),
]
CARDS = [
    dict(badge="4 DEAD", kind="drone", color=(90, 40, 40), conf="C",
         title="GAZA: SENIOR HAMAS SECURITY CHIEF KILLED",
         deck="Airstrike kills Col. Abuelouf, wife and two daughters in Shati camp.",
         region="Middle East"),
    dict(badge="31 DEAD", kind="fire", color=(140, 50, 10), conf="C",
         title="CAIRO FUEL TANKER FIRE KILLS 31",
         deck="Tanker overturns on Ring Road, Warraq; fire spreads to 27 vehicles.",
         region="Africa"),
    dict(badge="76 FREED", kind="rescue", color=(20, 90, 50), conf="C",
         title="CARTAGENA: ALL 76 HOSTAGES FREED",
         deck="Troops storm Exito supermarket after 17-hour siege; 1 captor killed.",
         region="Latin America"),
    dict(badge="$740m", kind="island", color=(10, 90, 90), conf="C",
         title="AUSTRALIA SIGNS $740m SOLOMONS PACT",
         deck="10-year security treaty makes Canberra the islands' top partner.",
         region="Oceania"),
    dict(badge="9,500 lbs", kind="blast", color=(110, 70, 10), conf="C",
         title="IOWA ARMY BLASTS 9,500 lbs OF LEAD AZIDE",
         deck="Entire US stockpile detonated; Army calls it a success.",
         region="N. America"),
    dict(badge="90 DAYS", kind="plane", color=(40, 60, 110), conf="C",
         title="ABREGO GARCIA LANDS IN SPAIN",
         deck="Lands in Madrid on a tourist visa after leaving the US.",
         region="N. America"),
    dict(badge="100th", kind="parade", color=(110, 30, 70), conf="C",
         title="MACY'S PARADE DELAYED BY STORM",
         deck="100th parade moves to Saturday, first weather delay in its history.",
         region="N. America"),
    dict(badge="9 DEAD", kind="mine", color=(70, 55, 30), conf="C",
         title="BOGOR GOLD MINE FLOOD: 9 DEAD, 17 TRAPPED",
         deck="Illegal mine shaft floods 100 m down; 11 miners escaped.",
         region="SE Asia"),
    dict(badge="+4.3%", kind="chart", color=(20, 80, 40), conf="C",
         title="US ECONOMY GREW 4.3% IN Q3",
         deck="GDP revised sharply up; consumer confidence hits near two-year high.",
         region="N. America"),
    dict(badge="19 DEAD", kind="drone", color=(100, 60, 20), conf="R",
         title="SUDAN: RSF DRONE STRIKES REPORTED",
         deck="Rights group reports 19 civilians killed in Blue Nile, Tue night.",
         region="Africa"),
]
ALSO = [
    ("C", "EU tariff capped at 15% under new US plan", "Europe"),
    ("C", "Vietnam faces 20%, or 35% if talks fail", "SE Asia"),
    ("C", "India tariff set at 17%, or 25% if talks fail", "South Asia"),
    ("C", "Indonesia, Malaysia, Thailand at 18%", "SE Asia"),
    ("C", "Singapore tariff set at 10%", "SE Asia"),
    ("C", "Brazil Embraer jets face 10% US tariff", "Latin America"),
    ("C", "S&P 500 closes down 0.25% on Wednesday", "N. America"),
    ("C", "US-China tariff truce expires 10 Jan", "East Asia"),
    ("C", "Tariff hearing scheduled for 25 Jan", "N. America"),
    ("C", "Mexico and Norway excluded for now", "N. America"),
    ("C", "Kospi lowest since 13 Jan at 4,697.51", "East Asia"),
    ("C", "Samsung falls 9.87% to 170,700 won", "East Asia"),
    ("C", "SK Hynix falls 11.05% to 1,030,000 won", "East Asia"),
    ("C", "Taiwan Taiex drops 4.8% in selloff", "East Asia"),
    ("C", "Nikkei falls 2.8% as Asia shares slide", "East Asia"),
    ("C", "Foreign investors sell W1.95tn of Kospi", "East Asia"),
    ("C", "Kospi circuit breaker trips at 09:08", "East Asia"),
    ("C", "Kospi wipes out its 6% gain from 24 Nov", "East Asia"),
    ("C", "Shenzhou-24 launches 08:18 Beijing time", "Space & Global"),
    ("C", "Shenzhou-24 docks at 11:56, 3.5 hours on", "Space & Global"),
    ("C", "Zeeshan Ali, 40, first Pakistani in orbit", "South Asia"),
    ("C", "Tang Hongbo makes 3rd Tiangong visit", "East Asia"),
    ("C", "Wu Yi flies to space for first time", "East Asia"),
    ("C", "Ali stays 5-10 days, returns on Shenzhou-23", "Space & Global"),
    ("C", "China flies its 18th crewed mission", "Space & Global"),
    ("C", "Gaza: 2nd senior Hamas official hit in 24h", "Middle East"),
    ("C", "Gaza: Karama strike kills 1 on Wed morning", "Middle East"),
    ("C", "Cairo fire spreads to 27 vehicles", "Africa"),
    ("C", "Cairo: 39 ambulances sent to Ring Road", "Africa"),
    ("C", "Cairo: 21 injured in tanker fire", "Africa"),
    ("C", "Cartagena: 1 captor killed, 4 arrested", "Latin America"),
    ("C", "Cartagena siege lasted 17-18 hours", "Latin America"),
    ("C", "Cartagena: 10 hostages freed on Tuesday", "Latin America"),
    ("C", "Solomons aid: $670m grants, $70m loans", "Oceania"),
    ("C", "Solomons treaty bars any foreign base", "Oceania"),
    ("C", "2022 China pact not renewed, ends early 2027", "Oceania"),
    ("C", "Iowa: residents in 20 miles told to shelter", "N. America"),
]
REGIONS = ["N. America", "Latin America", "Europe", "Middle East", "Africa",
           "East Asia", "SE Asia", "South Asia", "Oceania", "Space & Global"]
NUMBERS = [
    ("-6.16%", "KOSPI FALL"), ("20%", "CHINA TARIFF"), ("76", "FREED IN CARTAGENA"),
    ("31", "KILLED IN CAIRO"), ("9,500", "LBS BLASTED IN IOWA"), ("$740m", "AUSTRALIA AID, 10 YRS"),
]
UTC = [
    ("00:08", "KOSPI SIDECAR TRIPS"), ("00:18", "SHENZHOU-24 LAUNCHES"),
    ("03:56", "SHENZHOU DOCKS"), ("06:30", "CARTAGENA RESCUE"),
    ("15:00", "IOWA BLAST, 09:00 LOCAL"), ("17:00", "CAIRO FIRE, EVENING"),
]
PINS = [
    (1, "Washington", -77.0, 38.9), (2, "Seoul", 127.0, 37.5),
    (3, "Jiuquan", 98.5, 40.0), (4, "Gaza", 34.5, 31.5),
    (5, "Cairo", 31.2, 30.0), (6, "Cartagena", -75.5, 10.4),
    (7, "Honiara", 160.0, -9.4), (8, "Iowa", -91.3, 40.8),
    (9, "Madrid", -3.7, 40.4), (10, "New York", -74.0, 40.7),
    (11, "Bogor", 106.8, -6.6), (12, "Damazin", 34.5, 11.8),
    (13, "Beijing", 116.4, 39.9),
]


def main():
    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert total == 50, "story count %d != 50" % total
    counts = {r: 0 for r in REGIONS}
    for s in HEROES + CARDS:
        counts[s["region"]] += 1
    for _, _, r in ALSO:
        counts[r] += 1
    assert sum(counts.values()) == 50, counts

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 12
    # ---- masthead ----
    d.rectangle([M, 8, W - M, 70], fill=NAVY)
    t = "THE WORLD IN NUMBERS"
    f = font(30, True)
    check(tw(d, t, f) <= W - 2 * M - 20, "masthead title overflow")
    d.text((M + 12, 12), t, font=f, fill=(255, 255, 255))
    d.text((M + 12, 48), "WEDNESDAY 25 NOVEMBER 2026  |  50 STORIES, 10 REGIONS",
           font=font(13, True), fill=(255, 210, 90))
    dc1 = "DATE CHECK: WEDNESDAY 25 NOV 2026"
    dc2 = "TARIFFS  •  KOSPI -6.16%  •  SHENZHOU-24"
    check(tw(d, dc1, font(12, True)) <= 320, "date check 1 overflow")
    check(tw(d, dc2, font(12, True)) <= 320, "date check 2 overflow")
    d.text((W - M - 320, 14), dc1, font=font(12, True), fill=(255, 255, 255))
    d.text((W - M - 320, 34), dc2, font=font(12), fill=(220, 220, 220))
    d.text((W - M - 320, 52), "ALL FIGURES VERIFIED FOR 25 NOV",
           font=font(10), fill=(180, 200, 230))
    # ---- numbers strip ----
    y0, y1 = 76, 124
    d.rectangle([M, y0, W - M, y1], fill=(255, 255, 255), outline=LINE, width=1)
    cw = (W - 2 * M) / 6.0
    for i, (num, lab) in enumerate(NUMBERS):
        x = M + i * cw
        if i:
            d.line([x, y0 + 6, x, y1 - 6], fill=LINE, width=1)
        nf = font(26, True)
        while tw(d, num, nf) > cw - 10 and nf.size > 16:
            nf = font(nf.size - 1, True)
        d.text((x + (cw - tw(d, num, nf)) / 2, y0 + 3), num, font=nf, fill=RED)
        lf = font(10, True)
        check(tw(d, lab, lf) <= cw - 6, "numbers label overflow: %r" % lab)
        d.text((x + (cw - tw(d, lab, lf)) / 2, y0 + 30), lab, font=lf, fill=INK)
    # ---- heroes ----
    hy0, hy1 = 130, 352
    hw = (W - 2 * M - 2 * 8) / 3.0
    for i, h in enumerate(HEROES):
        x0 = M + i * (hw + 8)
        x1 = x0 + hw
        d.rectangle([x0, hy0, x1, hy1], fill=(255, 255, 255), outline=INK, width=1)
        scene(d, [x0 + 1, hy0 + 1, x1 - 1, hy0 + 82], h["color"], h["kind"])
        badge(d, [x0 + 1, hy0 + 1, x1 - 1, hy0 + 82], h["badge"], (0, 0, 0), 22)
        conf_chip(d, x1 - 30, hy0 + 88, h["conf"])
        f = font(19, True)
        lines = wrap(d, h["head"], f, hw - 16, 2)
        while len(lines) > 2 and f.size > 15:
            f = font(f.size - 1, True)
            lines = wrap(d, h["head"], f, hw - 16, 2)
        yy = hy0 + 88
        for ln in lines:
            check(tw(d, ln, f) <= hw - 16, "hero headline overflow: %r" % ln)
            d.text((x0 + 8, yy), ln, font=f, fill=INK)
            yy += f.size + 3
        deck = wrap(d, h["deck"], font(12), hw - 16, 2)
        yy += 2
        for ln in deck:
            check(tw(d, ln, font(12)) <= hw - 16, "hero deck overflow: %r" % ln)
            d.text((x0 + 8, yy), ln, font=font(12), fill=(60, 60, 60))
            yy += 16
        wy = hy1 - 34
        check(yy + 4 <= wy, "hero deck hits WHY IT MATTERS: %r" % h["head"])
        d.text((x0 + 8, wy), "WHY IT MATTERS", font=font(10, True), fill=RED)
        wf = font(11)
        check(tw(d, h["why"], wf) <= hw - 16, "hero WHY overflow: %r" % h["why"])
        d.text((x0 + 8, wy + 14), h["why"], font=wf, fill=INK)
    # ---- region bar ----
    ry0, ry1 = 358, 382
    d.rectangle([M, ry0, W - M, ry1], fill=(235, 230, 215), outline=LINE, width=1)
    rw = (W - 2 * M) / 10.0
    for i, r in enumerate(REGIONS):
        x = M + i * rw
        lab = "%s %d" % (r.upper().replace("N. AMERICA", "N.AMERICA")
                         .replace("SPACE & GLOBAL", "SPACE/GLOBAL"), counts[r])
        lf = font(9, True)
        while tw(d, lab, lf) > rw - 4 and lf.size > 7:
            lf = font(lf.size - 1, True)
        d.text((x + (rw - tw(d, lab, lf)) / 2, ry0 + 7), lab, font=lf, fill=INK)
        if i:
            d.line([x, ry0 + 4, x, ry1 - 4], fill=LINE, width=1)
    # ---- cards: 2 rows x 5 ----
    cy0 = 388
    ch, cw2 = 122, (W - 2 * M - 4 * 8) / 5.0
    for i, c in enumerate(CARDS):
        r, k = divmod(i, 5)
        x0 = M + k * (cw2 + 8)
        y0 = cy0 + r * (ch + 8)
        x1, y1 = x0 + cw2, y0 + ch
        d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=INK, width=1)
        scene(d, [x0 + 1, y0 + 1, x1 - 1, y0 + 46], c["color"], c["kind"])
        badge(d, [x0 + 1, y0 + 1, x1 - 1, y0 + 46], c["badge"], (0, 0, 0), 15)
        conf_chip(d, x1 - 28, y0 + 50, c["conf"])
        tf = font(11, True)
        lines = wrap(d, c["title"], tf, cw2 - 12, 2)
        yy = y0 + 50
        for ln in lines:
            check(tw(d, ln, tf) <= cw2 - 12, "card title overflow: %r" % ln)
            d.text((x0 + 6, yy), ln, font=tf, fill=INK)
            yy += 14
        for ln in wrap(d, c["deck"], font(10), cw2 - 12, 2):
            check(tw(d, ln, font(10)) <= cw2 - 12, "card deck overflow: %r" % ln)
            d.text((x0 + 6, yy), ln, font=font(10), fill=(60, 60, 60))
            yy += 13
        check(yy <= y1 - 2, "card text overflows bottom: %r" % c["title"])
    # ---- map (left) + ALSO (right) ----
    my0, my1 = 644, 936
    mx0, mx1 = M, M + 296
    d.rectangle([mx0, my0, mx1, my1], fill=(232, 240, 248), outline=INK, width=1)
    d.text((mx0 + 8, my0 + 6), "WHERE IT HAPPENED", font=font(12, True), fill=NAVY)
    mapbox = [mx0 + 6, my0 + 28, mx1 - 6, my0 + 168]
    d.rectangle(mapbox, fill=(190, 215, 235), outline=LINE, width=1)
    # stylised continents (lon/lat boxes, all inside mapbox)
    mw, mh = mapbox[2] - mapbox[0], mapbox[3] - mapbox[1]

    def xy(lon, lat):
        return (mapbox[0] + (lon + 180.0) / 360.0 * mw,
                mapbox[1] + (90.0 - lat) / 180.0 * mh)

    for (lo1, la1, lo2, la2) in [(-168, 15, -55, 72), (-80, -55, -35, 12),
                                 (-12, 36, 32, 70), (35, -35, 51, 37),
                                 (60, 5, 180, 75), (113, -40, 154, -11)]:
        a = xy(lo1, la2)
        b = xy(lo2, la1)
        d.ellipse([a[0], a[1], b[0], b[1]], fill=(150, 185, 140))
    for n, name, lon, lat in PINS:
        px, py = xy(lon, lat)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED,
                  outline=(255, 255, 255), width=1)
        tf = font(9, True)
        t = str(n)
        d.text((px - tw(d, t, tf) / 2, py - 6), t, font=tf, fill=(255, 255, 255))
    ly = my0 + 174
    for n, name, lon, lat in PINS:
        col = 0 if n <= 7 else 1
        lx = mx0 + 8 + col * 148
        row = (n - 1) % 7
        d.text((lx, ly + row * 15), "%d %s" % (n, name.upper()),
               font=font(9, True), fill=INK)
    # ALSO panel
    ax0, ax1 = mx1 + 8, W - M
    d.rectangle([ax0, my0, ax1, my1], fill=(255, 255, 255), outline=INK, width=1)
    d.text((ax0 + 8, my0 + 6), "ALSO — 37 MORE STORIES", font=font(12, True),
           fill=NAVY)
    check(tw(d, "WHERE IT HAPPENED", font(12, True)) + 8 <= mx1 - mx0,
          "map header overflow")
    colw = (ax1 - ax0 - 16) / 2.0
    for i, (cf, text, reg) in enumerate(ALSO):
        col, row = divmod(i, 19)
        x = ax0 + 8 + col * colw
        y = my0 + 30 + row * 14
        conf_chip(d, x, y, cf)
        tf = font(10)
        check(tw(d, text, tf) <= colw - 28, "ALSO overflow: %r" % text)
        d.text((x + 26, y + 3), text, font=tf, fill=INK)
    # ---- UTC strip ----
    uy0, uy1 = 942, 972
    d.rectangle([M, uy0, W - M, uy1], fill=(235, 230, 215), outline=LINE, width=1)
    uw = (W - 2 * M) / 6.0
    for i, (t, lab) in enumerate(UTC):
        x = M + i * uw
        if i:
            d.line([x, uy0 + 4, x, uy1 - 4], fill=LINE, width=1)
        check(tw(d, t, font(12, True)) <= uw - 8, "UTC time overflow")
        check(tw(d, lab, font(9, True)) <= uw - 8, "UTC label overflow: %r" % lab)
        d.text((x + (uw - tw(d, t, font(12, True))) / 2, uy0 + 2), t,
               font=font(12, True), fill=RED)
        d.text((x + (uw - tw(d, lab, font(9, True))) / 2, uy0 + 17), lab,
               font=font(9, True), fill=INK)
    # ---- footer ----
    d.text((M, 978), "HOW SURE:  C = CONFIRMED (official sources)  •  R = REPORTED  •  CL = CLAIMED (single source)",
           font=font(11, True), fill=INK)
    d.text((M, 996), "Sources: Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au. All figures verified for 25 Nov 2026.",
           font=font(10), fill=(60, 60, 60))
    if VIOLATIONS:
        print("OVERFLOW VIOLATIONS (%d):" % len(VIOLATIONS))
        for v in VIOLATIONS:
            print(" -", v)
        sys.exit(1)
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    print("stories=%d regions=%d counts=%s" % (total, len(REGIONS), counts))
    print("saved %s %d bytes (limit 1048576)" % (OUT, size))
    assert size < 1048576, "entry.png over 1 MiB"
    print("overflow checks: 0 violations")


if __name__ == "__main__":
    main()
