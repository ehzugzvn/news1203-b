"""Render entry.png: cinematic chronicle for Thursday 3 December 2026.
Facts from NEWS-PACK (verified, date-labelled). PIL, supersampled x2."""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
BASE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(BASE, "fonts")
BG = (14, 18, 30); PANEL = (24, 32, 52); INK = (238, 234, 222)
MUT = (168, 176, 192); RED = (232, 84, 72); GOLD = (232, 178, 84)
TEAL = (84, 196, 196); LINE = (58, 70, 96)

def font(name, size):
    return ImageFont.truetype(os.path.join(F, name), size * S)

SER_B = "LiberationSerif-Bold.ttf"; SER = "LiberationSerif-Regular.ttf"
SAN_B = "LiberationSans-Bold.ttf"; SAN = "LiberationSans-Regular.ttf"
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def rect(x, y, w, h, fill=None, outline=None, width=1):
    d.rectangle([x*S, y*S, (x+w)*S, (y+h)*S], fill=fill, outline=outline, width=width*S)

def text(x, y, s, f, fill=INK, anchor="la"):
    d.text((x*S, y*S), s, font=f, fill=fill, anchor=anchor)

def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw * S:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def para(x, y, s, f, maxw, lh, fill=INK, maxlines=9):
    for ln in wrap(s, f, maxw)[:maxlines]:
        text(x, y, ln, f, fill); y += lh
    return y

def tag(x, y, label, color):
    f = font(SAN_B, 10)
    w = d.textlength(label, font=f) / S + 12
    rect(x, y, w, 16, fill=color)
    text(x + w/2, y + 8, label, f, (255, 255, 255), "mm")
    return w

TAGC = {"CONFIRMED": (26, 128, 72), "OFFICIAL": (52, 96, 180),
        "REPORTED": (176, 116, 28), "FORECAST": (128, 88, 180)}

# header
text(28, 14, "THE NIGHT THE WORLD WOKE TO", font(SAN_B, 15), GOLD)
text(996, 14, "THU 3 DEC 2026 · UTC", font(SAN_B, 13), MUT, "ra")
text(28, 34, "Thursday 3 December 2026", font(SER_B, 63), INK)
text(28, 108, "At least 25 dead in Ukraine; a Riyadh tower hit; Kim's train rolls home; Brent above $95.",
     font(SER, 19), MUT)
rect(28, 138, 968, 3, fill=GOLD)
nums = [("25", "Ukraine deaths, provisional"), ("4", "injured, Riyadh tower"),
        ("419-4", "House Epstein vote"), ("$95.53", "Brent, 02:05 GMT"),
        ("3,200 km", "Clipper flyby tonight"), ("44", "stories, 9 regions")]
x = 28
for n, lab in nums:
    w = 968 / len(nums)
    text(x + w/2, 146, n, font(SER_B, 26), GOLD, "ma")
    text(x + w/2, 178, lab, font(SAN, 11), MUT, "ma")
    x += w
rect(28, 196, 968, 1, fill=LINE)
tl = [("OVERNIGHT", "Kim train reported"), ("00:15 UTC", "BBC: toll hits 25"),
      ("02:05 GMT", "Brent $95.53"), ("02:22 UTC", "Seoul court ruling"),
      ("15:00 UTC", "Huang Senate hearing"), ("20:14 UTC", "Clipper flyby")]
x = 28
for t, lab in tl:
    w = 968 / len(tl)
    text(x + 4, 202, t, font(SAN_B, 11), TEAL)
    para(x + 4, 217, lab, font(SAN, 11), w - 8, 13, INK, 2)
    x += w

# dominant Kyiv scene
SY, SH = 248, 210
for i in range(SH):
    c = (10 + i // 6, 16 + i // 5, 36 + i // 3)
    rect(28, SY + i, 620, 1, fill=c)
d.ellipse([(560)*S, (SY+18)*S, (606)*S, (SY+64)*S], fill=(238, 232, 210))
for bx, bh, bw in [(40,90,64),(116,130,72),(200,76,58),(270,150,80),(362,96,62),(436,124,70),(518,84,60),(588,110,52)]:
    rect(28 + bx, SY + SH - bh, bw, bh, fill=(8, 12, 24))
    for wy in range(SY + SH - bh + 10, SY + SH - 12, 16):
        for wx in range(28 + bx + 8, 28 + bx + bw - 12, 18):
            if (wx + wy) % 3:
                rect(wx, wy, 9, 8, fill=(246, 198, 96))
d.ellipse([(300)*S, (SY+118)*S, (392)*S, (SY+176)*S], fill=(242, 140, 42))
d.ellipse([(322)*S, (SY+132)*S, (372)*S, (SY+166)*S], fill=(255, 206, 110))
for sx, sy in [(90, 30), (180, 18), (470, 26), (540, 44)]:
    d.line([(28+sx)*S, (SY+sy)*S, (330)*S, (SY+140)*S], fill=(255, 214, 140), width=3*S)
    d.ellipse([(28+sx-5)*S, (SY+sy-5)*S, (28+sx+5)*S, (SY+sy+5)*S], fill=(255, 230, 170))
text(44, SY + 14, "KYIV · DRONES AND MISSILES, 2 DEC — TOLL UPDATED 3 DEC", font(SAN_B, 14), (255, 255, 255))
text(44, SY + SH - 34, "at least 25 dead", font(SER_B, 34), (255, 255, 255))
# side leads
rect(660, SY, 336, 102, fill=(52, 44, 30))
rect(786, SY + 16, 52, 86, fill=(96, 104, 128))
for wy in range(SY + 24, SY + 96, 12):
    for wx in (794, 808, 822):
        rect(wx, wy, 8, 6, fill=(246, 214, 140))
d.ellipse([(790)*S, (SY+8)*S, (842)*S, (SY+36)*S], fill=(160, 160, 160))
text(674, SY + 10, "RIYADH · OLAYA TOWER, 02:00 LOCAL", font(SAN_B, 12), (255, 255, 255))
text(674, SY + 62, "4 injured", font(SER_B, 26), (255, 255, 255))
rect(660, SY + 110, 336, 100, fill=(30, 52, 40))
rect(686, SY + 148, 220, 28, fill=(34, 110, 72))
for wx in range(698, 892, 28):
    rect(wx, SY + 156, 17, 12, fill=(244, 224, 164))
rect(660, SY + 182, 336, 28, fill=(18, 34, 26))
text(674, SY + 120, "TIANJIN · KIM'S SPECIAL TRAIN", font(SAN_B, 12), (255, 255, 255))

# lead texts
LY = 470
leads = [
 ("1 · EUROPE · UKRAINE", "Ukraine counts at least 25 dead",
  "Russian drones and missiles hit Kyiv, Kharkiv, Zaporizhzhia and Poltava on 2 Dec; toll updated early 3 Dec. Interior minister said 24, 90+ injured. German embassy and opera house damaged; Kharkiv mourns today.",
  "BBC · Reuters", "CONFIRMED"),
 ("2 · MIDDLE EAST · GULF", "Riyadh tower hit; Brent tops $95",
  "Debris from a downed Houthi missile hit an Olaya office tower at 02:00 local, injuring 4. Iran threatens regional energy sites; LNG tanker struck in Hormuz, crew safe. Brent $95.53 at 02:05 GMT.",
  "Reuters · Saudi Civil Defense", "CONFIRMED"),
 ("3 · EAST ASIA · CHINA", "Kim reportedly heads home",
  "North Korea's leader reportedly left Tianjin by train after the first state visit to China in 44 years; tea and lunch with Xi on 2 Dec. Return not officially confirmed by either capital.",
  "Yonhap via Korea JoongAng Daily", "REPORTED"),
]
lw = (968 - 24) / 3
for i, (kick, head, body, src, tg) in enumerate(leads):
    x = 28 + i * (lw + 12)
    text(x, LY, kick, font(SAN_B, 11), RED)
    y = para(x, LY + 16, head, font(SER_B, 21), lw, 24, INK, 2)
    para(x, y + 2, body, font(SAN, 12.5), lw, 16, MUT, 6)
    text(x, LY + 158, "SOURCE: " + src, font(SAN, 10), MUT)
    tag(x + lw - 92, LY + 154, tg, TAGC[tg])

# pin map strip
MY, MH = 644, 132
rect(28, MY, 968, MH, fill=(22, 44, 66), outline=LINE)
def mx(lon): return 28 + (lon + 170) / 340 * 968
def my(lat): return MY + (78 - lat) / 140 * MH
CONT = [
 [(-168,66),(-125,72),(-95,69),(-80,73),(-65,62),(-55,52),(-70,42),(-76,35),(-81,26),(-89,29),(-97,26),(-94,18),(-83,9),(-90,14),(-105,20),(-117,33),(-124,46),(-150,60)],
 [(-79,9),(-64,10),(-44,-3),(-35,-8),(-40,-22),(-52,-33),(-65,-41),(-69,-54),(-74,-48),(-72,-30),(-70,-18),(-79,-8),(-80,1)],
 [(-17,15),(-10,31),(10,37),(30,31),(38,22),(48,11),(42,-2),(36,-20),(28,-33),(20,-35),(14,-22),(9,4),(-8,5),(-17,12)],
 [(-10,36),(7,44),(23,36),(40,47),(70,54),(100,56),(130,48),(142,52),(170,66),(140,72),(85,73),(32,70),(10,62),(0,52),(-9,43),(-9,37)],
 [(40,47),(70,54),(100,56),(130,48),(141,40),(135,34),(122,31),(110,20),(104,6),(98,10),(88,22),(77,8),(66,25),(52,26),(44,29),(36,36)],
 [(113,-22),(115,-34),(130,-32),(140,-38),(150,-37),(153,-25),(146,-19),(142,-11),(136,-15),(126,-14),(118,-20)],
]
for poly in CONT:
    d.polygon([(mx(a)*S, my(b)*S) for a, b in poly], fill=(74, 96, 84), outline=(96, 120, 104))
text(40, MY + 8, "WHERE IT HAPPENED — PINS 1-13", font(SAN_B, 12), GOLD)
PINS = [(1,31,50),(2,47,25),(3,126,40),(4,-77,39),(5,127,37),(6,56,27),
        (7,18,-34),(8,151,-34),(9,-56,-35),(10,37,55),(11,-15,13),(12,121,31),(13,140,36)]
for n, lon, lat in PINS:
    cx, cy = mx(lon), my(lat)
    d.ellipse([(cx-10)*S, (cy-10)*S, (cx+10)*S, (cy+10)*S], fill=RED, outline=(255,255,255), width=2*S)
    text(cx, cy, str(n), font(SAN_B, 11), (255, 255, 255), "mm")

# tier 2
TY = 782
tier2 = [
 ("Epstein bill to Trump", "Senate unanimous; House 419-4", "CONFIRMED"),
 ("Seoul: ex-first lady +5 yrs", "Court upholds; 9 yrs total", "CONFIRMED"),
 ("Huang Senate 15:00 UTC", "AI chip export controls", "FORECAST"),
 ("Clipper flyby 20:14 UTC", "3,200 km from Earth", "FORECAST"),
 ("Asia shares edge up", "Nikkei +0.5%; $ index 104.92", "CONFIRMED"),
 ("Rubio: war may spread", "Poland pushes NATO shootdowns", "CONFIRMED"),
 ("EU-Mercosur council", "First trade council today", "FORECAST"),
 ("Australia heatwave", "Sydney ~35C; fire danger", "FORECAST"),
 ("Gaia maps 2bn stars", "1.5 trillion observations", "OFFICIAL"),
 ("Gambia marble vote", "Campaign ends; vote 5 Dec", "CONFIRMED"),
]
tw = (968 - 4 * 10) / 5
for i, (h, b, tg) in enumerate(tier2):
    x = 28 + (i % 5) * (tw + 10); y = TY + (i // 5) * 72
    rect(x, y, tw, 66, fill=PANEL, outline=LINE)
    d.ellipse([(x+8)*S, (y+8)*S, (x+24)*S, (y+24)*S], fill=TEAL)
    text(x + 16, y + 16, str(i + 4), font(SAN_B, 10), (10, 20, 30), "mm")
    para(x + 30, y + 6, h, font(SAN_B, 12), tw - 36, 14, INK, 2)
    para(x + 8, y + 36, b, font(SAN, 10.5), tw - 16, 13, MUT, 2)
    tag(x + tw - 86, y + 48, tg, TAGC[tg])

# briefs + footer
BY = 934
briefs = [
 "Japan PMI 50.9, 6-month low — Reuters", "China PMI 51.4, jobs fall — Reuters",
 "Cape Town: 122 bodies probe", "Kenya oil output starts, 20,000 bpd",
 "Ford recalls 704,152 vehicles", "Bad Bunny tops Spotify Wrapped",
 "Premier League late drama", "Jose Chameleone dies at 47",
 "France poverty 5.6m, 20-yr high", "Mexico lawmakers occupy institute",
]
for i, b in enumerate(briefs):
    x = 28 + (i % 3) * 330; y = BY + (i // 3) * 16
    text(x, y, "· " + b, font(SAN, 11.5), INK)
rect(28, 1000, 968, 1, fill=LINE)
text(28, 1004, "DATE CHECK — not today's news: Mauritania boat (1 Dec) · UN Lebanon report (1 Dec) · China space-weapon test (late Oct) · India-NZ draw (1 Dec)",
     font(SAN_B, 10.5), RED)
text(28, 1017, "HOW SURE: CONFIRMED two sources · OFFICIAL authority record · REPORTED single source · FORECAST scheduled. Scenes drawn, not photographs.",
     font(SAN, 10.5), MUT)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save(os.path.join(BASE, "entry.png"), optimize=True)
print("entry.png", os.path.getsize(os.path.join(BASE, "entry.png")))
