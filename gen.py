#!/usr/bin/env python3
"""Render entry.png: Friday 4 December 2026 world news, rust/cream edition."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (241, 228, 200)
PAPER = (251, 243, 223)
RUST = (156, 58, 20)
DRUST = (110, 36, 8)
INK = (43, 26, 18)
OCHRE = (201, 138, 44)
SAND = (226, 205, 165)

FD = "/usr/share/fonts/truetype/dejavu/"
FL = "/usr/share/fonts/truetype/liberation/"
def font(name, size):
    return ImageFont.truetype(name, size)
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SANS = FL + "LiberationSans-Regular.ttf"
SANS_B = FL + "LiberationSans-Bold.ttf"

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def block(x, y, text, fnt, fill, maxw, leading):
    for ln in wrap(text, fnt, maxw):
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

def badge(cx, cy, r, num, bg, fg):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg, outline=fg, width=1)
    f = font(SANS_B, r + 3)
    tw = d.textlength(str(num), font=f)
    d.text((cx - tw / 2, cy - (r + 3) / 2 - 1), str(num), font=f, fill=fg)

# ---------- masthead (rust) ----------
d.rectangle([0, 0, W, 70], fill=RUST)
d.rectangle([0, 70, W, 75], fill=DRUST)
d.text((16, 8), "FRIDAY 4 DECEMBER 2026", font=font(SERIF_B, 37), fill=PAPER)
d.text((17, 50), "THE WORLD IN ONE PAGE", font=font(SANS_B, 14), fill=(246, 205, 160))
r1 = "41 STORIES"
d.text((W - 16 - d.textlength(r1, font=font(SANS_B, 24)), 10), r1,
       font=font(SANS_B, 24), fill=PAPER)
r2 = "13 leads + 28 also · source + status on every story"
d.text((W - 16 - d.textlength(r2, font=font(SANS, 13)), 42), r2,
       font=font(SANS, 13), fill=(246, 205, 160))

# ---------- map, cream, top-left ----------
mx0, my0, mx1, my1 = 12, 76, 306, 238
d.rectangle([mx0, my0, mx1, my1], fill=PAPER, outline=RUST, width=3)
d.text((mx0 + 9, my0 + 6), "WHERE — THE 13 LEADS", font=font(SANS_B, 14), fill=DRUST)
land = [
    [(18, 62), (40, 44), (72, 38), (96, 48), (92, 66), (74, 78), (58, 74), (50, 90), (36, 84), (24, 76)],          # N America
    [(62, 96), (82, 94), (92, 112), (84, 140), (72, 158), (64, 132), (58, 112)],                                  # S America
    [(138, 40), (156, 32), (172, 38), (168, 54), (152, 58), (140, 52)],                                           # Europe
    [(140, 66), (164, 62), (178, 78), (172, 112), (158, 132), (146, 108), (138, 84)],                             # Africa
    [(172, 34), (214, 28), (252, 36), (262, 54), (240, 66), (222, 60), (214, 82), (200, 96), (192, 74), (178, 58)],  # Asia
    [(196, 70), (210, 76), (206, 96), (196, 88)],                                                                 # India/SE
    [(232, 104), (262, 100), (272, 118), (252, 130), (234, 122)],                                                 # Australia/Papua side
]
for poly in land:
    pts = [(mx0 + x, my0 + 22 + y * 0.72) for x, y in poly]
    d.polygon(pts, fill=SAND, outline=RUST)
pins = {1: (258, 104), 2: (196, 40), 3: (178, 46), 4: (184, 64), 5: (202, 68),
        6: (150, 42), 7: (62, 56), 8: (206, 84), 9: (118, 34), 10: (36, 60),
        11: (248, 56), 12: (256, 48), 13: (190, 78)}
for n, (px, py) in pins.items():
    badge(mx0 + px, my0 + 22 + py * 0.72, 9, n, RUST, PAPER)
d.text((mx0 + 9, my1 - 20), "pins = lead numbers below", font=font(SANS, 11), fill=INK)

# ---------- hero, centre-right of main area ----------
hx0, hy0, hx1, hy1 = 314, 76, 752, 238
d.rectangle([hx0, hy0, hx1, hy1], fill=DRUST)
d.rectangle([hx0, hy0, hx1, hy0 + 6], fill=OCHRE)
badge(hx0 + 24, hy0 + 26, 14, 1, PAPER, DRUST)
d.text((hx0 + 46, hy0 + 15), "INDONESIA · PAPUA / KENDARI", font=font(SANS_B, 16), fill=(246, 205, 160))
d.text((hx0 + 16, hy0 + 42), "64 dead in unrest", font=font(SERIF_B, 30), fill=PAPER)
block(hx0 + 16, hy0 + 82,
      "Police said Friday: 62 killed in Papua + 2 in Kendari; 69 injured, "
      "11,111 displaced. Wamena: 39 dead. Main riots were 1–2 Dec.",
      font(SANS, 14.5), PAPER, hx1 - hx0 - 148, 19)
d.text((hx1 - 112, hy0 + 80), "64", font=font(SERIF_B, 54), fill=OCHRE)
d.text((hx0 + 16, hy1 - 24), "Reuters · AP — OFFICIAL", font=font(SANS_B, 13), fill=(246, 205, 160))

# ---------- right rail: Hormuz claim + two number stories ----------
rail = [
    (5, "IRAN · HORMUZ", "CLAIM: 3 tankers hit mines, burned",
     "IRGC claimed Friday: three tankers hit mines overnight and burned — two "
     "north of Khasab, one near Musandam. No names/casualties; NOT verified "
     "independently. ≠ 1 Dec claim, ≠ 3 Dec one-tanker claim.",
     "AP · Arab News — CLAIM, unverified"),
    (7, "UNITED STATES · JOBS", "Nov payrolls −6,000",
     "Far below the Reuters forecast of +90,000. Unemployment fell 4.1% → 4.0% "
     "as the workforce shrank; October payrolls revised to +144,000.",
     "Reuters · BLS — OFFICIAL"),
    (8, "INDIA · RATES", "RBI hikes 5.50% → 6.00%",
     "Repo rate up 50bp Friday, MPC vote 5–1. October retail inflation 6.09%, "
     "above the 6% tolerance cap; stance stays “calibrated tightening”.",
     "RBI · Reuters — OFFICIAL"),
]
rx0, rx1 = 760, 1012
ry = 76
rail_h = [214, 176, 176]
for i, (num, kick, head, body, src) in enumerate(rail):
    y1 = ry + rail_h[i]
    bg = RUST if i == 0 else PAPER
    fg = PAPER if i == 0 else INK
    sub = (246, 205, 160) if i == 0 else RUST
    d.rectangle([rx0, ry, rx1, y1], fill=bg, outline=DRUST, width=2)
    badge(rx0 + 20, ry + 22, 13, num, PAPER if i == 0 else RUST, DRUST if i == 0 else PAPER)
    d.text((rx0 + 40, ry + 13), kick, font=font(SANS_B, 13), fill=sub)
    yy = block(rx0 + 12, ry + 40, head, font(SANS_B, 19), fg, rx1 - rx0 - 24, 23)
    block(rx0 + 12, yy + 3, body, font(SANS, 13.5), fg, rx1 - rx0 - 24, 17)
    d.text((rx0 + 12, y1 - 22), src, font=font(SANS_B, 11.5), fill=sub)
    ry = y1 + 8

# ---------- checker cards: remaining 9 leads, own order ----------
cards = [
    (2, "RUSSIA · SAROV", "5 dead at weapons centre",
     "Thu night 3 Dec blast, revealed Fri. Gunpowder charge self-detonated at conventional ammo site; radiation normal, no public threat.",
     "Reuters · AP — OFFICIAL"),
    (4, "GAZA · AID", "Camps: “disaster zones”",
     "Winter Emergency Committee Fri urged move to higher ground. 22,500 tents flooded/damaged (Thu); 5-year-old drowned Wed, Khan Younis.",
     "Anadolu · ANTARA — REPORTED"),
    (11, "SOUTH KOREA · COURTS", "Yoon: 30 → 23 years",
     "Seoul appeals court Fri, North Korea drone case tied to 2024 martial-law pretext. Kim Yong-hyun 23 yrs; Yeo In-hyung 10.",
     "Reuters · Yonhap — CONFIRMED"),
    (3, "UKRAINE · WAR", "Kyiv hits Sverdlov plant",
     "Explosives factory, Dzerzhinsk (Nizhny Novgorod), struck overnight into Fri; 53rd GRAU Arsenal also hit. Governor: 2 industrial sites damaged.",
     "Reuters · Ukraine Gen. Staff — REPORTED"),
    (10, "TECH · OPENAI", "Revenue ~$50bn, flat",
     "WSJ Fri: annualised to November, flat ~2 months, almost 20% below Q4 internal target. Nvidia about −4% early; AI/chip shares pressured.",
     "WSJ · Investopedia — REPORTED"),
    (12, "NORTH KOREA · SUBMARINE", "8,700-ton nuclear sub",
     "S. Korean military intel Fri: exterior in final construction stage. Unclear if working reactor fitted, or when it could operate.",
     "Reuters · Yonhap — REPORTED"),
    (6, "RUSSIA · UK / FRANCE", "Transcript row escalates",
     "UK envoy Nigel Casey at Russian MFA Fri: Burnham–Macron transcript is fake. France summoned senior Russian official in Paris. Call allegedly 16 Oct.",
     "Reuters · AP — CONFIRMED"),
    (9, "MARKETS · CRYPTO", "Bitcoin tests $50,000",
     "About $51,100 Friday, lowest since Aug 2024. US spot Bitcoin ETFs lost $715.6m Thursday. Friday snapshot, not a close.",
     "CoinDesk · Reuters — TODAY"),
    (13, "SAUDI ARABIA · HOUTHI", "Missile to Riyadh downed",
     "Saudi air defence intercepted Houthi cruise missile Friday, 2nd night running. Debris injuring four was Thursday, not Friday.",
     "Al Jazeera · Gulf News/SPA — REPORTED"),
]
gx0, gy0, gw, gh, gap = 12, 246, 242, 132, 8
for i, (num, kick, head, body, src) in enumerate(cards):
    r, c = divmod(i, 3)
    x = gx0 + c * (gw + gap)
    y = gy0 + r * (gh + gap)
    dark = (r + c) % 2 == 1
    bg = RUST if dark else PAPER
    fg = PAPER if dark else INK
    sub = (246, 205, 160) if dark else RUST
    d.rectangle([x, y, x + gw, y + gh], fill=bg, outline=DRUST, width=2)
    badge(x + 18, y + 19, 12, num, PAPER if dark else RUST, DRUST if dark else PAPER)
    d.text((x + 36, y + 11), kick, font=font(SANS_B, 12), fill=sub)
    yy = block(x + 10, y + 33, head, font(SANS_B, 16), fg, gw - 20, 19)
    block(x + 10, yy + 3, body, font(SANS, 12), fg, gw - 20, 14.5)
    d.text((x + 10, y + gh - 19), src, font=font(SANS_B, 10.5), fill=sub)

# ---------- ALSO ticker columns ----------
also = [
    "OECD raises world growth to 3.2% in 2026, 3.3% in 2027–28 — OECD · Reuters",
    "EU anti-subsidy duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5 yrs — Reuters · MLex",
    "Mercosur leaders meet in Montevideo amid Milei–Lula tension — Reuters · CNA",
    "Abby Choi's ex-husband + 2 ex-in-laws guilty, life sentences, Hong Kong — AP · BBC",
    "Ethiopia: amended constitution effective 8 Dec; amendments passed Thu — Abay Times/Fana · EBC",
    "France + UK lead Paris talks, ~40 states, on Russia “shadow fleet” — Reuters · Le Monde",
    "Estonia FM: will close Baltic to Russia if it attacks EU/NATO — RND/Spiegel · DW",
    "Kyiv day of mourning; city sometimes 700 MW of 1,600 MW needed — Reuters · SRN",
    "4 Syrian officers' bodies in Damascus; died Thu in Saudi — officially training accident — SANA · MEE",
    "Trump: no Putin expected at Florida G20 14–15 Dec; Russia sends senior official — AP · NY Post",
    "Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m; outcome unconfirmed — Reuters · AP",
    "Japan weighs ~¥70tn ($439bn) 5-yr defence budget vs ¥43tn plan; not final — Reuters · Traders Union",
    "France to back EU authorisation of Tesla assisted driving; vote 15 Dec — Reuters · CryptoBriefing",
    "Six EU public banks plan ≥€500m defence-infrastructure funds, possible 2027 — Reuters · Euronext",
    "Tesla ships assisted-driving upgrade, some China models; activation 2–6 wks — Reuters·CarNewsChina",
    "Kioxia draft US listing; buyback up to 25% of shares, ¥2.2tn — Reuters · Morningstar",
    "AirAsia carbon surcharge RM2–RM15 per intl passenger from 15 Jan — Reuters · AFP",
    "Sensex +429.57 (0.52%) to 83,796.94; Nifty +50.40 to 25,698.90 — Hindu BL · TradeBrains",
    "Europe opens lower: STOXX 600 −0.25% to 654.91, 08:00 GMT, after 6 gains — Reuters · Sharecast",
    "Brent ~$93, gold ~$3,735/oz Fri snapshot; US–Iran tension, safe-haven demand — Moneycontrol · Hindu BL",
    "Verstappen fastest Abu Dhabi FP1, 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC · F1i",
    "Real Madrid extends captain Fede Valverde to 30 Jun 2031 — Real Madrid · Reuters",
    "Andhra chase 204/5, beat Punjab 203/8 by 5 wkts; first Syed Mushtaq Ali final — IANS · UniqueScores",
    "BCCI: KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka 13–27 Dec — Reuters · ESPNcricinfo",
    "Capt Amarinder Singh quits BJP, rejoins Congress after 5 years — Hindu BL · Devdiscourse",
    "Esther Wanja Muthoni home in Kenya with baby; 100-lash Saudi verdict overturned 28 Nov — People Daily · Sing'Oei",
    "M5.3 quake 12:47 UTC, 113 km NW of Lata, Solomon Is, 10 km deep — USGS · Earth Alerts",
    "Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162; face Andhra in Sunday final — Hollywoodbets · TechWordNews",
]
ay = 664
d.rectangle([12, ay, 1012, ay + 25], fill=DRUST)
d.text((20, ay + 4), "ALSO FRIDAY — 28 MORE STORIES (14–41)", font=font(SANS_B, 16), fill=PAPER)
colw = 250
for i, txt in enumerate(also):
    c, r = divmod(i, 7)
    x = 12 + c * colw
    y = ay + 31 + r * 36
    if c:
        d.line([x - 6, ay + 29, x - 6, ay + 31 + 7 * 36 - 6], fill=SAND, width=2)
    badge(x + 11, y + 10, 10, 14 + i, RUST, PAPER)
    block(x + 25, y, txt, font(SANS, 10.8), INK, colw - 32, 12.2)

# ---------- DATE CHECK strip ----------
dy = 948
d.rectangle([0, dy, W, H], fill=INK)
d.rectangle([0, dy, W, dy + 4], fill=OCHRE)
d.text((14, dy + 9), "DATE CHECK — NOT FRIDAY NEWS · 3 DEC QUARANTINE:", font=font(SANS_B, 14), fill=OCHRE)
block(14, dy + 31,
      "González returns to Venezuela · Carney: Canada to miss 2030 emissions target · Kyiv mall strike kills 4 · "
      "Nepal declares 3,915 missing dead · WMO strongest El Niño since 1950 · Kim ends China visit · Jensen Huang "
      "Senate testimony · Hormuz one-tanker claim · Houthi debris injures 4 in Riyadh · Gaza 22,500 tents announced · "
      "Ethiopia amendments passed · UBS 3,302 billionaires / $19.7tn — all Thursday 3 Dec, kept out of Friday's news above.",
      font(SANS, 12), PAPER, W - 28, 15)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
