"""Ramayan bhaag 101 (Baal kaand, sarg 50): preceded by Vishvamitra, Ram and Lakshman come to King Janak's place of
sacrifice; they praise the preparations (thousands of brahmins from many lands, hundreds of bullock carts). The sage
chooses a secluded place with water. Janak, with his priest Shatanand, hastens there, bows and offers water sweetened
with honey. All sit, the king among his ministers. Janak: "by your advent I have the fruit of my sacrifice; in twelve
days the gods will come for their share." Then he asks who the two princes are (lion-like, lotus-eyed, armed with
bows, like gods). Vishvamitra: "These are the sons of King Dasharath", tells of Siddhashram, the slain demons, Vishala,
Ahalya and Gautam: "Now we have come to see the great bow."
Left out: the exchange of greetings in detail, most of Janak's similes, the meeting with Gautam.
Script: scripts/101.md. Ram, Lakshman, Vishvamitra from the cast (unchanged); Janak and Shatanand new in the cast.
    python engine/bhaag101.py preview   -> out/preview_bhaag101.jpg
    python engine/bhaag101.py           -> out/sample_bhaag101.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree
import factory as fa
from front import front, turn
from bhaag001 import throne, seated, sit_ground, pillar
from bhaag006 import cloudbank, wgrad
from bhaag034 import hy
from bhaag036 import kalash
from bhaag099 import vedi
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ram", "Lakshman", "Vishvamitra", "Janak", "Shatanand"):
    rig.CAST[n.lower()] = fa.make(BY[n])
for i in range(4): rig.CAST[f"vipra{i}"] = fa.make(fa.auto("rishi", 10100 + i, CASTF, f"vipra{i}"))
MANTRI = [dict(BY["Sumantra"], name=f"mantri{i}", cloth=cl, edge=(240, 236, 220), crown="turban", turban_rgb=tb, beard=bd)
          for i, (cl, tb, bd) in enumerate((((150, 60, 40), (250, 230, 180), "moustache"), ((60, 90, 150), (240, 240, 230), "short")))]
for m in MANTRI: rig.CAST[m["name"]] = fa.make(m)

# ---------------- places
G = GY + 40
SAFF, IVORY = (240, 140, 40), (250, 240, 220)

def canopy(c, y, x0=-320, x1=W + 320, rgb=SAFF):
    """Scalloped cloth canopy edge of the pavilion with small bells."""
    c.drawRect(R(x0, y - 140, x1, y), fill(rgb))
    for i in range(int((x1 - x0) / 90) + 1):
        x = x0 + i * 90; c.drawPath(smooth([(x, y), (x + 45, y + 50), (x + 90, y)]), fill(rgb)); c.drawCircle(x + 45, y + 58, 9, fill((250, 200, 70)))
    c.drawLine(x0, y - 140, x1, y - 140, line((200, 60, 40), 10))

def p_mandap(c):
    """Janak's great yagya pavilion at Mithila: rows of white pillars going back, a saffron canopy, a big brick altar
    in the middle, golden towers of the city far behind under a morning sky."""
    r = random.Random(10101); wgrad(c, [(0, (110, 170, 230)), (.4, (220, 232, 240)), (.6, (255, 236, 206)), (1, (220, 190, 140))], -320, H + 320)
    cloudbank(c, r, 5, 200, 500, (255, 255, 255), .5, .8, 1.3)
    for i in range(10):
        x = -260 + i * 170; h = 160 + 120 * (i in (4, 5)) + r.uniform(-20, 20)
        c.drawRect(R(x, 1100 - h, x + 80, 1100), fill((244, 228, 196), .8)); c.drawPath(poly([(x - 8, 1100 - h), (x + 40, 1100 - h - 70), (x + 88, 1100 - h)]), fill((236, 176, 70), .8))
    c.drawRect(R(-320, 1100, W + 320, H + 320), fill((226, 200, 156)))
    look.row(c, look.stambh(IVORY, (230, 150, 50)), [-120, 120, 330], 1260, 1.0, .62, dy=-60)
    look.row(c, look.stambh(IVORY, (230, 150, 50)), [1200, 960, 750], 1260, 1.0, .62, dy=-60)
    canopy(c, 330)
    for i in range(9): c.drawLine(-320, 1240 + i * 110, W + 320, 1240 + i * 110, line((200, 170, 124), 3))
    c.drawPath(poly([(400, 1180), (680, 1180), (980, H + 320), (100, H + 320)]), fill((236, 214, 170)))

def cart(c, x, y, k=1., rgb=(150, 96, 56), top=(236, 220, 180), flip=False):
    """An unyoked bullock cart: a wooden box on two big spoked wheels, a curved cloth hood, the shaft resting on the
    ground."""
    c.save(); c.translate(x, y); c.scale(-k if flip else k, k)
    c.drawLine(80, -120, 300, -10, line((110, 70, 40), 12))
    shape(c, poly([(-160, -200), (120, -200), (120, -120), (-160, -120)]), rgb, 5)
    shape(c, smooth([(-170, -200), (-150, -330), (-20, -370), (110, -330), (130, -200)]), top, 5)
    for i in range(4): c.drawLine(-120 + i * 70, -210, -110 + i * 70, -345, line(mix(top, INK, .25), 3))
    c.drawCircle(-20, -90, 90, line((90, 56, 34), 14)); c.drawCircle(-20, -90, 14, fill((90, 56, 34)))
    for i in range(8): a = i * pi / 4; c.drawLine(-20, -90, -20 + cos(a) * 84, -90 + sin(a) * 84, line((110, 70, 40), 6))
    c.restore()

def tent(c, x, y, w, h, rgb):
    shape(c, poly([(x - w, y), (x, y - h), (x + w, y)]), rgb, 5); c.drawPath(poly([(x - w * .18, y), (x, y - h * .5), (x + w * .18, y)]), fill(mix(rgb, INK, .45)))

def p_padaav(c):
    """The camp of the brahmins round the pavilion: tents, many bullock carts parked in rows, smoke of the yagya behind."""
    r = random.Random(10102); wgrad(c, [(0, (120, 176, 232)), (.45, (226, 234, 240)), (.6, (250, 232, 196)), (1, (200, 170, 120))], -320, H + 320)
    cloudbank(c, r, 5, 220, 520, (255, 255, 255), .5, .8, 1.3)
    c.drawPath(smooth([(-320, 1080), (100, 1020), (600, 1060), (1000, 1000), (1400, 1050), (1400, 1200), (-320, 1200)]), fill((150, 170, 110)))
    for i in range(9): tent(c, -250 + i * 190 + r.uniform(-30, 30), 1110, 90, 170, r.choice([(240, 230, 210), (240, 170, 80), (220, 120, 70)]))
    c.drawRect(R(-320, 1110, W + 320, H + 320), fill((214, 190, 146)))
    for i, x in enumerate((-160, 160, 480, 800, 1120)): cart(c, x, 1190, .62, flip=i % 2 == 1)
    for i, x in enumerate((-40, 640, 1260)): cart(c, x, 1290, .8, rgb=(160, 100, 60), top=(240, 190, 120), flip=i % 2 == 0)
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(1320, 2200); c.drawLine(x, y, x + 40, y, line((180, 150, 106), 4))

def p_jal(c):
    """The secluded place the sage chose: a quiet pond under big trees, lotus leaves, a grass bank; the pavilion far."""
    r = random.Random(10103); wgrad(c, [(0, (100, 160, 220)), (.45, (210, 232, 230)), (.62, (236, 236, 200)), (1, (130, 160, 90))], -320, H + 320)
    for x in (560, 700, 840): c.drawRect(R(x, 900, x + 26, 1060), fill((244, 230, 200), .6))
    c.drawRect(R(520, 860, 900, 900), fill((240, 150, 50), .6))
    c.drawPath(smooth([(-320, 1100), (200, 1040), (700, 1080), (1400, 1030), (1400, 1250), (-320, 1250)]), fill((110, 160, 90)))
    for x, h in ((-160, 1150), (1230, 1100), (180, 900)): tree(c, x, 1260, h, r, (50, 120, 60), (90, 64, 44))
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((120, 170, 90)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1260, 1460); c.drawLine(x, y, x + r.uniform(-8, 8), y - 30, line((80, 140, 60), 4))

def p_aasan(c):
    """Inside the pavilion where all are seated: carved ivory pillars, saffron curtains, a lit altar at the side, the
    king's seat in the middle."""
    r = random.Random(10104); wgrad(c, [(0, (150, 70, 40)), (.5, (236, 170, 100)), (1, (250, 214, 160))], -320, H + 320)
    glow(c, 540, 800, 700, (255, 236, 200), .55)
    for x in (-60, 1140): c.drawPath(poly([(x - 200, 300), (x + 200, 300), (x + 120, 1260), (x - 120, 1260)]), fill((220, 110, 40)))
    throne(c, 540)
    for x in (110, 970): pillar(c, x, 360, 1290, 44, (246, 232, 206), (236, 170, 60))
    canopy(c, 300)
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((200, 150, 100)))
    c.drawPath(poly([(380, 1260), (700, 1260), (1100, H + 320), (-20, H + 320)]), fill((200, 50, 50)))
    for y in (1320, 1440, 1600, 1800): c.drawLine(-320, y, W + 320, y, line((160, 110, 70), 3, .5))

# ---------------- things
def smoke(c, x, y, T, k=1., a=.3):
    """Yagya smoke rising and drifting from an altar."""
    for i in range(7):
        u = ((T * .18 + i / 7) % 1); xx = x + sin(T * .7 + i) * 40 * u + 120 * u * k; yy = y - 700 * u * k
        c.drawCircle(xx, yy, (40 + 140 * u) * k, fill((236, 232, 226), a * (1 - u)))
def agni(c, x, y, k, T):
    vedi(c, x, y, k, lit=True, T=T); look.light(c, x, y - 80 * k, (255, 170, 70), 300 * k, .7)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Ram and Lakshman, big, walk into Janak's huge yagya pavilion; the altar fire and its smoke behind; the
    camera pushes in."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.3 + .1 * u; y0 = G + 60
    cam(c, z, 500, hy(z, y0 - 900, 640)); bg(c, "mandap", p_mandap, -40 * u, 0)
    smoke(c, 560, 1180, T, 1.2, .35); agni(c, 560, 1220, 1.3, T)
    walk(c, "lakshman", 660, 770, t, 0, 2.4, .94, 1, y0 - 10, weapon=True, mood="n", head=-4)
    walk(c, "ram", 230, 330, t, 0, 2.2, 1.04, 1, y0 + 20, weapon=True, mood="n", head=-6 * ss((t - 1.6) / .5))
    vig(c)
def s_mandap(c, t, D, tk, T):
    """The pavilion, wider: brahmins chant around the altar fire; Vishvamitra leads Ram and Lakshman in from the left."""
    look.sun(.4, .12, .3); u = ss(t / D); z = .86 + .05 * u; y0 = G + 40
    cam(c, z, 540, hy(z, y0 - 900, 600)); bg(c, "mandap", p_mandap, 30 * u, 0)
    smoke(c, 880, 1200, T, 1.0, .3)
    for i, (x, d) in enumerate(((750, 1), (1010, -1))):
        stand(c, f"vipra{i}", "namaste", x, T + i, .64, d, y0 - 160, weapon=False, mood="n", head=8 + 4 * sin(T * 2 + i))
    agni(c, 880, y0 - 120, 1.0, T)
    stand(c, "vipra2", "namaste", 1110, T, .76, -1, y0 - 20, weapon=False, mood="n", head=10 + 4 * sin(T * 2.3))
    walk(c, "vishvamitra", -60, 500, t, 0, D * .7, .88, 1, y0 + 40, weapon=True, mood="n")
    walk(c, "lakshman", -600, 10, t, .2, D * .8, .84, 1, y0 + 30, weapon=True, mood="n")
    walk(c, "ram", -340, 255, t, .1, D * .75, .9, 1, y0 + 60, weapon=True, mood="happy")
    vig(c)
def s_padaav(c, t, D, tk, T):
    """Ram, close at the left, speaks in wonder of the preparations, his hand opening towards the carts and tents;
    Vishvamitra at the right listens and smiles."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.3 + .06 * u; y0 = G + 40
    cam(c, z, 570, hy(z, y0 - 920, 640)); bg(c, "padaav", p_padaav, -30 * u, 0)
    p = ss((t - D * .35) / .4) - ss((t - D * .85) / .3)
    stand(c, "ram", "stand", 300, T, 1.04, 1, y0 + 10, weapon=True, mood="happy", talk=tk.get("RAM", 0), a1u=40, a1f=100, a2u=10 + 35 * p, a2f=30 + 30 * p, head=-4 * p)
    stand(c, "vishvamitra", "stand", 870, T, 1.02, -1, y0, weapon=True, mood="happy", a1u=20, a1f=60, head=4 + 4 * sin(T * 1.6))
    vig(c)
def s_jal(c, t, D, tk, T):
    """By the quiet pond the sage stands at rest; then, hearing of him, King Janak hurries in from the right, Shatanand
    behind him; Vishvamitra turns to them."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.04 + .06 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 900, 640)); bg(c, "jal", p_jal, 20 * u, 0)
    look.water(c, y0 - 20, y0 - 50, (40, 90, 100))
    for i, (x, y, s) in enumerate(((120, y0 + 90, .7), (420, y0 + 200, .9), (900, y0 + 130, .8))): look.kamal(c, x, y, s, i)
    a = D * .4
    stand(c, "vishvamitra", "stand", 280, T, 1.0, 1, y0 - 60, weapon=True, mood="n" if t < a + .6 else "happy", head=6 - 10 * ss((t - a) / .5), a1u=20, a1f=60)
    walk(c, "shatanand", 1420, 980, t, a + .2, D * .95, .94, -1, y0 - 80, weapon=True, mood="n")
    walk(c, "janak", 1300, 700, t, a, D * .85, 1.02, -1, y0 - 50, mood="happy", A=70)
    vig(c)
def s_arghya(c, t, D, tk, T):
    """Janak bows low before the sage with joined hands, the golden pot of honey water set before him; Shatanand bows
    too; Vishvamitra raises his hand in blessing."""
    look.sun(.4, .12, .3); u = ss(t / D); z = 1.1 + .04 * u; y0 = G + 40
    cam(c, z, 580, hy(z, y0 - 920, 640)); bg(c, "jal", p_jal, -20 * u, 0)
    look.water(c, y0 + 30, y0, (40, 90, 100))
    b = ss((t - .2) / .5) - .6 * ss((t - D * .5) / .5); k = ss((t - D * .45) / .5)
    stand(c, "shatanand", "namaste", 980, T, .9, -1, y0 - 30, weapon=False, mood="happy", head=8 + 12 * b, lean=6 * b)
    stand(c, "vishvamitra", "stand", 250, T, 1.0, 1, y0 - 10, weapon=False, mood="happy", a1u=30 + 100 * k, a1f=70 + 60 * k, head=-2)
    stand(c, "janak", "namaste", 740, T, 1.0, -1, y0, weapon=False, mood="happy", head=10 + 18 * b, lean=8 + 14 * b)
    look.light(c, 500, y0 - 100, (255, 220, 140), 200, .5 * ss((t - D * .35) / .4))
    kalash(c, 500, y0 - 6, .75)
    vig(c)
def s_phal(c, t, D, tk, T):
    """Inside the pavilion: Janak on his seat FACING US among his ministers, joyful, tells the sage his arrival is the
    fruit of the yagya; the camera moves in to his face."""
    look.sun(.4, .12, .2); u = ss(t / D); z = 1.04 + .3 * u; y0 = G + 20
    cam(c, z, 540, 960 + 30 * u); bg(c, "aasan", p_aasan, 0, 0)
    seated(c, "janak", T, 540, .94, arms="talk", talk=tk.get("JA", 0), mood="happy")
    for i, (x, d) in enumerate(((170, 1), (910, -1))):
        stand(c, f"mantri{i}", "stand", x, T + i, .86, d, y0, weapon=False, mood="n", head=6 + 6 * sin(T * 1.3 + i * 2), a1u=20, a1f=60)
    vig(c)
def s_prashna(c, t, D, tk, T):
    """Janak, close, asks who the two princes are; then Ram and Lakshman, big, face us (front view), a soft light
    behind them (lion-like, lotus-eyed); Ram raises his hand."""
    cut = D * .45; look.sun(.4, .12, .2)
    if t < cut:
        u = ss(t / cut); z = 1.5 + .06 * u
        cam(c, z, 540, 900); bg(c, "aasan", p_aasan, 0, 0)
        seated(c, "janak", T, 540, .94, arms="talk", talk=tk.get("JA", 0), mood="n")
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.24 + .08 * v; y0 = G + 40
    cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "mandap", p_mandap, -20 * v, 0)
    look.light(c, 540, y0 - 600, (255, 230, 170), 520, .3 + .2 * ss(q / .8))
    front(c, "lakshman", 760, y0 - 10, .94, T, sit=0, arms="rest", mood="n", shadow=True)
    front(c, "ram", 340, y0 + 10, 1.0, T, sit=0, arms=("rest", "abhay", ss((q - .6) / .5)), mood="happy", shadow=True)
    vig(c)
def s_putra(c, t, D, tk, T):
    """Vishvamitra, close at the right, proudly names them sons of King Dasharath; Janak at the left (standing now,
    side view) listens and nods."""
    look.sun(.4, .12, .2); u = ss(t / D); z = 1.32 + .06 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 920, 640)); bg(c, "mandap", p_mandap, 20 * u, 0)
    nod = 10 * ss((t - D * .5) / .3) * (.5 + .5 * sin(T * 6))
    stand(c, "janak", "stand", 280, T, 1.0, 1, y0, weapon=False, mood="happy", head=4 + nod, a1u=20, a1f=60)
    stand(c, "vishvamitra", "stand", 840, T, 1.04, -1, y0 + 10, weapon=True, mood="happy", talk=tk.get("VM", 0), a1u=40, a1f=100)
    vig(c)
def s_dhanush(c, t, D, tk, T):
    """Payoff: Vishvamitra tells Janak of the demons slain and Ahalya freed, Ram beside them; then Janak, close,
    facing us, taken aback: they have come to see the great bow."""
    cut = D * .58; look.sun(.4, .12, .2)
    if t < cut:
        u = ss(t / cut); z = 1.12 + .06 * u; y0 = G + 40
        cam(c, z, 560, hy(z, y0 - 940, 640)); bg(c, "mandap", p_mandap, -20 * u, 0)
        stand(c, "ram", "stand", 290, T, .98, 1, y0 - 20, weapon=True, mood="happy", head=2 * sin(T * 1.1))
        stand(c, "vishvamitra", "stand", 830, T, 1.04, -1, y0 + 10, weapon=False, mood="n", talk=tk.get("VM", 0), a1u=40, a1f=100)
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.5 + .12 * v
    cam(c, z, 540, 900); bg(c, "aasan", p_aasan, 0, 0)
    look.light(c, 540, 820, (255, 230, 170), 380, .3 + .15 * ss(q / .6))
    seated(c, "janak", T, 540, .94, arms=("talk", "namaste", ss(q / .6)), mood="shock")
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 51): Shatanand, Gautam's and Ahalya's son, close, filled with wonder, looks at Ram and turns to the
    sage with a question."""
    look.sun(.4, .12, .2); u = ss(t / D); z = 1.3 + .06 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 900, 640)); bg(c, "mandap", p_mandap, 30 * u, 0)
    k = ss((t - 1.4) / .5)
    stand(c, "ram", "stand", 250, T, 1.0, 1, y0, weapon=True, mood="n", head=2 * sin(T * 1.2))
    stand(c, "shatanand", "stand", 850, T, 1.0, -1, y0 + 10, weapon=True, mood="shock" if t < 1.6 else "happy", a1u=20 + 30 * k, a1f=60 + 40 * k, head=-6 + 8 * k)
    vig(c)

N = (S, "+2%", "+0Hz"); VMV = (M, "-4%", "-18Hz"); RAMV = (M, "+2%", "+4Hz"); JAV = (M, "-2%", "-8Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+6Hz"), "सोचो, ये दो राजकुमार जनक के यज्ञ में क्या देखने आए?", "Socho, yeh do *rajkumar* Janak ke yagya mein kya *dekhne* aaye?", pad=.1),
 L("mandap", "N", (S, "+8%", "+0Hz"), "विश्वामित्र के साथ राम और लक्ष्मण पहुँचे राजा जनक के यज्ञ में।", "Vishvamitra ke saath Ram aur Lakshman pahunche Raja *Janak* ke *yagya* mein.", pad=.1),
 L("padaav", "RAM", (M, "+6%", "+6Hz"), "गुरुदेव! हज़ारों ब्राह्मण, सैकड़ों बैलगाड़ियाँ, कितनी भव्य तैयारी!", "Gurudev! *Hazaaron brahman*, saikdon *bailgaadiyan*, kitni bhavya taiyaari!", pad=.1),
 L("jal", "N", (S, "+10%", "+2Hz"), "मुनि ने जल के पास जगह चुनी, और राजा जनक खुद दौड़े आए!", "Muni ne *jal* ke paas jagah chuni, aur Raja Janak khud *daude* aaye!", pad=.1),
 L("arghya", "N", (S, "-2%", "+0Hz"), "पुरोहित शतानंद के साथ जनक ने प्रणाम किया, मधु मिला जल अर्पित किया।", "Purohit *Shatanand* ke saath Janak ne pranaam kiya, *madhu* mila jal arpit kiya.", pad=.1),
 L("phal", "JA", JAV, "आपके आने से मुझे यज्ञ का फल मिल गया! बारह दिन में देवता आएँगे।", "Aapke aane se mujhe yagya ka *phal* mil gaya! *Baarah din* mein devta aayenge.", pad=.1),
 L("prashna", "JA", (M, "-2%", "-6Hz"), "ये दो कुमार कौन हैं? शेर जैसी चाल, कमल जैसी आँखें! किसके पुत्र हैं?", "Yeh do kumar kaun hain? *Sher* jaisi chaal, *kamal* jaisi aankhen! Kiske putra hain?", pad=.1),
 L("putra", "VM", VMV, "ये राजा दशरथ के पुत्र हैं!", "Yeh Raja *Dashrath* ke putra hain!", pad=.15, pre=.4),
 L("dhanush", "VM", (M, "-6%", "-18Hz"), "राक्षसों का वध, अहल्या का उद्धार... और अब हम आए हैं महान धनुष देखने!", "Rakshason ka vadh, Ahalya ka uddhaar... aur ab hum aaye hain *mahaan dhanush* dekhne!", pad=.2, pre=.2),
 L("agle", "N", (S, "+8%", "+4Hz"), "अगले भाग में: अहल्या के बेटे शतानंद ने क्या पूछा?", "Agle bhaag mein: Ahalya ke bete *Shatanand* ne kya *poocha*?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, mandap=1, padaav=1, jal=2, arghya=0, phal=0, prashna=1, putra=1, dhanush=2, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .11), (110.0, .07), (146.8, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [294, 330, 370, 440, 494, 587]; r = random.Random(101)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .27
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .28 if k % 8 == 0 else .18)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 500 * x) * np.exp(-x * 50), .06)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    fire = lambda t, d, g: au.add(f, t, au.band(au.noise(d), 200, 1800) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.0), .16); fire(s, D, .08); au.add(f, s + .4, au.bell(587, 3.0), .1)
        if n == "mandap": fire(s, D, .06)
        if n == "arghya": au.add(f, s + D * .4, au.bell(784, 2.5), .1)
        if n == "putra": au.add(f, s, boom(.8), .12)
        if n == "dhanush": au.add(f, s + D * .58, boom(1.0), .16); au.add(f, s + D * .58, au.bell(440, 3.0), .12)
        if n == "agle": au.add(f, s + .2, boom(.9), .1)
if __name__ == "__main__": run("bhaag101", LINES, SH, ("RAMAYAN  |  BHAAG 101", "JANAK KA YAGYA"), mus, fx)
