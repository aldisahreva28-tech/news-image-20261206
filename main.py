#!/usr/bin/env python3
"""Sunday Globe -- one image summing up the world news of Sunday 6 December 2026.

Draws a newspaper front page (1024x1024 PNG) with PIL only: no network,
no randomness, no timestamps -- two runs produce byte-identical output.
Writes to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
"""

import os

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024

PAPER = (246, 241, 231)
INK = (25, 23, 19)
INK_SOFT = (74, 68, 60)
RED = (179, 38, 30)
TEAL = (15, 107, 107)
ORANGE = (201, 84, 10)
PURPLE = (91, 58, 142)
AMBER = (138, 90, 0)
GREEN = (30, 107, 52)
CARD = (255, 253, 247)
RULE = (25, 23, 19)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    return ImageFont.truetype(path, size)


SERIF_BOLD = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, label, color):
    fnt = SANS_BOLD(17)
    w = draw.textlength(label, font=fnt) + 16
    draw.rounded_rectangle([x, y, x + w, y + 26], radius=4, fill=color)
    draw.text((x + 8, y + 4), label, font=fnt, fill=(255, 255, 255))
    return w


def draw_mine_scene(draw, x, y, w, h):
    """Desert mountains, mine entrance, smoke -- Reko Diq, Balochistan."""
    draw.rectangle([x, y, x + w, y + h], fill=(233, 214, 178))
    draw.ellipse([x + w - 70, y + 14, x + w - 26, y + 58], fill=(240, 178, 90))
    # far mountains
    draw.polygon([(x, y + h), (x + 70, y + 55), (x + 150, y + h)], fill=(188, 152, 104))
    draw.polygon([(x + 110, y + h), (x + 210, y + 40), (x + 310, y + h)], fill=(168, 128, 84))
    draw.polygon([(x + 250, y + h), (x + 330, y + 62), (x + w, y + h)], fill=(188, 152, 104))
    # ground
    draw.rectangle([x, y + h - 52, x + w, y + h], fill=(146, 108, 66))
    # mine entrance (dark arch)
    draw.rectangle([x + 130, y + h - 108, x + 250, y + h - 52], fill=(58, 44, 30))
    draw.pieslice([x + 130, y + h - 148, x + 250, y + h - 28], 180, 360, fill=(58, 44, 30))
    # support beams
    draw.rectangle([x + 140, y + h - 104, x + 150, y + h - 52], fill=(96, 72, 44))
    draw.rectangle([x + 230, y + h - 104, x + 240, y + h - 52], fill=(96, 72, 44))
    # smoke puffs
    for cx, cy, r in [(x + 96, y + 52, 22), (x + 122, y + 34, 26), (x + 152, y + 52, 20)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 116, 108))
    # warning triangle
    tx, ty = x + w - 84, y + h - 96
    draw.polygon([(tx, ty + 44), (tx + 24, ty), (tx + 48, ty + 44)], fill=(240, 200, 40))
    draw.rectangle([tx + 21, ty + 14, tx + 27, ty + 32], fill=(25, 23, 19))
    draw.rectangle([tx + 21, ty + 35, tx + 27, ty + 40], fill=(25, 23, 19))


def draw_ballot_scene(draw, x, y, w, h):
    """Ballot box with a ballot paper and a big check -- election day."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 235, 232))
    # big check mark, left
    draw.line([(x + 28, y + 52), (x + 58, y + 78), (x + 108, y + 18)],
              fill=(15, 107, 107), width=12, joint="curve")
    # ballot box, right of centre
    draw.rectangle([x + 250, y + 44, x + 380, y + h - 6], fill=(15, 107, 107))
    draw.rectangle([x + 242, y + 32, x + 388, y + 48], fill=(11, 84, 84))
    draw.rectangle([x + 300, y + 38, x + 330, y + 43], fill=(246, 241, 231))
    # ballot paper going in
    draw.polygon([(x + 306, y + 4), (x + 326, y + 4), (x + 323, y + 38), (x + 309, y + 38)],
                 fill=(255, 253, 247))


def draw_f1_scene(draw, x, y, w, h):
    """Checkered flag and a race car -- Abu Dhabi season finale."""
    draw.rectangle([x, y, x + w, y + h], fill=(253, 232, 214))
    # checkered band, top right
    sq = 13
    for row in range(2):
        for col in range(10):
            if (row + col) % 2 == 0:
                draw.rectangle([x + 320 + col * sq, y + 8 + row * sq,
                                x + 320 + (col + 1) * sq, y + 8 + (row + 1) * sq],
                               fill=INK)
    # speed lines
    for i, yy in enumerate((y + 22, y + 34, y + 46)):
        draw.line([(x + 16, yy), (x + 84 + i * 12, yy)], fill=ORANGE, width=4)
    # car body
    draw.rounded_rectangle([x + 130, y + 52, x + 380, y + 76], radius=10, fill=(201, 84, 10))
    draw.polygon([(x + 210, y + 52), (x + 232, y + 36), (x + 282, y + 36),
                  (x + 300, y + 52)], fill=(179, 60, 6))
    # rear wing
    draw.rectangle([x + 118, y + 40, x + 128, y + 56], fill=INK)
    draw.rectangle([x + 112, y + 36, x + 134, y + 43], fill=INK)
    # wheels
    for cx in (x + 168, x + 340):
        draw.ellipse([cx - 17, y + 66, cx + 17, y + 92], fill=INK)
        draw.ellipse([cx - 7, y + 73, cx + 7, y + 87], fill=(200, 200, 200))
    # number
    draw.text((x + 246, y + 54), "6", font=SANS_BOLD(20), fill=(255, 255, 255))


def draw_protest_scene(draw, x, y, w, h):
    """Crowd silhouettes and placards -- Beirut street protests."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 224, 242))
    # placards
    for px, py, pw in [(x + 40, y + 8, 96), (x + 180, y + 4, 104), (x + 330, y + 10, 92)]:
        draw.rectangle([px, py, px + pw, py + 34], fill=(255, 253, 247), outline=INK, width=2)
        draw.line([(px + pw // 2, py + 34), (px + pw // 2, py + 56)], fill=INK, width=3)
    draw.text((x + 52, y + 14), "5th DAY", font=SANS_BOLD(15), fill=PURPLE)
    # crowd heads and shoulders
    for i, cx in enumerate(range(x + 34, x + w - 10, 62)):
        cy = y + 76
        draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(58, 44, 30) if i % 3 else INK)
        draw.pieslice([cx - 22, cy + 8, cx + 22, cy + 34], 180, 360, fill=(58, 44, 30) if i % 3 else INK)


def draw_tunnel_scene(draw, x, y, w, h):
    """Tunnel arch, road and flames -- Fujian expressway fire."""
    draw.rectangle([x, y, x + w, y + h], fill=(40, 38, 34))
    # tunnel mouth
    draw.pieslice([x + 150, y + 2, x + 315, y + 96], 180, 360, fill=(90, 82, 72))
    draw.pieslice([x + 172, y + 24, x + 293, y + 96], 180, 360, fill=(20, 18, 16))
    # road
    draw.polygon([(x + 150, y + h), (x + 205, y + 66), (x + 260, y + 66), (x + 315, y + h)],
                 fill=(70, 68, 64))
    draw.line([(x + 232, y + 70), (x + 232, y + h)], fill=(240, 200, 40), width=3)
    # flames
    for fx, fy, s in [(x + 212, y + 56, 14), (x + 232, y + 48, 18), (x + 252, y + 58, 12)]:
        draw.polygon([(fx - s, fy + s), (fx, fy - s), (fx + s, fy + s)], fill=(240, 120, 20))
        draw.polygon([(fx - s // 2, fy + s // 2), (fx, fy - s // 2), (fx + s // 2, fy + s // 2)],
                     fill=(250, 210, 60))
    # smoke
    for cx, cy, r in [(x + 60, y + 24, 13), (x + 410, y + 30, 14)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 116, 108))


def draw_euro_ball(draw, x, y, r):
    """A football: white circle, black patches."""
    draw.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=INK, width=3)
    draw.polygon([(x, y - 14), (x + 13, y - 4), (x + 8, y + 12), (x - 8, y + 12), (x - 13, y - 4)],
                 fill=INK)
    for ang in (200, 250, 300, 340, 20, 70, 110, 160):
        import math
        ax = x + int(0.82 * r * math.cos(math.radians(ang)))
        ay = y + int(0.82 * r * math.sin(math.radians(ang)))
        draw.ellipse([ax - 6, ay - 6, ax + 6, ay + 6], fill=INK)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 118], fill=INK)
    d.text((24, 22), "THE SUNDAY GLOBE", font=SERIF_BOLD(46), fill=(246, 241, 231))
    d.text((24, 84), "WORLD NEWS IN ONE PAGE", font=SANS_BOLD(20), fill=(240, 200, 90))
    d.text((788, 28), "SUNDAY", font=SANS_BOLD(22), fill=(246, 241, 231))
    d.text((788, 58), "6 DECEMBER 2026", font=SANS_BOLD(22), fill=(240, 200, 90))
    d.line([(0, 118), (W, 118)], fill=RED, width=6)

    # ---- lead story: Pakistan mine siege -------------------------------
    lx, ly, lw, lh = 20, 132, 984, 240
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=10, fill=CARD, outline=RULE, width=2)
    draw_mine_scene(d, lx + 14, ly + 14, 372, lh - 28)
    tx = lx + 404
    kicker(d, tx, ly + 16, "PAKISTAN  ·  LEAD STORY", RED)
    d.text((tx, ly + 52), "Siege ends at Reko Diq mine:", font=SANS_BOLD(33), fill=INK)
    d.text((tx, ly + 92), "8 hostages dead", font=SANS_BOLD(33), fill=INK)
    body = ("Militants stormed Barrick's copper-gold mine in Balochistan. "
            "All seven attackers were killed; eight hostages died — one "
            "Australian, two South Africans, five Pakistanis. Operations "
            "are suspended.")
    lines = wrap(d, body, SANS(19), lw - 404 - 28)
    text_block(d, tx, ly + 132, lines, SANS(19), INK_SOFT, 23)

    # ---- grid of four stories ------------------------------------------
    stories = [
        ("NORTHERN CYPRUS  ·  VOTE", TEAL, draw_ballot_scene,
         "Cyprus votes for a new parliament",
         "Voters elect all 50 Assembly seats and local councils together "
         "for the first time. The CTP is tipped to win."),
        ("ABU DHABI  ·  FORMULA 1", ORANGE, draw_f1_scene,
         "F1 finale: Hadjar on maiden pole",
         "Isack Hadjar takes his first pole for the Abu Dhabi season "
         "finale. Kimi Antonelli is already world champion."),
        ("LEBANON  ·  BEIRUT", PURPLE, draw_protest_scene,
         "Beirut unrest enters its fifth day",
         "Hezbollah vows more protests over an explosives-case "
         "referral, as supporters block Beirut roads."),
        ("CHINA  ·  FUJIAN", AMBER, draw_tunnel_scene,
         "Tunnel fire kills 26 in China",
         "A truck caught fire in a Fujian expressway tunnel late on "
         "Friday. 26 people were killed."),
    ]
    gx, gy = 20, 386
    cw, ch, gap = 485, 238, 14
    for i, (tag, color, scene, head, body) in enumerate(stories):
        x = gx + (i % 2) * (cw + gap)
        y = gy + (i // 2) * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=10, fill=CARD, outline=RULE, width=2)
        scene(d, x + 10, y + 10, cw - 20, 92)
        kicker(d, x + 14, y + 112, tag, color)
        lines = wrap(d, head, SANS_BOLD(23), cw - 28)
        yy = text_block(d, x + 14, y + 144, lines, SANS_BOLD(23), INK, 28)
        blines = wrap(d, body, SANS(16), cw - 28)
        text_block(d, x + 14, yy + 4, blines[:2], SANS(16), INK_SOFT, 21)

    # ---- bottom strip: Euro 2028 draw -----------------------------------
    sx, sy, sw, sh = 20, 890, 984, 76
    d.rounded_rectangle([sx, sy, sx + sw, sy + sh], radius=10, fill=(232, 240, 232),
                        outline=GREEN, width=2)
    draw_euro_ball(d, sx + 48, sy + sh // 2, 28)
    kicker(d, sx + 96, sy + 11, "EURO 2028  ·  BELFAST", GREEN)
    d.text((sx + 96, sy + 40),
           "Qualifying draw tonight: 54 nations drawn into 12 groups",
           font=SANS_BOLD(23), fill=INK)

    # ---- footer ---------------------------------------------------------
    d.line([(20, 978), (1004, 978)], fill=RULE, width=2)
    d.text((20, 986),
           "Sources: Reuters · CNN · AP · UEFA · Cyprus News Agency · FIDE  —  "
           "Drawn from reporting of Sunday 6 December 2026.",
           font=SANS(14), fill=INK_SOFT)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), format="PNG")
    return os.path.join(out_dir, "entry.png")


if __name__ == "__main__":
    print(build())
