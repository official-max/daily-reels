"""Ramayan bhaag 40 (Uttar kaand, sarg 30): Indra is captive. Brahma comes with the gods to Lanka and, from the sky,
praises Ravan's son: he will be known as Indrajit; release Mahendra. Indrajit asks for immortality; Brahma: none on
earth is immortal. Meghnad then asks: when he fights after worshipping the fire, let death not touch him (without the
oblations, may he perish); "so be it". Indra is released but sad; Brahma asks him: did you not commit a great sin?
Brahma tells of Ahalya, given to the sage Gautama; Indra took the sage's form and wronged her; Gautama cursed him: you
will fall captive to your enemy in battle and your rule will not be stable. That curse is why he was defeated; Indra
performs a sacrifice to Vishnu and returns to heaven.
Script: scripts/040.md. Indra, Meghnad, Ravan, Brahma from cast/ramayan.json; Gautam new in the cast file. 60 fps.
    python engine/bhaag040.py preview   -> out/preview_bhaag040.jpg
    python engine/bhaag040.py           -> out/sample_bhaag040.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, stars
import factory as fa
from bhaag001 import petals
from bhaag003 import lotus_seat
from bhaag005 import fire
from bhaag006 import wgrad, cloudbank
from bhaag023 import flash, ghost
from bhaag024 import fade
from bhaag034 import hy, sparks
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast (approved designs, unchanged; Gautam new in cast/ramayan.json)
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Indra", "Meghnad", "Brahma", "Gautam"): rig.CAST[n.lower()] = fa.make(BY[n])

# ---------------- places, painted once (all new)
def p_bandigrih(c):
    """Hook: Lanka's prison hall, dark maroon stone, violet light from above."""
    r = random.Random(4001); wgrad(c, [(0, (14, 4, 20)), (.5, (60, 18, 50)), (.8, (90, 30, 60)), (1, (20, 6, 20))], -320, H + 320)
    for x in (-160, 180, 900, 1240):
        c.drawRect(R(x - 70, 300, x + 70, 1400), fill((44, 12, 30))); c.drawRect(R(x - 90, 300, x + 90, 350), fill((80, 30, 46)))
        c.drawLine(x - 50, 360, x - 50, 1390, line((90, 40, 60), 6, .5))
    glow(c, 540, 700, 520, (170, 110, 240), .3)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((40, 16, 34)))
    for y in (1450, 1560, 1700): c.drawLine(-320, y, W + 320, y, line((70, 30, 54), 4, .6))
def p_lanka(c):
    """Lanka by night, lit from above by Brahma's light: deep blue sky, golden towers."""
    r = random.Random(4002); wgrad(c, [(0, (16, 16, 50)), (.45, (70, 50, 110)), (.72, (220, 140, 90)), (1, (50, 30, 40))], -320, H + 320); stars(c, r, 70, 900)
    for x, h in ((-80, 420), (90, 300), (260, 520), (800, 460), (960, 320), (1140, 400)):
        c.drawPath(poly([(x - 60, 1360), (x - 60, 1360 - h), (x, 1360 - h - 140), (x + 60, 1360 - h), (x + 60, 1360)]), fill((110, 60, 40)))
        for k in range(3): c.drawRect(R(x - 14, 1300 - h + k * 90, x + 14, 1330 - h + k * 90), fill((255, 200, 90), .8))
    c.drawRect(R(-320, 1360, W + 320, H + 320), fill((120, 80, 60)))
    for y in (1440, 1560, 1700): c.drawLine(-320, y, W + 320, y, line((90, 56, 40), 4, .6))
def p_kamal(c):
    """Brahma's sky: pink and gold clouds."""
    r = random.Random(4003); wgrad(c, [(0, (90, 60, 140)), (.45, (240, 150, 170)), (.75, (255, 220, 160)), (1, (200, 140, 150))], -320, H + 320)
    cloudbank(c, r, 12, 200, 600, (255, 210, 220), .5, 1.0, 2.0)
    cloudbank(c, r, 14, 1150, 1450, (255, 236, 220), .8, 1.0, 1.8)
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((250, 220, 210)))
def p_mahal(c):
    """Meghnad in Ravan's palace: crimson walls, gold arches, torches."""
    r = random.Random(4004); wgrad(c, [(0, (40, 6, 16)), (.5, (130, 30, 40)), (1, (60, 14, 20))], -320, H + 320)
    for x in range(-260, W + 300, 300):
        p = skia.Path(); p.moveTo(x, 1400); p.lineTo(x, 700); p.quadTo(x + 120, 480, x + 240, 700); p.lineTo(x + 240, 1400)
        c.drawPath(p, fill((90, 16, 28))); c.drawPath(p, line((240, 180, 70), 10))
        glow(c, x + 120, 820, 120, (255, 160, 60), .35)
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((70, 20, 26)))
    for y in (1480, 1600, 1760): c.drawLine(-320, y, W + 320, y, line((120, 50, 40), 4, .6))
def p_yagyaraat(c):
    """Meghnad's fire worship: black-blue night, red glow low down."""
    r = random.Random(4005); wgrad(c, [(0, (6, 6, 20)), (.55, (30, 20, 50)), (.8, (120, 40, 30)), (1, (30, 10, 14))], -320, H + 320); stars(c, r, 50, 800)
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((50, 24, 24)))
    for y in (1460, 1580): c.drawLine(-320, y, W + 320, y, line((90, 40, 30), 4, .6))
def p_mukti(c):
    """Indra released: a pale grey-blue morning, mist."""
    r = random.Random(4006); wgrad(c, [(0, (60, 70, 100)), (.5, (150, 160, 180)), (.8, (210, 200, 190)), (1, (110, 110, 120))], -320, H + 320)
    cloudbank(c, r, 12, 900, 1250, (190, 196, 210), .6, 1.0, 1.8)
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((150, 150, 160)))
    cloudbank(c, r, 14, 1410, 1500, (196, 200, 214), .9, 1.0, 1.6)
def hut(c, x, y, k, lit=True):
    c.save(); c.translate(x, y); c.scale(k, k)
    shape(c, poly([(-170, 0), (-170, -220), (170, -220), (170, 0)]), (120, 84, 54), 6)
    shape(c, poly([(-220, -200), (0, -360), (220, -200)]), (150, 120, 60), 6)
    for i in range(7): c.drawLine(-200 + i * 66, -210, -10 + i * 10, -350, line((110, 86, 40), 4, .6))
    shape(c, poly([(-50, 0), (-50, -150), (50, -150), (50, 0)]), (255, 200, 110) if lit else (40, 26, 20), 4); c.restore()
def p_chandni(c):
    """Flashback: Gautam's ashram on a moonlit night, blue-silver, a hut with a lamp, trees."""
    r = random.Random(4007); wgrad(c, [(0, (8, 14, 40)), (.6, (40, 60, 100)), (1, (20, 30, 50))], -320, H + 320); stars(c, r, 90, 900)
    glow(c, 860, 360, 260, (220, 230, 255), .5); c.drawCircle(860, 360, 80, fill((246, 244, 226)))
    for i in range(8): x = -260 + i * 230 + r.uniform(-40, 40); h = r.uniform(520, 820); c.drawLine(x, 1390, x, 1390 - h, line((20, 24, 30), 24)); [c.drawCircle(x + r.uniform(-90, 90), 1390 - h + r.uniform(-60, 80), r.uniform(70, 120), fill((20, 36, 40))) for _ in range(5)]
    hut(c, 860, 1390, 1.1)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((30, 44, 54)))
    for y in (1460, 1580, 1720): c.drawLine(-320, y, W + 320, y, line((50, 66, 76), 4, .5))
def p_shrap(c):
    """The curse: the ashram under an angry orange-grey storm sky."""
    r = random.Random(4008); wgrad(c, [(0, (30, 20, 30)), (.45, (120, 60, 50)), (.72, (240, 140, 60)), (1, (60, 30, 30))], -320, H + 320)
    cloudbank(c, r, 12, 150, 560, (60, 40, 50), .7, 1.0, 2.2)
    for i in range(6): x = -200 + i * 300 + r.uniform(-30, 30); h = r.uniform(400, 600); c.drawLine(x, 1390, x, 1390 - h, line((40, 24, 20), 20)); [c.drawCircle(x + r.uniform(-80, 80), 1390 - h + r.uniform(-50, 60), r.uniform(60, 100), fill((44, 40, 26))) for _ in range(4)]
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((90, 60, 40)))
    for y in (1460, 1580, 1720): c.drawLine(-320, y, W + 320, y, line((70, 46, 30), 4, .5))
def p_swarg(c):
    """Indra's sacrifice to Vishnu: a golden dawn, white clouds, palace towers of heaven far above."""
    r = random.Random(4009); wgrad(c, [(0, (60, 110, 200)), (.45, (170, 200, 240)), (.72, (255, 230, 160)), (1, (220, 180, 120))], -320, H + 320)
    for x, h in ((120, 300), (300, 400), (780, 380), (960, 280)):
        c.drawPath(poly([(x - 40, 760), (x - 40, 760 - h), (x, 760 - h - 90), (x + 40, 760 - h), (x + 40, 760)]), fill((255, 240, 200), .55))
    cloudbank(c, r, 14, 700, 860, (255, 255, 255), .7, 1.0, 1.8)
    cloudbank(c, r, 12, 1150, 1350, (255, 240, 220), .6, 1.0, 1.8)
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((210, 180, 130)))
    for y in (1460, 1580, 1720): c.drawLine(-320, y, W + 320, y, line((180, 150, 100), 4, .6))
def p_narmada(c):
    """Teaser: the Narmada at dusk, purple hills of the Vindhya, a white sandy bank."""
    r = random.Random(4010); wgrad(c, [(0, (40, 30, 80)), (.4, (200, 110, 120)), (.6, (255, 190, 120)), (1, (80, 60, 80))], -320, H + 320)
    c.drawPath(poly([(-320, 1050), (-100, 800), (150, 950), (420, 760), (700, 930), (980, 780), (1400, 1000), (1400, 1120), (-320, 1120)]), fill((90, 60, 110)))
    c.drawRect(R(-320, 1100, W + 320, 1330), fill((70, 110, 160)))
    for i in range(14): y = 1120 + i * 15; c.drawLine(r.uniform(-300, 900), y, r.uniform(200, 1400), y, line((230, 200, 180), 3, .5))
    c.drawRect(R(-320, 1320, W + 320, H + 320), fill((240, 224, 196)))
    for y in (1420, 1560, 1720): c.drawLine(-320, y, W + 320, y, line((220, 200, 170), 4, .6))

# ---------------- things
G = GY + 40
def P_(c, who, n, x, T, s, d, y, **k): k.setdefault("weapon", True); return stand(c, who, n, x, T, s, d, y, **k)
def loops(c, T, x, y, rx, ry, u, front):
    """Maaya bonds: glowing violet rope loops AROUND a person (back half before, front half after the body)."""
    for i, dy in enumerate((-.9, 0., .9)):
        r_ = rx * (1.8 - .8 * u); q = R(x - r_, y + dy * ry - r_ * .22, x + r_, y + dy * ry + r_ * .22)
        a0, sw = (0, 180) if front else (180, 180)
        p = skia.Path(); p.addArc(q, a0 + 8 * sin(T * 3 + i), sw)
        c.drawPath(p, line((200, 140, 255), 26, .35 * u)); c.drawPath(p, line((240, 210, 255), 9, .95 * u))
def linga(c, x, y, k, T):
    """A golden Shiva-linga on a sandy altar with a heap of flowers."""
    c.save(); c.translate(x, y); c.scale(k, k); GO = (250, 200, 70)
    shape(c, poly([(-160, 0), (160, 0), (140, -60), (-140, -60)]), (230, 210, 170), 5)
    shape(c, oval(0, -90, 130, 34), GO, 5); shape(c, poly([(110, -100), (190, -90), (190, -70), (110, -78)]), GO, 4)
    shape(c, smooth([(-55, -96), (-55, -230), (0, -280), (55, -230), (55, -96)]), (255, 214, 90), 5)
    for i in range(3): c.drawLine(-40, -200 + i * 14, 40, -200 + i * 14, line((255, 250, 240), 6))
    r = random.Random(4020)
    for i in range(26): a = r.uniform(-1, 1); c.drawCircle(-150 + 300 * r.random(), -10 - 20 * r.random(), 14, fill(r.choice([(250, 120, 40), (250, 220, 70), (240, 70, 90), (255, 255, 240)])))
    c.restore()

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.2, .7), (1.5, .6)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.3 + .08 * u; x, s = 540, 1.06; cam(c, z, x, hy(z, G - 900, 420)); bg(c, "bandigrih", p_bandigrih, -30 * u)
    look = 22 * sin(T * 2.0); cy = G - 300 * s
    loops(c, T, x, cy, 120 * s, 70 * s, 1., False)
    P_(c, "indra", "kneel", x, T, s, 1 if sin(T * 1.1) > -.3 else -1, G, mood="angry" if t < 1.5 else "sad", weapon=False, head=6 + look, a1u=30, a1f=70)
    loops(c, T, x, cy, 120 * s, 70 * s, 1., True)
    sparks(c, T, 8, x, G - 100, .6); flash(c, t, .2, .35, (220, 180, 255)); vig(c)
def s_lanka(c, t, D, tk, T):
    u = ss(t / D); z = 1.05 + .08 * u; cam(c, z, 560, hy(z, G - 1150, 330)); bg(c, "lanka", p_lanka, 40 * u)
    k = ss(t / (D * .55)); by = G - 420 - 600 * (1 - k)
    fade(c, .3 + .7 * k, lambda: (lotus_seat(c, 290, by + 10, .8, T), P_(c, "brahma", "stand", 290, T, .86, 1, by, a1u=60 + 30 * ss((t - D * .5) / .6), a1f=110, mood="happy", shadow=False)))
    lk = ss((t - .4) / .5)
    P_(c, "ravan", "guard" if lk < .5 else "stand", 860, T, .98, -1, G, mood="angry" if lk < .5 else "n", head=-4 - 22 * lk + 3 * sin(T * 1.5))
    petals(c, T, 18, 4001); vig(c)
def s_brahma(c, t, D, tk, T):
    u = ss(t / D); z = 1.55 + .1 * u; cam(c, z, 560, hy(z, G - 880, 440)); bg(c, "kamal", p_kamal, -40 * u)
    lotus_seat(c, 560, G + 10, .95, T)
    P_(c, "brahma", "talk", 560, T, 1.0, -1, G, talk=tk.get("BR", 0), mood="happy" if t < D * .6 else "n", a1u=50, a1f=110, a2u=10 + 4 * sin(T * 1.7), a2f=40, head=-4 + 3 * sin(T * 1.2), shadow=False)
    petals(c, T, 24, 4002); vig(c)
def s_amar(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .55, .6)], amp=8); c.translate(sx, sy)
    u = ss(t / D); z = 1.65 + .14 * u; cam(c, z, 520, hy(z, G - 870, 430)); bg(c, "mahal", p_mahal, 40 * u)
    P_(c, "meghnad", "stand", 520, T, 1.04, 1, G, talk=tk.get("MG", 0), mood="angry" if t > D * .5 else "happy", a1u=50, a1f=110, head=-8 + 3 * sin(T * 1.4))
    sparks(c, T, 6, 520, G - 200, .4); vig(c)
def s_vardaan(c, t, D, tk, T):
    u = ss(t / D); z = 1.25 + .12 * u; cam(c, z, 520, hy(z, G - 880, 470)); bg(c, "yagyaraat", p_yagyaraat, -40 * u)
    big = .8 + .5 * ss((t - D * .5) / .6)
    fire(c, 720, G - 10, 1.25 * big, T)
    nm = ss((t - .3) / .6)
    P_(c, "meghnad", "namaste" if nm > .5 else "stand", 380, T, 1.04, 1, G, mood="n" if nm < .5 else "happy", weapon=nm < .5, head=6 - 10 * ss((t - D * .5) / .5))
    sparks(c, T, 14, 720, G - 260, .8); flash(c, t, D * .5, .3, (255, 200, 120)); vig(c)
def s_udaas(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .08 * u; cam(c, z, 540, hy(z, G - 900, 420)); bg(c, "mukti", p_mukti, -30 * u)
    b = 1 - ss(t / .8)
    P_(c, "brahma", "talk", 260, T, .98, 1, G, mood="n", a1u=50 + 15 * ss((t - D * .5) / .5), a1f=110, head=-2 + 3 * sin(T * 1.3), shadow=True)
    if b > 0: loops(c, T, 900, G - 330, 120, 70, b, False)
    walk(c, "indra", 900, 760, t, .7, 2.8, 1.0, -1, G, mood="sad", head=18 + 4 * sin(T * 1.1))
    if b > 0: loops(c, T, 900, G - 330, 120, 70, b, True)
    vig(c)
def s_chhal(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 520, hy(z, G - 880, 430)); bg(c, "chandni", p_chandni, 30 * u)
    x = 220 + (600 - 220) * ss((t - .2) / (D * .7)); m = ss((t - D * .35) / (D * .3))
    kw = dict(mood="n", head=-4)
    if m < 1: fade(c, 1 - m, lambda: walk(c, "indra", 220, 600, t, .2, .2 + D * .7, 1.0, 1, G, **kw))
    gw = lambda: walk(c, "gautam", 220, 600, t, .2, .2 + D * .7, 1.0, 1, G, **kw)
    if m > 0: fade(c, m, lambda: (gw(), ghost(c, gw, (190, 210, 255), .3 * (1 - m) + .12)))
    if 0 < m < 1: glow(c, x, G - 420, 300, (200, 210, 255), .4 * sin(pi * m))
    vig(c)
def s_shrap(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.4, .8)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.22 + .08 * u; cam(c, z, 560, hy(z, G - 860, 440)); bg(c, "shrap", p_shrap, -30 * u)
    k = ss((t - .2) / .5)
    glow(c, 330, G - 420, 420, (255, 160, 60), .3 + .1 * sin(T * 4))
    P_(c, "gautam", "stand", 330, T, 1.04, 1, G, talk=tk.get("GT", 0), mood="angry", weapon=False, a1u=50, a1f=110, a2u=10 + 150 * k, a2f=40 + 110 * k, head=-6 + 2 * sin(T * 1.6))
    cw = ss((t - D * .45) / .4)
    P_(c, "indra", "kneel" if cw > .5 else "stand", 900, T, .92, -1, G, mood="sad", weapon=False, head=8 + 16 * cw + 3 * sin(T * 1.3), a1u=30 + 40 * cw, a1f=80 + 60 * cw)
    vig(c)
def s_haar(c, t, D, tk, T):
    u = ss(t / D); z = 1.3 - .12 * u; cam(c, z, 520, hy(z, G - 880, 470) - 60 * u); bg(c, "swarg", p_swarg, -50 * u)
    fire(c, 790, G - 10, .95, T)
    up = ss((t - D * .5) / .6)
    P_(c, "indra", "kneel" if t < D * .45 else ("namaste" if up < .6 else "hero"), 380, T, 1.04, 1, G, mood="sad" if t < D * .45 else "happy", weapon=up > .6, head=14 - 22 * up + 2 * sin(T * 1.3))
    sparks(c, T, 12, 790, G - 200, .7); vig(c)
def s_end(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.4, .5)], amp=8); c.translate(sx, sy)
    u = ss(t / D); z = 1.2 + .1 * u; cam(c, z, 560, hy(z, G - 900, 380)); bg(c, "narmada", p_narmada, -30 * u)
    linga(c, 330, G - 10, 1.0, T)
    k = ss((t - .3) / .6)
    P_(c, "ravan", "namaste" if k > .5 else "stand", 790, T, .98, -1, G, mood="n", weapon=k < .5, head=10 * k + 2 * sin(T * 1.2))
    petals(c, T, 20, 4003); vig(c)

N, BR, MG, GT = (S, "+2%", "+0Hz"), (M, "-12%", "-12Hz"), (M, "+8%", "-14Hz"), (M, "+2%", "-18Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+4Hz"), "सोचो, देवताओं के राजा इंद्र, एक राक्षस से क्यों हार गए?", "Socho, devtaon ke raja *Indra*, ek rakshas se *kyon* haar gaye?", pad=.15),
 L("lanka", "N", (S, "+8%", "+0Hz"), "इंद्र लंका में बंदी थे, तभी ब्रह्मा जी खुद आकाश से उतरे।", "Indra Lanka mein *bandi* the, tabhi *Brahma ji* khud aakash se utre.", pad=.15),
 L("brahma", "BR", BR, "रावण, तुम्हारा वीर बेटा अब इंद्रजीत कहलाएगा। इंद्र को छोड़ दो!", "Ravan, tumhara *veer* beta ab *Indrajit* kehlaayega. Indra ko chhod do!", pad=.15),
 L("amar", "MG", (M, "+4%", "-16Hz"), "इंद्र को तभी छोड़ूँगा, जब आप मुझे अमर कर दें!", "Indra ko tabhi chhodunga, jab aap mujhe *amar* kar dein!", pad=.15),
 L("vardaan", "N", (S, "+6%", "-2Hz"), "अमरता नहीं मिली, पर वर मिला: अग्नि-यज्ञ करके लड़े, तो मेघनाद को कोई न मार सके!", "Amarta nahi mili, par var mila: *agni-yagya* karke lade, to Meghnad ko koi *na maar sake!*", pad=.2),
 L("udaas", "N", (S, "-6%", "-2Hz"), "इंद्र छूटे, पर उदास थे। ब्रह्मा ने पूछा, क्या तुमने कोई पाप किया था?", "Indra chhoote, par *udaas* the. Brahma ne poocha, kya tumne koi *paap* kiya tha?", pad=.2),
 L("chhal", "BR", (M, "-10%", "-13Hz"), "तुमने गौतम ऋषि का रूप धरकर, उनकी पत्नी अहल्या से छल किया था!", "Tumne *Gautam rishi* ka roop dharkar, unki patni *Ahalya* se chhal kiya tha!", pad=.2, pre=.5),
 L("shrap", "GT", GT, "इंद्र, तुम युद्ध में शत्रु के बंदी बनोगे, और तुम्हारा राज स्थिर नहीं रहेगा!", "Indra, tum yuddh mein *shatru ke bandi* banoge, aur tumhara raaj *sthir* nahi rahega!", pad=.2),
 L("haar", "N", (S, "-4%", "+0Hz"), "इसी श्राप से इंद्र हारे! फिर उन्होंने विष्णु का यज्ञ किया, और स्वर्ग लौटे।", "Isi *shrap* se Indra haare! Phir unhone *Vishnu* ka yagya kiya, aur swarg laute.", pad=.25, pre=.4),
 L("end", "N", (S, "+6%", "+0Hz"), "अगले भाग में: लड़ने निकला रावण, नर्मदा किनारे शिव-पूजा करने बैठ गया!", "Agle bhaag mein: *ladne* nikla Ravan, Narmada kinare *Shiv-pooja* karne baith gaya!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, lanka=2, brahma=1, amar=2, vardaan=2, udaas=0, chhal=1, shrap=3, haar=1, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.4, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [220, 247, 262, 294, 330, 349, 392]; r = random.Random(40)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .8 if k % 8 == 0 else .55)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 400 * x) * np.exp(-x * 50), .3)
            if k % (4 if h else 6) == 0: f = r.choice(sc) / (2 if h == 3 else 1); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    chime = lambda t, g=.25: (au.add(f, t, au.bell(784, 2.0), g), au.add(f, t + .15, au.bell(1046, 1.8), g * .7))
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .2, boom(1.2), .5); au.add(f, s + 1.5, boom(.8), .35)
        if n == "lanka": chime(s + .3, .2)
        if n == "brahma": au.add(f, s + .2, au.bell(660, 2.5), .22)
        if n == "amar": au.add(f, s + D * .55, thump(), .5)
        if n == "vardaan": au.add(f, s + D * .5, boom(1.0), .4); wh(s + D * .5, .2, .8)
        if n == "udaas": chime(s + .4, .12)
        if n == "chhal": wh(s + D * .35, .2, 1.2); chime(s + D * .5, .14)
        if n == "shrap": au.add(f, s + .4, boom(1.4), .55); au.add(f, s + D * .5, thump(), .4)
        if n == "haar": chime(s + D * .5, .22)
        if n == "end": au.add(f, s + .4, au.bell(523, 2.5), .25); chime(s + 1.4, .18)
if __name__ == "__main__": run("bhaag040", LINES, SH, ("RAMAYAN  |  BHAAG 40", "GAUTAM KA SHRAP"), mus, fx)
