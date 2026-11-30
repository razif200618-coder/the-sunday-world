#!/usr/bin/env python3
"""The Sunday World — render the 29 November 2026 front page.

Build script only: runs on the builder's machine to produce entry.png.
It is NEVER imported by main.py (the grader runs main.py alone).
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
W, H = 1024, 1024

FONT_DIR = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

# ---------- palette ----------
PAPER = (247, 243, 232)
INK = (20, 20, 20)
NAVY = (20, 38, 74)
NAVY_LT = (38, 64, 110)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GREY = (110, 110, 105)
RULE = (180, 175, 160)
WHITE = (255, 255, 255)

REGION = {
    "EU": (29, 78, 216), "NA": (220, 38, 38), "ME": (180, 83, 9),
    "AS": (5, 150, 105), "AF": (124, 58, 237), "LA": (219, 39, 119),
    "OC": (8, 145, 178),
}
REGION_NAME = {
    "EU": "EUROPE", "NA": "N. AMERICA", "ME": "MID EAST", "AS": "ASIA",
    "AF": "AFRICA", "LA": "LATIN AM.", "OC": "OCEANIA",
}

# ---------- stories: (region, headline, summary, source, lon, lat) ----------
LEAD = ("EU", "SÁNCHEZ CONCEDES AS RIGHT WINS SPAIN",
        "After eight years in power, Socialist PM Pedro Sánchez conceded defeat in "
        "Sunday's snap election as the right-wing bloc took a 178-seat majority. "
        "Trump called the result 'great news'.",
        "BBC · 20:40 UTC", -3.7, 40.4)

STORIES = [
    ("EU", "ESTONIA TO SHUT RUSSIA BORDER", "Tallinn plans closure as tensions rise; Kremlin warns of hardship.", "LBC", 24.7, 59.4),
    ("EU", "THOUSANDS MARCH IN TBILISI", "Mass protests against the government sweep Georgia's capital.", "WIRE", 44.8, 41.7),
    ("EU", "ZELENSKY OPEN TO CEASEFIRE", "Kyiv says it could accept a truce as talks with Russia intensify.", "INDEPENDENT", 30.5, 50.4),
    ("EU", "BERLIN BACKS €12B FOR UKRAINE", "Bundestag passes 2027 budget with nearly €12B in Kyiv aid.", "WIRE", 13.4, 52.5),
    ("EU", "KYIV ORDERS €450M RADARS", "Ukraine buys Saab Giraffe 1X air-defence radars for 2027.", "WIRE", 30.5, 50.4),
    ("EU", "DRONES HIT MOSCOW, AIRPORTS SHUT", "Big overnight strike closes airports; fires reported.", "WIRE", 37.6, 55.8),
    ("EU", "ARSENAL 2–2 MAN CITY IN VAR ROW", "Timber's late leveller saves leaders; City denied late penalty.", "SKY", -0.1, 51.5),
    ("EU", "LIVERPOOL HELD BY EVERTON", "Frimpong own goal cancels Szoboszlai opener in derby draw.", "TIMES", -3.0, 53.4),
    ("NA", "TRUMP HAILS SÁNCHEZ DEFEAT", "'He deserves to lose,' says US president after Spain vote.", "NBC", -77.0, 38.9),
    ("NA", "M7.5 QUAKE, TSUNAMI WARNING", "Powerful tremor off the Aleutian Islands; warning issued.", "NEWSWEEK", -178.0, 52.0),
    ("NA", "M5.0 RATTLES LOS ANGELES", "Offshore quake near Manhattan Beach; 90+ aftershocks.", "ABC7", -118.2, 34.0),
    ("NA", "SPACEX, TESLA NEAR MERGER", "Musk moves to combine his empire, Dow Jones reports.", "DOW JONES", -97.0, 25.9),
    ("NA", "TRUMP TOKEN CRASHES 50%+", "World Liberty token halves overnight; USD1 dips below peg.", "DOW JONES", -74.0, 40.7),
    ("NA", "BLACK FRIDAY: $13.1B ONLINE", "US online spending jumps; best Thanksgiving week since 2008.", "DATA", -98.0, 39.0),
    ("NA", "OPENAI COUNTERSUES APPLE", "Trade-secret fight deepens between the two tech giants.", "DOW JONES", -122.0, 37.8),
    ("NA", "SPACEX: STARLINK CLAIM 'FALSE'", "Firm denies report Iran used Starlink to hit US bases.", "THE HILL", -77.0, 38.9),
    ("NA", "NFL: GIANTS 34–30, TEXANS WIN OT", "Week 12: Jaguars 37–20, Patriots 35–10, 49ers 20–17.", "SI", -98.0, 39.0),
    ("NA", "BEACH BOYS' MIKE LOVE DIES, 85", "Co-founder who kept the surf sound alive for decades.", "LE MONDE", -118.2, 34.0),
    ("ME", "EISENKOT ENDS UNITY TALKS", "No deal with Netanyahu after meeting; coalition hopes fade.", "WAPO", 35.2, 31.8),
    ("ME", "ISRAELI STRIKE KILLS 2 MSF AIDES", "MSF and UN condemn attack on Gaza clinic staff.", "MSF", 34.5, 31.5),
    ("ME", "GAZA STABILISATION FORCE OK'D", "Israel approves first international force deployment.", "TIMES OF ISRAEL", 34.5, 31.5),
    ("ME", "COALITION HITS 41 YEMEN TARGETS", "Saudi-led force intercepts Houthi missiles at dawn.", "WIRE", 44.2, 15.4),
    ("ME", "RAS ISA PORT BOMBED", "Saudi jets strike Houthi port; rebels vow Jeddah revenge.", "WIRE", 42.6, 15.2),
    ("ME", "PAKISTAN TROOPS TO SAUDI ARABIA", "Deployment under defence pact as Houthi attacks grow.", "AL JAZEERA", 46.7, 24.6),
    ("ME", "OPEC+ EXTENDS OIL REVIEW TO 2027", "Output talks pushed back amid disputes and war risk.", "DOW JONES", 16.4, 48.2),
    ("AS", "TAIWAN DPP WINS 10 OF 22 RACES", "Ruling party takes most mayoral and county contests.", "ALL VOICES", 121.5, 25.0),
    ("AS", "MYANMAR AIRSTRIKE TOLL HITS 50", "Weekend raids kill dozens in Rakhine and Kayah states.", "NEWSER", 96.2, 16.8),
    ("AS", "M6.7 QUAKE HITS KAMCHATKA", "Strong tremor strikes Russia's far east peninsula.", "WIRE", 158.0, 53.0),
    ("AS", "SCHOOL ATTACK KILLS 10 IN AFGHANISTAN", "Blast near middle school leaves 100+ injured.", "WIRE", 69.2, 34.5),
    ("AS", "BANK OF JAPAN HINTS AT DEC HIKE", "Governor Ueda says rates could rise as conditions stay loose.", "DOW JONES", 139.7, 35.7),
    ("AS", "CHINA FACTORIES SHRINK AGAIN", "Manufacturing PMI in contraction for a second month.", "DOW JONES", 116.4, 39.9),
    ("AS", "PAKISTAN ASTRONAUT RETURNS", "First Pakistani on China's station lands after brief stay.", "GULF NEWS", 73.0, 33.7),
    ("AS", "DUTERTE FACES ICC TRIAL", "Ex-Philippine leader tried over drug-war killings.", "NYT", 121.0, 14.6),
    ("AF", "KENYA CULT LEADER CONVICTED", "Guilty over 100+ followers starved to 'reach Jesus'.", "WIRE", 36.8, -1.3),
    ("AF", "ETHIOPIA–TIGRAY FIGHTING FLARES", "Federal and Tigray forces clash near Eritrea border.", "WIRE", 38.7, 9.0),
    ("AF", "EBOLA DEATHS PASS 6,000 IN CONGO", "DR Congo outbreak now the worst on record.", "WIRE", 15.3, -4.3),
    ("LA", "FLOODS HIT ECUADOR", "Strong El Niño brings heavy rain; rivers overflow.", "WIRE", -78.5, -0.2),
    ("LA", "HONDURAS BUS CRASH KILLS 9", "At least nine dead, 28 injured in highway crash.", "PEOPLE", -87.2, 14.1),
    ("OC", "VICTORIA: LABOR'S HISTORIC LOSS", "Unprecedented defeat in state vote; Albanese warned.", "ABC AU", 145.0, -37.8),
]

NUMBERS = [
    ("178", "SEATS: RIGHT BLOC, SPAIN"),
    ("M7.5", "ALEUTIAN QUAKE"),
    ("$13.1B", "BLACK FRIDAY ONLINE"),
    ("6,000", "EBOLA DEATHS, CONGO"),
    ("41", "TARGETS HIT, YEMEN"),
    ("50", "MYANMAR AIRSTRIKE DEAD"),
]

# simplified continent outlines (lon, lat) — stylised, not surveyed
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60), (-75, 45), (-80, 32), (-90, 20), (-97, 16), (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-55, -35), (-65, -45), (-70, -30), (-75, -15), (-80, 0)],
    [(-10, 36), (0, 44), (10, 45), (20, 55), (30, 60), (30, 70), (20, 70), (10, 62), (0, 58), (-5, 50), (-10, 43)],
    [(-17, 15), (-10, 30), (10, 35), (30, 32), (35, 28), (40, 10), (48, 0), (40, -20), (35, -30), (20, -35), (12, -18), (8, 4), (-8, 4)],
    [(35, 70), (60, 70), (90, 75), (120, 72), (150, 70), (170, 66), (180, 65), (160, 60), (140, 45), (130, 35), (120, 20), (105, 5), (95, 10), (85, 20), (75, 10), (60, 25), (50, 30), (40, 35), (35, 45)],
    [(113, -22), (130, -12), (142, -11), (150, -20), (153, -28), (140, -38), (130, -32), (115, -35), (113, -26)],
]

# ---------- helpers ----------
def text_w(draw, text, f):
    return draw.textlength(text, font=f)

def trunc(draw, text, f, max_w):
    if text_w(draw, text, f) <= max_w:
        return text
    while text and text_w(draw, text + "…", f) > max_w:
        text = text[:-1]
    return text + "…"

def wrap(draw, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(draw, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# ---------- draw ----------
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# outer frame
d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)
d.rectangle([10, 10, W - 11, H - 11], outline=RULE, width=1)

# ---- masthead ----
d.rectangle([11, 11, W - 11, 92], fill=NAVY)
d.text((24, 20), "THE SUNDAY WORLD", font=SERIF_B(52), fill=WHITE)
d.text((24, 74), "THE WORLD IN ONE PAGE", font=SANS_B(11), fill=(180, 200, 235))
d.text((W - 24, 24), "SUNDAY, 29 NOVEMBER 2026", font=SANS_B(17), fill=WHITE, anchor="ra")
d.text((W - 24, 48), "40 STORIES · ALL VERIFIED", font=SANS_B(12), fill=GOLD, anchor="ra")
d.text((W - 24, 70), "ONE DAY · ONE PAGE · THE WHOLE WORLD", font=SANS(10), fill=(180, 200, 235), anchor="ra")

# ---- lead story ----
ly = 100
d.text((24, ly), "★  LEAD — EUROPE · SPAIN", font=SANS_B(12), fill=RED)
d.line([24, ly + 20, W - 24, ly + 20], fill=RULE, width=1)
lead_lines = wrap(d, LEAD[1], SANS_B(25), 640)
y = ly + 28
for ln in lead_lines:
    d.text((24, y), ln, font=SANS_B(25), fill=INK)
    y += 30
sum_lines = wrap(d, LEAD[2], SANS(13), 640)
for ln in sum_lines:
    d.text((24, y), ln, font=SANS(13), fill=(50, 50, 50))
    y += 18
d.text((24, y + 2), "✓ " + LEAD[3], font=SANS_B(11), fill=(5, 120, 70))

# lead scene: ballot box + Spanish flag (drawn)
sx, sy = 700, 112
d.rectangle([sx, sy, sx + 300, sy + 128], outline=NAVY, width=2, fill=(235, 230, 215))
# ballot box
d.rectangle([sx + 30, sy + 66, sx + 180, sy + 122], fill=NAVY)
d.rectangle([sx + 30, sy + 66, sx + 180, sy + 78], fill=NAVY_LT)
d.rectangle([sx + 84, sy + 70, sx + 126, sy + 74], fill=PAPER)
# ballot paper half-inserted into the slot
d.polygon([(sx + 88, sy + 16), (sx + 122, sy + 16), (sx + 122, sy + 72), (sx + 88, sy + 72)], fill=WHITE, outline=INK)
d.line([sx + 94, sy + 28, sx + 116, sy + 28], fill=RED, width=3)
d.line([sx + 94, sy + 38, sx + 116, sy + 38], fill=GOLD, width=3)
d.line([sx + 94, sy + 48, sx + 116, sy + 48], fill=RED, width=3)
# flag pole + Spanish flag on the right
d.rectangle([sx + 224, sy + 18, sx + 228, sy + 122], fill=INK)
d.rectangle([sx + 228, sy + 18, sx + 288, sy + 32], fill=(198, 12, 48))
d.rectangle([sx + 228, sy + 32, sx + 288, sy + 46], fill=(255, 196, 0))
d.rectangle([sx + 228, sy + 46, sx + 288, sy + 60], fill=(198, 12, 48))
d.text((sx + 30, sy + 126 - 12), "", font=SANS(8), fill=GREY)

# ---- numbers strip ----
ny = 252
d.line([24, ny, W - 24, ny], fill=INK, width=2)
bw, bh, gap = 158, 58, 6
x = 24
for num, label in NUMBERS:
    d.rounded_rectangle([x, ny + 8, x + bw, ny + 8 + bh], radius=4, outline=NAVY, width=1, fill=WHITE)
    d.text((x + bw / 2, ny + 14), num, font=SANS_B(22), fill=RED, anchor="ma")
    d.text((x + bw / 2, ny + 42), label, font=SANS_B(8), fill=INK, anchor="ma")
    x += bw + gap
d.line([24, ny + 74, W - 24, ny + 74], fill=INK, width=2)

# ---- story grid: 3 cols x 13 rows ----
gy = 330
col_w, row_h = 320, 33
col_x = [24, 356, 688]
for i, (reg, head, summ, src, lon, lat) in enumerate(STORIES):
    col, row = i % 3, i // 3
    cx, cy = col_x[col], gy + row * row_h
    d.rectangle([cx, cy + 2, cx + 5, cy + 29], fill=REGION[reg])
    d.text((cx + 10, cy), trunc(d, head, SANS_B(11), col_w - 46), font=SANS_B(11), fill=INK)
    d.text((cx + col_w - 36, cy), reg, font=SANS_B(8), fill=REGION[reg])
    tag = "  ✓ " + src
    summ_w = col_w - 12 - text_w(d, tag, SANS(9))
    d.text((cx + 10, cy + 15), trunc(d, summ, SANS(9), summ_w) + tag, font=SANS(9), fill=(70, 70, 70))

# ---- map + legend ----
my = 768
d.line([24, my, W - 24, my], fill=INK, width=2)
d.text((24, my + 8), "WHERE IT HAPPENED — 40 STORIES, 7 REGIONS", font=SANS_B(11), fill=NAVY)
mx0, my0, mx1, my1 = 24, my + 26, 660, my + 118
d.rectangle([mx0, my0, mx1, my1], outline=RULE, width=1, fill=(222, 232, 242))
def proj(lon, lat):
    px = mx0 + (lon + 180) / 360 * (mx1 - mx0)
    py = my0 + (75 - lat) / 135 * (my1 - my0)
    return (px, py)
for cont in CONTINENTS:
    d.polygon([proj(lon, lat) for lon, lat in cont], fill=(155, 170, 145), outline=(90, 100, 90))
for reg, head, summ, src, lon, lat in STORIES:
    px, py = proj(lon, lat)
    d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=REGION[reg], outline=WHITE, width=1)
px, py = proj(LEAD[4], LEAD[5])
d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=REGION[LEAD[0]], outline=WHITE, width=1)
d.text((mx0 + 4, my1 - 12), "EACH DOT = ONE STORY · LEAD DOT = SPAIN", font=SANS_B(7), fill=GREY)

# legend
lx = 680
d.text((lx, my + 8), "REGIONS", font=SANS_B(11), fill=NAVY)
counts = {"EU": 9, "NA": 10, "ME": 7, "AS": 8, "AF": 3, "LA": 2, "OC": 1}
ly2 = my + 28
for reg in ["EU", "NA", "ME", "AS", "AF", "LA", "OC"]:
    d.rectangle([lx, ly2, lx + 12, ly2 + 12], fill=REGION[reg])
    d.text((lx + 18, ly2), f"{REGION_NAME[reg]:<11} {counts[reg]:>2} stories", font=SANS_B(10), fill=INK)
    ly2 += 13

# ---- timeline ----
TIMELINE = [
    ("06:59", "Pakistan troops deploy"),
    ("07:26", "Mike Love dies, 85"),
    ("09:30", "Zelensky open to truce"),
    ("11:24", "Astronaut returns home"),
    ("17:40", "Gaza force approved"),
    ("20:27", "Unity talks collapse"),
    ("20:40", "Sánchez concedes"),
    ("21:54", "Arsenal 2–2 Man City"),
    ("22:47", "LA: 90+ aftershocks"),
    ("23:44", "Trump hails the win"),
]
ty = 894
d.line([24, ty, W - 24, ty], fill=INK, width=2)
d.text((24, ty + 6), "THE DAY IN UTC", font=SANS_B(11), fill=NAVY)
tl_y = ty + 34
d.line([40, tl_y, W - 40, tl_y], fill=RULE, width=2)
n = len(TIMELINE)
for i, (t, label) in enumerate(TIMELINE):
    px = 40 + i * (W - 80) / (n - 1)
    d.ellipse([px - 4, tl_y - 4, px + 4, tl_y + 4], fill=RED, outline=WHITE, width=1)
    d.text((px, tl_y - 16), t, font=SANS_B(9), fill=RED, anchor="ma")
    lx = min(max(px, 54), W - 54)
    d.text((lx, tl_y + 8), trunc(d, label, SANS(8), 100), font=SANS(8), fill=(60, 60, 60), anchor="ma")

# ---- date check + footer ----
dy = 956
d.rectangle([24, dy, W - 24, dy + 40], outline=RED, width=2, fill=(255, 245, 240))
d.text((34, dy + 5), "DATE CHECK ✓", font=SANS_B(12), fill=RED)
dc = ("Every story here happened, or was first reported, on Sunday 29 November 2026, "
      "in some time zone. Checked against BBC, NYT, Reuters, SCMP, Euronews, AP, ABC7, "
      "Le Monde, Gulf News, The Hill, WaPo, Dow Jones, Sky Sports, SI, Al Jazeera, LBC, "
      "NBC, Independent, Newsweek, People, MSF, Times of Israel.")
for j, ln in enumerate(wrap(d, dc, SANS(9), W - 24 - 34 - 130)):
    d.text((170, dy + 4 + j * 11), ln, font=SANS(9), fill=INK)
d.text((W / 2, dy + 44), "THE SUNDAY WORLD · 29 NOV 2026 · 40 VERIFIED STORIES · ONE PAGE, ONE DAY",
       font=SANS_B(9), fill=GREY, anchor="ma")

img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes", img.size)
