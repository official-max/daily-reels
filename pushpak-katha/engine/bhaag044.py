"""Ramayan bhaag 44 (Uttar kaand, sarg 33): the gods tell Pulastya that Ravan is bound. Moved by love for his
offspring, Pulastya enters the path of the wind and, swift as thought, reaches Mahishmati; he walks into the city on
foot, shining like the sun, and the people run to tell Arjun. Arjun, palms joined, goes to meet him, the purohit
before him with arghya and madhuparka. Arjun: "Seeing you, Mahishmati has become Amaravati ... here are my kingdom,
my sons and my consorts; what are your commands?". Pulastya: "You conquered Dashagriva, my grandson, before whom the
ocean and the wind stand still in fear ... at my request, release Dashanan!". Arjun, without a word, cheerfully
releases him, honours him with jewels, garlands and raiment and makes friendship with him before the fire. Ravan,
embraced by Pulastya, departs ashamed of his defeat; Pulastya returns to Brahmaloka. (Next, sarg 34: Vali.)
Script: scripts/044.md. Ravan, Sahasrabahu, Pulastya from cast/ramayan.json (unchanged); Vali added for the teaser.
Purohit and citizens are one-time people. 60 fps.
    python engine/bhaag044.py preview   -> out/preview_bhaag044.jpg
    python engine/bhaag044.py           -> out/sample_bhaag044.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, stars
import factory as fa
from front import front, turn
from bhaag001 import petals
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag042 import bhuja, P_
from bhaag043 import bands, bound_ravan, arjun_front, fan_at
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast (approved designs, unchanged) + one-time people
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Sahasrabahu", "Pulastya", "Vali"): rig.CAST[n.lower()] = fa.make(BY[n])
sp = fa.auto("rishi", 4401, CASTF, "purohit44"); sp.update(weapon="none", crown="none"); rig.CAST["purohit44"] = fa.make(sp)
for i in range(4):
    sp = fa.auto("sainik", 4411 + i, CASTF, f"nagarik44_{i}"); sp.update(weapon="none", crown="turban", top="uttariya"); rig.CAST[f"nagarik44_{i}"] = fa.make(sp)

# ---------------- places, painted once (all new)
def p_bandi(c):
    """Arjun's palace hall in Mahishmati at night: lamps, dark blue pillars, the captive's corner."""
    r = random.Random(4401); wgrad(c, [(0, (16, 14, 40)), (.5, (50, 40, 90)), (.75, (120, 70, 80)), (1, (60, 40, 50))], -320, H + 320)
    for x in (-160, 200, 880, 1240):
        shape(c, poly([(x - 60, 1400), (x - 60, 420), (x + 60, 420), (x + 60, 1400)]), (60, 60, 120), 6)
        shape(c, poly([(x - 84, 420), (x - 84, 370), (x + 84, 370), (x + 84, 420)]), (220, 170, 70), 5)
    for x in (380, 700):
        c.drawLine(x, 300, x, 560, line((180, 140, 60), 5)); glow(c, x, 600, 160, (255, 190, 90), .5)
        shape(c, oval(x, 600, 30, 20), (230, 170, 60), 4); c.drawCircle(x, 580, 10, fill((255, 230, 140)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((90, 70, 80)))
    for y in (1500, 1660, 1840): c.drawLine(-320, y, W + 320, y, line((70, 50, 60), 4, .7))
def p_aakash(c):
    """High in the sky at dawn: the path of the wind, the Narmada a silver line far below."""
    r = random.Random(4402); wgrad(c, [(0, (40, 70, 150)), (.45, (230, 170, 140)), (.6, (250, 210, 160)), (1, (120, 140, 170))], -320, H + 320)
    cloudbank(c, r, 10, 300, 900, (255, 236, 220), .7, 1.0, 1.8)
    c.drawPath(smooth([(-320, 1500), (200, 1440), (600, 1520), (1000, 1450), (1400, 1500)], False), line((230, 240, 255), 18, .8))
    for x in range(-260, 1360, 120): h = r.uniform(30, 90); c.drawRect(R(x, 1440 - h, x + 70, 1440), fill((200, 190, 200), .6))
    cloudbank(c, r, 10, 1500, 2200, (255, 255, 255), .9, 1.0, 2.0)
def p_gali(c):
    """A Mahishmati street in bright morning sun: white houses, orange awnings, Haihay banners."""
    r = random.Random(4403); wgrad(c, [(0, (100, 160, 230)), (.6, (240, 226, 200)), (1, (210, 180, 150))], -320, H + 320)
    for i, x in enumerate(range(-300, 1400, 260)):
        h = 560 + 80 * (i % 3); shape(c, poly([(x, 1400), (x, 1400 - h), (x + 230, 1400 - h), (x + 230, 1400)]), (248, 240, 226), 6)
        shape(c, poly([(x - 20, 1400 - h + 160), (x + 250, 1400 - h + 160), (x + 220, 1400 - h + 230), (x + 10, 1400 - h + 230)]), (240, 130, 40) if i % 2 else (40, 110, 160), 5)
        for k in range(2): c.drawRect(R(x + 50 + k * 90, 1400 - h + 290, x + 100 + k * 90, 1400 - h + 380), fill((90, 60, 70)))
        c.drawLine(x + 115, 1400 - h, x + 115, 1400 - h - 160, line((120, 80, 40), 6)); c.drawPath(poly([(x + 115, 1400 - h - 160), (x + 215, 1400 - h - 135), (x + 115, 1400 - h - 110)]), fill((250, 120, 24)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((226, 204, 170)))
    for i in range(24): c.drawCircle(r.uniform(-300, 1380), r.uniform(1440, 2200), r.uniform(6, 12), fill(r.choice([(250, 120, 40), (250, 220, 70)]), .7))
def p_dwaar(c):
    """The palace courtyard: a golden gate, a toran of mango leaves, a red carpet towards the camera."""
    r = random.Random(4404); wgrad(c, [(0, (250, 190, 120)), (.55, (255, 236, 200)), (1, (200, 150, 110))], -320, H + 320)
    shape(c, poly([(60, 1400), (60, 540), (1020, 540), (1020, 1400)]), (250, 234, 200), 7)
    shape(c, smooth([(240, 1400), (240, 860), (340, 720), (540, 650), (740, 720), (840, 860), (840, 1400)]), (230, 170, 70), 7)
    shape(c, smooth([(300, 1400), (300, 880), (380, 770), (540, 720), (700, 770), (780, 880), (780, 1400)]), (110, 64, 44), 5)
    for x in (440, 540, 640): c.drawLine(x, 760 if x == 540 else 800, x, 1400, line((80, 44, 30), 6))
    for y in (950, 1150): c.drawLine(300, y, 780, y, line((200, 150, 60), 8))
    for i in range(16): x = 80 + i * 60; c.drawPath(smooth([(x, 548), (x + 30, 596), (x + 60, 548)], False), line((60, 150, 60), 14))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((236, 210, 170)))
    c.drawPath(poly([(400, 1400), (680, 1400), (900, H + 320), (180, H + 320)]), fill((190, 40, 50)))
def p_agni(c):
    """The fire altar at dusk: the friendship is sworn before the fire."""
    r = random.Random(4405); wgrad(c, [(0, (60, 30, 60)), (.5, (170, 80, 70)), (.7, (240, 150, 80)), (1, (90, 50, 40))], -320, H + 320)
    for x in (-120, 1200): shape(c, poly([(x - 70, 1400), (x - 70, 500), (x + 70, 500), (x + 70, 1400)]), (120, 60, 60), 6)
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((140, 90, 70)))
    shape(c, poly([(470, 1440), (490, 1330), (690, 1330), (710, 1440)]), (180, 120, 80), 6)
    for k in range(3): c.drawLine(490, 1350 + k * 30, 690, 1350 + k * 30, line((130, 80, 60), 4))
def p_brahma(c):
    """The farewell: open sky at sunset, a soft golden road of light going up."""
    r = random.Random(4406); wgrad(c, [(0, (80, 70, 160)), (.45, (240, 170, 160)), (.65, (255, 210, 150)), (1, (150, 110, 90))], -320, H + 320)
    cloudbank(c, r, 12, 100, 700, (255, 240, 230), .75, 1.0, 1.8)
    c.drawPath(poly([(-320, 1300), (200, 1220), (600, 1290), (1000, 1210), (1400, 1280), (1400, 1410), (-320, 1410)]), fill((130, 90, 100)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((196, 160, 130)))
def p_saagar(c):
    """Teaser: the southern ocean at sunrise, big waves, a rocky shore."""
    r = random.Random(4407); wgrad(c, [(0, (30, 60, 130)), (.45, (250, 160, 90)), (.55, (255, 210, 130)), (1, (40, 80, 120))], -320, H + 320)
    c.drawCircle(540, 1000, 150, fill((255, 236, 170), .9))
    c.drawRect(R(-320, 1040, W + 320, 1400), fill((40, 90, 150)))
    for i in range(18): y = 1060 + i * 18; x = r.uniform(-300, 1200); c.drawLine(x, y, x + r.uniform(140, 320), y, line((255, 230, 180), 4, .5))
    c.drawPath(smooth([(-320, 1400), (300, 1370), (800, 1390), (1400, 1360), (1400, H + 320), (-320, H + 320)]), fill((110, 90, 90)))
    for i in range(8): x = r.uniform(-300, 1300); shape(c, oval(x, r.uniform(1500, 2100), r.uniform(60, 120), r.uniform(30, 60)), (90, 76, 80), 5)

# ---------------- things
G = GY + 40
def thali(c, x, y, s=1.):
    """The arghya plate: a golden plate with a small water pot and flowers."""
    shape(c, oval(x, y, 74 * s, 18 * s), (250, 200, 70), 5)
    shape(c, smooth([(x - 26 * s, y - 8 * s), (x - 34 * s, y - 50 * s), (x - 14 * s, y - 72 * s), (x + 14 * s, y - 72 * s), (x + 34 * s, y - 50 * s), (x + 26 * s, y - 8 * s)]), (230, 150, 50), 4)
    for k in range(5): c.drawCircle(x - 50 * s + k * 25 * s, y - 10 * s, 9 * s, fill((240, 70, 60) if k % 2 else (255, 190, 40)))
def flame(c, x, y, T, s=1.):
    """Sacred fire on the altar."""
    for k, (rgb, w) in enumerate((((230, 70, 30), 1.), ((255, 160, 40), .72), ((255, 236, 140), .42))):
        h = (220 + 30 * sin(T * 7 + k)) * w * s; b = 90 * w * s
        c.drawPath(smooth([(x - b, y), (x - b * .7, y - h * .4), (x + 10 * sin(T * 5 + k) * s, y - h), (x + b * .7, y - h * .4), (x + b, y)]), fill(rgb, .95))
def winds(c, T, n=12, a=.45, rgb=(150, 180, 230)):
    for i in range(n):
        q = (T * 1.3 + i * .083) % 1; yy = 380 + i * 120; xx = 1400 - 2100 * q
        c.drawLine(xx, yy, xx + 320, yy, line(rgb, 10, a * sin(pi * q)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Ravan, captive, struggles in the golden arms of Arjun at night in the palace; Arjun stands over him."""
    u = ss(t / D); z = 1.18 + .1 * u; cam(c, z, 520, hy(z, G - 760, 1060)); bg(c, "bandi", p_bandi, -30 * u)
    s1 = 1.12; ax = 800
    arjun_front(c, ax, G + 20, s1, T, arms="rest", spread=1.0 + .06 * sin(T * 2), mood="angry")
    bound_ravan(c, 330, G + 60, 1.0, T, 4.2, (ax - 60 * s1, G - 450 * s1), mood="angry", struggle=1.2)
    vig(c)
def s_khabar(c, t, D, tk, T):
    """Pulastya, Ravan's grandfather, flies along the path of the wind, swift as thought."""
    u = ss(t / D); z = 1.2 + .1 * u; cam(c, z, 540, hy(z, G - 900, 600)); bg(c, "aakash", p_aakash, -120 * u, 30 * u)
    winds(c, T)
    k = ss(t / 1.4); x = 920 - 380 * k; y = G + 20 + 16 * sin(T * 1.4) - 120 * (1 - k)
    glow(c, x, y - 430, 420, (255, 240, 190), .45)
    c.save(); c.rotate(-8 * (1 - k) + 2 * sin(T * 1.2), x, y)
    front(c, "pulastya", x, y, 1.18, T, sit=0, arms=("rest", "abhay", ss((t - 1.4) / .6)), mood="n", shadow=False); c.restore()
    r = random.Random(4460)
    for i in range(6):
        cx = (r.uniform(0, 1800) - T * 260) % 1800 - 360; cy = G + 50 + r.uniform(0, 160)
        for q in range(-2, 3): c.drawCircle(cx + q * 70, cy - (2 - abs(q)) * 22, 80, fill((255, 255, 255), .85))
    vig(c)
def s_pravesh(c, t, D, tk, T):
    """He walks into Mahishmati on foot, shining like the sun; the citizens stare, bow and run to tell the king."""
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 560 - 40 * u, hy(z, G - 980, 520)); bg(c, "gali", p_gali, 40 * u)
    for i, (x, d) in enumerate(((850, -1), (980, -1))):
        if i == 1 and t > 1.8: walk(c, f"nagarik44_{i}", x, x + 600, t, 1.8, 3.4, .84, 1, G - 70, A=80, mood="happy")
        else: P_(c, f"nagarik44_{i}", "namaste" if i == 0 else "point", x, T, .84, d, G - 70, mood="happy", head=4 * sin(T * 2 + i), a1u=60 + 30 * sin(T * 2 + i) if i else 130)
    x = 200 + 380 * ss(t / max(1., D - .6))
    glow(c, x, G - 500, 380, (255, 236, 170), .5)
    walk(c, "pulastya", 200, 580, t, 0, D - .6, 1.14, 1, G, A=50, mood="n", head=-2)
    vig(c)
def s_swagat(c, t, D, tk, T):
    """Arjun, palms joined, comes out of the gate; the purohit walks before him with the arghya plate."""
    u = ss(t / D); z = 1.06 + .06 * u; cam(c, z, 580, hy(z, G - 1000, 520)); bg(c, "dwaar", p_dwaar, -30 * u)
    walk(c, "purohit44", 800, 570, t, 0, D * .6, 1.0, -1, G + 30, A=50, n="namaste", mood="happy", a1u=95, a1f=120)
    xp = 800 - 230 * ss(t / (D * .6))
    thali(c, xp - 74, G + 30 - 440 + 4 * sin(T * 6), 1.0)
    ax = 1000 - 170 * ss(t / (D * .7))
    fan_at(c, "sahasrabahu", pose("namaste", x=ax), 1.12, -1, T, 7, .7, .6)
    P_(c, "sahasrabahu", "namaste", ax, T, 1.12, -1, G, mood="happy", head=6)
    walk(c, "pulastya", -60, 230, t, 0, 1.4, 1.06, 1, G + 10, A=50, mood="n")
    vig(c)
def s_arjun(c, t, D, tk, T):
    """Close on Arjun bowing before Pulastya and offering everything he has."""
    u = ss(t / D); z = 1.06 + .06 * u; cam(c, z, 620, hy(z, G - 1020, 620)); bg(c, "dwaar", p_dwaar, 40 * u)
    P_(c, "pulastya", "stand", 220, T, 1.1, 1, G, mood="happy", head=-4 + 2 * sin(T * 1.3), a1u=40, a1f=80)
    fan_at(c, "sahasrabahu", pose("talk", x=930), 1.14, -1, T, 7, .7, .6)
    P_(c, "sahasrabahu", "talk", 930, T, 1.14, -1, G, talk=tk.get("AR", 0), mood="happy", a1u=60, a1f=110, head=8)
    petals(c, T, 26, 4441); vig(c)
def s_pulastya(c, t, D, tk, T):
    """Close on Pulastya: you conquered my grandson, before whom the ocean and the wind stood still."""
    u = ss(t / D); z = 1.06 + .06 * u; cam(c, z, 500, hy(z, G - 1020, 620)); bg(c, "dwaar", p_dwaar, -40 * u)
    fan_at(c, "sahasrabahu", pose("namaste", x=900), 1.14, -1, T, 7, .7, .6)
    P_(c, "sahasrabahu", "namaste", 900, T, 1.14, -1, G, mood="n", head=10 + 3 * sin(T * 1.1))
    P_(c, "pulastya", "talk", 200, T, 1.12, 1, G, talk=tk.get("PU", 0), mood="n", a1u=60, a1f=110, head=-4)
    vig(c)
def s_vinti(c, t, D, tk, T):
    """'Now release him': Pulastya raises his hand in blessing, facing us; the captive Ravan looks up behind."""
    u = ss(t / D); z = 1.3 + .1 * u; cam(c, z, 560, hy(z, G - 900, 620)); bg(c, "bandi", p_bandi, 30 * u)
    bound_ravan(c, 860, G - 20, .82, T, 4.2, (1080, G - 400), mood="sad", struggle=.3)
    glow(c, 430, G - 520, 360, (255, 240, 200), .35 + .1 * sin(T * 2))
    front(c, "pulastya", 430, G + 40, 1.18, T, sit=0, arms=("talk", "abhay", ss((t - .8) / .5)), talk=tk.get("PU", 0), mood="n")
    vig(c)
def s_mukt(c, t, D, tk, T):
    """Arjun, without a word, opens his arms: Ravan is free. Then the two swear friendship before the fire."""
    cut = D * .55
    if t < cut:
        u = ss(t / cut); z = 1.2 + .06 * u; cam(c, z, 540, hy(z, G - 900, 620)); bg(c, "bandi", p_bandi, -20 * u)
        s1 = 1.12; ax = 800; k = 4.2 * (1 - ss((t - .5) / 1.6))
        arjun_front(c, ax, G + 20, s1, T, arms=("rest", "abhay", ss((t - .4) / .6)), spread=1.0 + .1 * ss((t - .5) / 1.2), mood="happy")
        if k > .02: bound_ravan(c, 300, G + 60, 1.0, T, k, (ax - 60 * s1, G - 450 * s1), mood="sad", struggle=.2)
        else: front(c, "ravan", 300, G + 60, 1.0, T, sit=0, arms=("rest", "namaste", ss((t - 2.2) / .5)), mood="happy")
        if 0 < k < 4.2: petals(c, T, 20, 4451)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = .96 + .05 * u; cam(c, z, 580, hy(z, G - 980, 560)); bg(c, "agni", p_agni, 30 * u)
        glow(c, 590, G - 160, 300, (255, 180, 80), .45 + .1 * sin(T * 5))
        flame(c, 590, G - 70, T, .9)
        P_(c, "ravan", "namaste", 250, T, 1.0, 1, G + 40, mood="n", head=6 + 2 * sin(T * 1.5))
        fan_at(c, "sahasrabahu", pose("namaste", x=930), 1.08, -1, T, 7, .8, .6)
        P_(c, "sahasrabahu", "namaste", 930, T, 1.08, -1, G + 40, mood="happy")
    vig(c)
def s_laaj(c, t, D, tk, T):
    """Ashamed of his defeat, Ravan walks away head down; Pulastya rises back to Brahmaloka in the light."""
    u = ss(t / D); z = 1.14 + .06 * u; cam(c, z, 540, hy(z, G - 980, 520)); bg(c, "brahma", p_brahma, -30 * u)
    walk(c, "ravan", 560, -420, t, .4, D * .75, 1.08, -1, G + 30, A=55, mood="sad", head=24)
    k = ss((t - D * .45) / (D * .55)); py = G - 40 - 700 * k
    if k < 1:
        glow(c, 820, py - 430, 380 * (1 + .3 * k), (255, 244, 210), .5)
        c.saveLayerAlpha(None, int(255 * (1 - .8 * k)))
        front(c, "pulastya", 820, py, 1.04, T, sit=0, arms="abhay", mood="happy", shadow=k < .05); c.restore()
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: by the southern ocean stands the mighty vanar king Vali."""
    u = ss(t / D); z = 1.2 + .1 * u; cam(c, z, 540, hy(z, G - 900, 600)); bg(c, "saagar", p_saagar, -40 * u)
    glow(c, 540, G - 500, 420, (255, 230, 160), .4)
    front(c, "vali", 540, G + 20, 1.2, T, sit=0, arms=("rest", "abhay", ss((t - .8) / .6)), mood="angry")
    for i in range(8):   # spray of the waves behind
        q = (T * .7 + i * .125) % 1; c.drawCircle(80 + i * 130, 1380 - 120 * sin(pi * q), 14 + 10 * q, fill((240, 250, 255), .6 * (1 - q)))
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+6Hz"), "सोचो, जिस रावण को अर्जुन ने हज़ार भुजाओं में जकड़ा, उसे ख़ुद क्यों छोड़ेगा?", "Socho, jis *Ravan* ko Arjun ne *hazaar bhujaon* mein jakda, use khud *kyon* chhodega?", pad=.15),
 L("khabar", "N", (S, "+12%", "+0Hz"), "देवताओं से ख़बर मिली, तो रावण के दादा, ऋषि पुलस्त्य, हवा के रास्ते उड़ चले!", "Devtaon se khabar mili, to Ravan ke dada, rishi *Pulastya*, *hawa ke raaste* ud chale!", pad=.15),
 L("pravesh", "N", (S, "-2%", "+0Hz"), "मन की गति से वे माहिष्मती पहुँचे, और सूरज जैसे चमकते, पैदल नगर में चले।", "Man ki gati se woh *Mahishmati* pahunche, aur *sooraj* jaise chamakte, paidal nagar mein chale.", pad=.15),
 L("swagat", "N", (S, "+6%", "+2Hz"), "राजा अर्जुन हाथ जोड़कर स्वागत को आए, आगे पुरोहित अर्घ्य लिए।", "Raja *Arjun* haath jodkar swagat ko aaye, aage purohit *arghya* liye.", pad=.15),
 L("arjun", "AR", (M, "+6%", "-4Hz"), "आपके दर्शन से माहिष्मती अमरावती बन गई! सब आपका है, आज्ञा दीजिए!", "Aapke darshan se Mahishmati *Amaravati* ban gayi! Sab aapka hai, *aagya* dijiye!", pad=.2),
 L("pulastya", "PU", (M, "-6%", "-16Hz"), "राजा, तुमने मेरे पोते दशानन को जीता, जिससे समुद्र और हवा भी डरते थे।", "Raja, tumne mere *pote* Dashanan ko jeeta, jisse *samudra* aur *hawa* bhi darte the.", pad=.2),
 L("vinti", "PU", (M, "-10%", "-16Hz"), "अब मेरे कहने पर, उसे छोड़ दो।", "Ab mere kehne par, use *chhod do*.", pad=.25, pre=.4),
 L("mukt", "N", (S, "-4%", "+2Hz"), "अर्जुन ने एक शब्द न कहा, ख़ुशी से रावण को छोड़ा, और अग्नि के सामने उससे मित्रता कर ली!", "Arjun ne *ek shabd* na kaha, *khushi se* Ravan ko chhoda, aur *agni* ke saamne usse *mitrata* kar li!", pad=.2, pre=.3),
 L("laaj", "N", (S, "-8%", "-2Hz"), "पर हार की शर्म लिए रावण लौट गया, और पुलस्त्य ब्रह्मलोक चले गए।", "Par haar ki *sharm* liye Ravan laut gaya, aur Pulastya *Brahmalok* chale gaye.", pad=.25),
 L("end", "N", (S, "+8%", "+2Hz"), "अगले भाग में: समुद्र किनारे, रावण का सामना वानर-राज वाली से!", "Agle bhaag mein: samudra kinare, Ravan ka saamna vanar-raja *Vali* se!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, khabar=2, pravesh=1, swagat=1, arjun=1, pulastya=2, vinti=2, mukt=1, laaj=0, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .2), (110, .14), (146.8, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [294, 330, 370, 440, 494, 587]; r = random.Random(44)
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
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .1, boom(.8), .5)
        if n == "khabar": wh(s + .1, .4, 1.6); wh(s + 1.8, .3, 1.4)
        if n == "pravesh": au.add(f, s + .3, au.bell(660, 2.0), .25)
        if n == "swagat": au.add(f, s + .2, au.bell(523, 2.0), .22); au.add(f, s + 1.4, au.bell(784, 2.0), .18)
        if n == "vinti": au.add(f, s + .2, au.bell(440, 2.6), .25)
        if n == "mukt": au.add(f, s + .6, au.bell(880, 2.4), .3); wh(s + .5, .3, 1.2); au.add(f, s + D * .55, boom(.6), .35)
        if n == "laaj": au.add(f, s + D * .45, au.bell(988, 2.6), .22)
        if n == "end": au.add(f, s + .3, boom(.9), .5); wh(s + .2, .3, 1.4)
if __name__ == "__main__": run("bhaag044", LINES, SH, ("RAMAYAN  |  BHAAG 44", "PULASTYA KI VINTI"), mus, fx)
