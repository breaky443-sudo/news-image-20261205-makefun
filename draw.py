#!/usr/bin/env python3
"""Draw the news-image-20261205 entry: a newspaper front page summing up
Saturday 5 December 2026 in one 1024x1024 PNG. Flat vector-style art drawn
with PIL only, so every letter is crisp and every fact is one verified from
Dec 5 news reports. Deterministic: same input -> same bytes.

Stories (all happened or first reported on 5 Dec 2026 in some time zone):
- Hero: Bitcoin falls below $50,000 (Friday afternoon in the US, Saturday
  in Asia) for the first time since August 2024, after an NSA/AI-companies
  warning about encryption; crypto fear index hits a record low.
- Fort Hood: Supreme Court declines to halt Nidal Hasan's execution; the
  firing squad is set for Saturday 1 p.m. CT, the first military execution
  since 1961 and first military firing squad since WWII.
- John Bolton sentenced to 6 months in prison plus a $2.25m fine for
  sending 1,000+ pages of classified notes to his wife and daughter.
- World Chess Championship, Geneva: Game 9 drawn in 41 moves; challenger
  Javokhir Sindarov still leads champion Gukesh Dommaraju 5.5-3.5.
- JD Vance meets Qatari and Emirati officials at the White House to
  coordinate Iran messaging through Gulf channels.
Footer: US forces sink a second IRGC sea drone in the Strait of Hormuz;
Mamata Banerjee apologises to Bengal voters; Andhra and Baroda reach the
Syed Mushtaq Ali Trophy final; US regulators sue FIDE president Turlov.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (20, 33, 61)
RED = (193, 39, 45)
GOLD = (232, 163, 23)
WHITE = (255, 255, 255)
SKY = (178, 205, 224)
SAND = (233, 214, 176)
GREY = (90, 96, 110)
NAVY = (16, 24, 48)
GREEN = (34, 120, 70)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def centred(d, cx, y, text, fnt, fill):
    d.text((cx, y), text, font=fnt, fill=fill, anchor="ma")


def kicker(d, x, y, text, color=RED):
    d.text((x, y), text, font=F(SANS_B, 20), fill=color)


def headline(d, x, y, text, size, max_w, color=INK):
    fnt = F(SANS_B, size)
    lines = wrap(d, text, fnt, max_w)
    lh = int(size * 1.18)
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=fnt, fill=color)
    return y + len(lines) * lh


def body(d, x, y, text, size, max_w, color=(60, 64, 74)):
    fnt = F(SANS, size)
    lines = wrap(d, text, fnt, max_w)
    lh = int(size * 1.25)
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=fnt, fill=color)
    return y + len(lines) * lh


# ---------------------------------------------------------------- scenes
def scene_bitcoin(d, x, y, w, h):
    """Bitcoin crash: gold coin, a chart plunging through the $50,000 line."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    # faint grid
    for gy in range(1, 4):
        yy = y + gy * h // 4
        d.line([x + 8, yy, x + w - 8, yy], fill=(38, 52, 92), width=1)
    # the $50,000 line, dashed red, across the scene; label at the right end
    ly = y + int(h * 0.52)
    for sx in range(x + 8, x + w - 8, 18):
        d.line([sx, ly, sx + 10, ly], fill=RED, width=3)
    d.text((x + w - 84, ly - 24), "$50,000", font=F(SANS_B, 18), fill=RED)
    # plunging chart line
    pts = [(x + 14, y + 30), (x + 78, y + 40), (x + 140, y + 36),
           (x + 200, y + 66), (x + 258, y + 98), (x + 312, y + 150),
           (x + 352, y + h - 26)]
    d.line(pts, fill=GOLD, width=5, joint="curve")
    # red arrow head at the end of the fall
    ex, ey = pts[-1]
    d.polygon([(ex - 16, ey - 22), (ex + 4, ey - 26), (ex - 2, ey + 2)], fill=RED)
    # gold coin with a B
    cx, cy, r = x + 76, y + 132, 46
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=(180, 120, 10), width=4)
    d.text((cx, cy - 30), "B", font=F(SANS_B, 58), fill=(120, 72, 0), anchor="ma")
    # crash tag, top right, clear of the chart
    tx, ty = x + w - 148, y + 8
    d.rounded_rectangle([tx, ty, tx + 136, ty + 34], radius=6, fill=RED)
    centred(d, tx + 68, ty + 5, "-15% THIS WEEK", F(SANS_B, 17), WHITE)


def scene_fort_hood(d, x, y, w, h):
    """Courthouse columns, a US flag, and a clock set for 1 o'clock."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 238))
    # flag stripes hint across the top
    for i in range(4):
        d.rectangle([x, y + i * 11, x + w, y + i * 11 + 5],
                    fill=(178, 34, 52) if i % 2 == 0 else WHITE)
    d.rectangle([x, y, x + 96, y + 44], fill=(30, 58, 110))
    for r in range(2):
        for c in range(3):
            d.ellipse([x + 10 + c * 28, y + 8 + r * 18, x + 20 + c * 28, y + 18 + r * 18],
                      fill=WHITE)
    # courthouse: pediment + three columns
    base = y + h - 14
    d.polygon([(x + 150, y + 52), (x + w - 150, y + 52), (x + w // 2, y + 84)],
              fill=(240, 236, 224))
    d.rectangle([x + 150, y + 84, x + w - 150, y + 92], fill=(240, 236, 224))
    for cx in (x + 178, x + w // 2 - 14, x + w - 206):
        d.rectangle([cx, y + 92, cx + 28, base], fill=(245, 242, 232))
        d.rectangle([cx - 4, y + 92, cx + 32, y + 98], fill=(220, 214, 198))
    d.rectangle([x + 130, base, x + w - 130, base + 10], fill=(200, 192, 172))
    # clock showing 1:00, top right
    ccx, ccy, cr = x + w - 62, y + 66, 30
    d.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], fill=WHITE, outline=INK, width=3)
    d.line([ccx, ccy, ccx, ccy - 20], fill=INK, width=3)
    d.line([ccx, ccy, ccx + 13, ccy - 8], fill=INK, width=3)
    d.ellipse([ccx - 3, ccy - 3, ccx + 3, ccy + 3], fill=INK)


def scene_bolton(d, x, y, w, h):
    """Courtroom bench: gavel, a stack of diary pages, a pen."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 196))
    # stack of pages, fanned
    for i, (ox, oy) in enumerate([(0, 0), (14, -8), (28, -16)]):
        px, py = x + 52 + ox, y + h - 96 + oy
        d.rectangle([px, py, px + 150, py + 78], fill=WHITE, outline=(120, 120, 120), width=2)
        for li in range(4):
            d.line([px + 12, py + 14 + li * 14, px + 138, py + 14 + li * 14],
                   fill=(140, 140, 140), width=2)
    d.text((x + 16, y + 8), "1,000+ PAGES", font=F(SANS_B, 16), fill=RED)
    # gavel on the right
    gx, gy = x + w - 150, y + h - 88
    d.line([gx + 20, gy + 26, gx + 96, gy + 78], fill=(90, 60, 30), width=10)
    d.rounded_rectangle([gx, gy, gx + 64, gy + 34], radius=8, fill=(110, 72, 36))
    d.rectangle([gx + 8, gy + 34, gx + 56, gy + 40], fill=(90, 60, 30))
    d.ellipse([gx + 18, gy + 78, gx + 98, gy + 92], fill=(140, 100, 55))
    # judge bench line
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(122, 82, 46))


def scene_chess(d, x, y, w, h):
    """Chessboard with two kings; the score lives in the subline below."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 200))
    # board: 8 columns x 3 visible rows of squares, inside the scene
    bs = 36
    bx, by = x + (w - bs * 8) // 2, y + 6
    for r in range(3):
        for c in range(8):
            col = (120, 90, 60) if (r + c) % 2 == 0 else (240, 222, 180)
            d.rectangle([bx + c * bs, by + r * bs, bx + (c + 1) * bs, by + (r + 1) * bs],
                        fill=col)
    d.rectangle([bx, by, bx + bs * 8, by + bs * 3], outline=INK, width=3)
    # white king (left) and black king (right), standing on the board
    for kx, col in [(x + 92, WHITE), (x + w - 132, INK)]:
        ky = by + bs * 3
        # cross on top
        d.line([kx + 14, ky - 92, kx + 14, ky - 76], fill=GOLD, width=5)
        d.line([kx + 6, ky - 84, kx + 22, ky - 84], fill=GOLD, width=5)
        # crown with three points
        d.polygon([(kx, ky - 76), (kx + 7, ky - 90), (kx + 14, ky - 78),
                   (kx + 21, ky - 90), (kx + 28, ky - 76)], fill=GOLD)
        # head + body + base
        d.rectangle([kx, ky - 76, kx + 28, ky - 52], fill=col, outline=INK, width=2)
        d.polygon([(kx - 12, ky - 52), (kx + 40, ky - 52), (kx + 52, ky), (kx - 24, ky)],
                  fill=col, outline=INK, width=2)


def scene_vance(d, x, y, w, h):
    """The White House with its flag, green lawn below."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    for cx, cy, cr in [(x + 52, y + 14, 13), (x + 130, y + 8, 16), (x + 380, y + 16, 14)]:
        d.ellipse([cx - cr, cy - cr // 2, cx + cr, cy + cr // 2], fill=WHITE)
    # flag pole + flag on the roof
    fx = x + w // 2
    d.line([fx, y + 6, fx, y + 30], fill=(90, 90, 90), width=3)
    d.polygon([(fx, y + 6), (fx + 34, y + 12), (fx, y + 18)], fill=RED)
    # main block
    d.rectangle([x + 60, y + 58, x + w - 60, y + h - 26], fill=WHITE, outline=(180, 180, 180), width=2)
    # portico: pediment + columns
    d.polygon([(fx - 92, y + 58), (fx + 92, y + 58), (fx, y + 30)], fill=(235, 235, 235))
    for cx in (fx - 78, fx - 40, fx - 2, fx + 36, fx + 74):
        d.rectangle([cx - 4, y + 58, cx + 4, y + h - 26], fill=(210, 210, 210))
    # windows
    for wx in (x + 84, x + 150, x + w - 182, x + w - 116):
        d.rectangle([wx, y + 72, wx + 26, y + 100], fill=(60, 90, 130))
    # door
    d.rectangle([fx - 16, y + h - 62, fx + 16, y + h - 26], fill=(40, 60, 90))
    # lawn
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(90, 160, 90))


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 132], fill=INK)
    centred(d, W // 2, 12, "THE WORLD IN ONE DAY", F(SERIF_B, 62), WHITE)
    centred(d, W // 2, 84, "S A T U R D A Y ,  5  D E C E M B E R  2 0 2 6", F(SANS_B, 28), GOLD)
    d.rectangle([0, 132, W, 140], fill=RED)

    # hero: Bitcoin crash
    hx, hy, hw, hh = 16, 152, W - 32, 236
    d.rectangle([hx, hy, hx + hw, hy + hh], outline=INK, width=3)
    scene_bitcoin(d, hx + 2, hy + 2, 372, hh - 4)
    tx = hx + 396
    kicker(d, tx, hy + 18, "MARKETS  •  CRYPTO")
    y = headline(d, tx, hy + 48, "BITCOIN CRASHES BELOW $50,000", 34, hw - 420)
    body(d, tx, y + 8, "First time under the mark since August 2024 as an AI encryption warning rattles crypto", 20, hw - 420)

    # rows of two panels
    def panel(px, py, pw, ph, scene, kick, head, sub):
        d.rectangle([px, py, px + pw, py + ph], outline=INK, width=3)
        scene(d, px + 2, py + 2, pw - 4, 118)
        kicker(d, px + 14, py + 128, kick)
        y2 = headline(d, px + 14, py + 154, head, 27, pw - 28)
        body(d, px + 14, y2 + 4, sub, 18, pw - 28)

    panel(16, 398, 488, 248, scene_fort_hood, "USA  •  JUSTICE",
          "SUPREME COURT CLEARS FIRING-SQUAD EXECUTION",
          "Hasan to die at 1 p.m. Saturday — first since 1961")
    panel(520, 398, 488, 248, scene_bolton, "USA  •  POLITICS",
          "BOLTON GETS 6 MONTHS FOR SECRET NOTES",
          "$2.25m fine after 1,000 pages sent to family")
    panel(16, 656, 488, 248, scene_chess, "SPORT  •  GENEVA",
          "SINDAROV HOLDS LEAD AFTER GAME 9 DRAW",
          "5.5-3.5 with five games left in Geneva")
    panel(520, 656, 488, 248, scene_vance, "MIDDLE EAST  •  DIPLOMACY",
          "VANCE RALLIES GULF STATES ON IRAN",
          "Qatar and UAE to carry US message to Tehran")

    # bottom strip: also in the news
    d.rectangle([0, 914, W, H], fill=INK)
    centred(d, W // 2, 922, "ALSO IN THE NEWS", F(SANS_B, 20), GOLD)
    centred(d, W // 2, 946,
            "US SINKS SECOND IRGC SEA DRONE IN HORMUZ  •  MAMATA APOLOGIZES TO BENGAL VOTERS",
            F(SANS, 21), WHITE)
    centred(d, W // 2, 974,
            "ANDHRA AND BARODA REACH CRICKET FINAL  •  US REGULATORS SUE CHESS CHIEF TURLOV",
            F(SANS, 21), WHITE)

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
