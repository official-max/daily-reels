"""Ramayan bhaag 24 (Uttar kaand, sarg 22): Ravan and Yama fight. Yama hears the uproar, knows his army is destroyed
and, angry, orders his charioteer to bring the chariot. Mrityu stands beside him with lance and mallet, Kala is his rod;
blood-red horses bring him to the field in an instant. Ravana's ministers flee, Ravana stands firm. The fight lasts
seven days, neither side retreats; Devas, Rishis and Prajapati come to watch; Ravana's arrows strike Mrityu, the
charioteer and Yama. A fire of wrath with smoke and wind bursts from Yama. Mrityu asks leave to kill Ravana with one
glance; Yama says "Calm thyself, I shall slay him" and raises the Rod of Death. Brahma appears: I gave him a boon, do
not make my word false; the Rod would destroy all beings, turn it aside. Yama restrains the Rod, says he will make
himself invisible, and vanishes with chariot and horses. Ravana proclaims his victory and leaves on Pushpaka.
Script: scripts/024.md. Ravan, Yam, Brahma from cast/ramayan.json; Mrityu, the ministers and Varun's sons made here. 60 fps.
    python engine/bhaag024.py preview   -> out/preview_bhaag024.jpg
    python engine/bhaag024.py           -> out/sample_bhaag024.mp4
"""
import lab, rig
from math import radians, degrees
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, vig, clouds, embers, thump, boom, clang, GY
import factory as fa
from bhaag001 import petals, throne, seated, sit_ground
from bhaag003 import pushpak, sparkle, lotus_seat
from bhaag006 import wgrad, cloudbank
from bhaag007 import rath, baan
from bhaag008 import ghoda
from front import front, turn
import bhaag023                       # Ravan, Yam, Brahma, ravanbow registered; Yam's hall
from bhaag023 import p_yamsabha, agni, flash, deck
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB
def fy(z, g=GY + 10): return g - 470 / z      # camera centre that keeps the feet just above the captions
def fade(c, a, draw): c.saveLayerAlpha(None, int(255 * max(0., min(1., a)))); draw(); c.restore()

# ---------------- cast: main ones come from the design file (via bhaag023); Mrityu, ministers, Varun's sons made here
CASTF = fa.load()
MRITYU = dict(kind="human", name="Mrityu", age="adult", build="strong", skin=[128, 122, 118], hair="jata", hair_rgb=[236, 234, 228], beard="short",
              crown="none", tilak="tripund", eyes="fierce", top="kavach", lower="dhoti", cloth=[22, 20, 26], edge=[200, 204, 216], jewel=[200, 204, 216], weapon="gada", size=1.06)
rig.CAST["mrityu"] = fa.make(MRITYU)
MANTRI = []
for i in range(2):
    k = f"mantri{i}"; sp = fa.auto("rakshas", 2401 + i, CASTF, k); sp.update(weapon="none"); rig.CAST[k] = fa.make(sp); MANTRI.append(k)
VARUNP = []
for i, cl in enumerate(([20, 100, 140], [30, 130, 120])):
    k = f"varunputra{i}"; rig.CAST[k] = fa.make(dict(kind="human", name=k, age="young", build="strong", skin=[90, 160, 190], hair="long", hair_rgb=[20, 30, 50], beard="none", crown="low", tilak="u", eyes="fierce", top="kavach", lower="dhoti", cloth=cl, edge=[240, 240, 250], jewel=[240, 240, 250], weapon="trishul" if i else "khadga"))
    VARUNP.append(k)
rig.CAST["yamnd"] = fa.make(dict(next(s for s in CASTF if s["name"] == "Yam"), weapon="none"))

# ---------------- places, painted once
def p_raakh(c):
    """The battlefield of the seven days: violet-ash sky, a dull red sun-band, an ash plain with black stones."""
    r = random.Random(2401); wgrad(c, [(0, (34, 24, 60)), (.5, (110, 70, 110)), (.6, (200, 110, 90)), (.66, (90, 60, 80)), (1, (50, 40, 50))], -320, H + 320)
    cloudbank(c, r, 9, 200, 850, (80, 60, 100), .5)
    mountains(c, r, 1180, 120, (54, 40, 64), (110, 90, 120))
    c.drawRect(R(-320, 1220, W + 320, H + 320), fill((96, 86, 90)))
    for i in range(18): x = r.uniform(-300, W + 300); y = r.uniform(1240, 1800); shape(c, oval(x, y, r.uniform(20, 50), r.uniform(10, 22)), (50, 44, 50), 3)
def p_devlok(c):
    """Bright sky where the gods watch and Brahma appears: gold clouds over the dark field."""
    r = random.Random(2402); wgrad(c, [(0, (60, 70, 150)), (.4, (240, 190, 140)), (.62, (250, 220, 170)), (.68, (110, 80, 100)), (1, (60, 50, 60))], -320, H + 320)
    glow(c, 540, 700, 700, (255, 240, 190), .6)
    cloudbank(c, r, 10, 250, 900, (255, 236, 200), .6)
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((96, 86, 90)))
def p_samudra(c):
    """Teaser: the ocean of Varun, deep blue waves, a pearl-white city under the water line."""
    r = random.Random(2403); wgrad(c, [(0, (20, 50, 110)), (.45, (90, 160, 210)), (.55, (200, 230, 240)), (.58, (30, 110, 160)), (1, (6, 30, 70))], -320, H + 320)
    for x, h in ((200, 300), (540, 420), (880, 300)):
        shape(c, poly([(x - 90, 1500), (x - 90, 1500 - h), (x, 1500 - h - 140), (x + 90, 1500 - h), (x + 90, 1500)]), (180, 220, 230), 5)
    for j in range(9): y = 1080 + j * 60; c.drawPath(smooth([(-320 + i * 80, y + 14 * sin(i * 1.3 + j)) for i in range(24)], False), line((200, 240, 255), 5, .5))

# ---------------- things
def yamrath(c, x, T, k=1.0, d=1, n="guard", horses=True, mrityu=True, a=1., **kw):
    """Yama's dark chariot with blood-red horses; Yama (and Mrityu behind) standing in it. (x = wheel centre.)"""
    def draw():
        if horses:
            for i in range(2): ghoda(c, x + d * (560 + i * 70) * k, GY + 40 - i * 30 * k, .78 * k, T + i * .13, d, ((150, 34, 34), (120, 24, 30))[i])
        def rider(c):
            if mrityu: stand(c, "mrityu", "guard", x - d * 120 * k, T + .5, .74 * k, d, GY - 150 * k, weapon=True, mood="angry", shadow=False)
            stand(c, "yam", n, x + d * 10 * k, T, .86 * k, d, GY - 140 * k, weapon=True, mood="angry", shadow=False, **kw)
        rath(c, x, GY + 40, k, T, d, rgb=(52, 38, 76), flag=(200, 40, 40), rider=rider)
    if a >= 1: draw()
    else: fade(c, a, draw)
def baans(c, t, T, x0, x1, ys, n=10, seed=1):
    r = random.Random(seed)
    for i in range(n):
        ph = r.uniform(0, 1); w = (t * 1.6 + ph) % 1.; y0 = r.uniform(*ys); y1 = y0 + r.uniform(-80, 120)
        if t * 1.6 + ph > .6: baan(c, x0, y0, x1, y1, w, .95)
def firering(c, T, x, y, R0, a=1.):
    """The fire of Yama's wrath: flames in a ring AROUND him, smoke going up (never on the face)."""
    for i in range(22):
        q = i / 22 * 2 * pi + T * .6; h = (90 + 40 * sin(T * 8 + i * 1.7)) * a; px, py = x + cos(q) * R0, y + sin(q) * R0 * 1.15
        c.save(); c.translate(px, py); c.rotate(degrees(q) + 90)
        c.drawPath(smooth([(-34, 0), (0, -h), (34, 0)]), fill(mix((255, 70, 20), (255, 210, 80), (i % 3) / 2), .85 * a)); c.restore()
    for i in range(6): c.drawCircle(x + 260 * sin(T * .7 + i), y - R0 - 120 - (T * 80 + i * 60) % 300, 110, fill((50, 40, 50), .3 * a))
def wind(c, T, a=1.):
    for i in range(10): y = 500 + i * 120; xx = (T * 900 + i * 260) % 1700 - 300; c.drawLine(xx, y, xx + 260, y - 30, line((230, 210, 220), 5, .35 * a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    e = .7; sx, sy = punchcam(t, [(e, 1.1)], amp=14); c.translate(sx, sy); u = ss(t / D); z = 1.08 + .05 * u
    cam(c, z, 560, fy(z) - 100); bg(c, "raakh", p_raakh, -40 * u)
    k = ss(t / .7); glow(c, 380, 860, 380 + 60 * k, (255, 120, 60), .3 + .3 * k)
    yamrath(c, 320, T, 1.08, 1, "guard", horses=False, mrityu=False, a1u=38 + 162 * k, a1f=112 + 120 * k, hx=-46 * k, lean=9 - 25 * k, head=-6)
    stand(c, "ravanbow", "guard", 830, T, .86, -1, GY + 20, weapon=True, mood="angry", head=-8)
    embers(c, T, 24, (255, 150, 70)); flash(c, t, e, .35, (255, 180, 120)); vig(c)
def s_krodh(c, t, D, tk, T):
    u = ss(t / D); z = 1.3 + .1 * u; cam(c, z, 540, 900); bg(c, "yamsabha", p_yamsabha, 20 * u)
    for x in (180, 900): agni(c, x, 1000, T, .9 + .2 * ss((t - .4) / .6))
    up = ss((t - D * .45) / .9); g0 = sit_ground(.94); y = g0 + (GY + 20 - g0) * up
    if up <= 0: seated(c, "yam", T, 540, .94, arms="knees", mood="angry")
    else: front(c, "yam", 540, y, .94 + .1 * up, T, sit=1 - up, arms=("knees", "rest", up), mood="angry", shadow=False)
    sx, sy = punchcam(t, [(D * .2, .7)], amp=10); c.translate(sx, sy); vig(c)
def s_saarthi(c, t, D, tk, T):
    u = ss(t / D); z = 1.55 + .05 * u; cam(c, z, 600, 860); bg(c, "yamsabha", p_yamsabha, -30 * u)
    agni(c, 960, 1000, T, .9); k = ss((t - .3) / .4)
    stand(c, "yamnd", "point" if k > .5 else "talk", 560, T, 1.0, -1, GY + 20, mood="angry", talk=tk.get("YM", 0), a1u=60 + 30 * k, a1f=110 - 20 * k, head=-6 * k + 4 * sin(T * 1.6))
    vig(c)
def s_rath(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .06 * u; x = 60 + 180 * ss(t / (D * .7))
    cam(c, z, 540, fy(z) - 60); bg(c, "raakh", p_raakh, 60 - 120 * u)
    wind(c, T); yamrath(c, x, T, 1.0, 1, "hero")
    for i in range(8): px = x - 200 - i * 50; c.drawCircle(px, GY + 30 - (i % 3) * 20, 40 + i * 8, fill((150, 130, 130), .35 * (1 - i / 8)))
    vig(c)
def s_bhaage(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 540, fy(z) - 60); bg(c, "raakh", p_raakh, -30 * u)
    for i, m in enumerate(MANTRI):
        q = ss((t - .2 * i) / 1.8); stand(c, m, "run", 230 - 130 * i - 600 * q, T * 3 + i, .8, -1, GY - 20 - 30 * i, weapon=False, mood="sad")
    stand(c, "ravanbow", "hero", 800, T, 1.05, -1, GY + 30, weapon=True, mood="angry", head=-6 + 4 * sin(T * 1.5))
    vig(c)
def s_saatdin(c, t, D, tk, T):
    u = ss(t / D); z = 1.04 + .04 * u; cam(c, z, 540, fy(z) - 60); bg(c, "raakh", p_raakh, 30 * u)
    day = .5 + .5 * cos(t / D * 7 * 2 * pi)
    c.drawPaint(fill((10, 10, 40), .55 * (1 - day)))
    q = (t / D * 7) % 1; c.drawCircle(-100 + 1300 * q, 500 - 260 * sin(q * pi), 70, fill((255, 230, 150) if day > .5 else (230, 236, 250), .9))
    yamrath(c, 160, T, .78, 1, "guard", horses=False)
    stand(c, "ravanbow", "guard", 900, T, .86, -1, GY + 20, weapon=True, mood="angry")
    baans(c, t, T, 420, 760, (700, 900), 6, 2404); baans(c, t + .3, T, 760, 360, (720, 900), 6, 2405)
    days = min(7, int(t / D * 7) + 1)
    for i in range(days): c.drawCircle(400 + i * 46, 360, 14, fill((255, 210, 90), .9))
    vig(c)
def s_baan(c, t, D, tk, T):
    u = ss(t / D); z = 1.22 + .06 * u; cam(c, z, 600, fy(z) - 100); bg(c, "devlok", p_devlok, -30 * u)
    for i, x in enumerate((240, 540, 840)): glow(c, x, 420 + 20 * sin(T + i), 120, (255, 250, 220), .5)
    pull = (t * 1.4) % 1
    stand(c, "ravanbow", "guard", 700, T, 1.0, -1, GY + 30, weapon=True, mood="angry", a1u=88, a1f=90, a2u=80 + 30 * pull, a2f=150 + 30 * pull, head=-4)
    baans(c, t, T, 560, -200, (760, 960), 8, 2406)
    vig(c)
def s_agni(c, t, D, tk, T):
    u = ss(t / D); z = 1.4 + .06 * u; cam(c, z, 540, fy(z) - 140); bg(c, "raakh", p_raakh, 20 * u)
    a = ss(t / .8); firering(c, T, 540, 1060, 300, a); wind(c, T, a)
    stand(c, "yam", "hero", 540, T, 1.1, 1, GY + 30, weapon=True, mood="angry", head=-6)
    sx, sy = punchcam(t, [(.5, 1.)], amp=12); c.translate(sx, sy); embers(c, T, 30, (255, 140, 60)); vig(c)
def s_mrityu(c, t, D, tk, T):
    u = ss(t / D); z = 1.55 + .05 * u; cam(c, z, 520, 860); bg(c, "raakh", p_raakh, -20 * u)
    k = ss((t - .4) / .5)
    stand(c, "mrityu", "talk", 480, T, 1.0, 1, GY + 20, weapon=True, mood="angry", talk=tk.get("MR", 0), a1u=50 + 60 * k, a1f=120 + 40 * k, head=-6 + 4 * sin(T * 1.7))
    embers(c, T, 14, (200, 200, 220)); vig(c)
def s_danda(c, t, D, tk, T):
    e = D * .45; sx, sy = punchcam(t, [(e, 1.2)], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.35 + .06 * u; cam(c, z, 520, 900); bg(c, "raakh", p_raakh, 30 * u)
    k = ss((t - .3) / (e - .3)); glow(c, 580, 800, 360 + 160 * k, (255, 110, 60), .2 + .4 * k)
    stand(c, "yam", "guard", 580, T, 1.0, 1, GY + 20, weapon=True, mood="angry", talk=tk.get("YM", 0), a1u=38 + 162 * k, a1f=112 + 120 * k, hx=-46 * k, lean=9 - 25 * k, head=-4)
    flash(c, t, e, .3, (255, 160, 100)); vig(c)
def s_brahma(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .05 * u; cam(c, z, 560, fy(z) - 110); bg(c, "devlok", p_devlok, -20 * u)
    a = ss(t / .7); yb = 1180 - 40 * a + 10 * sin(T * 1.5)
    glow(c, 760, yb - 400, 520 * a, (255, 236, 170), .55 * a)
    fade(c, a, lambda: (lotus_seat(c, 780, yb, .8, T), stand(c, "brahma", "talk", 780, T, .9, -1, yb - 10, talk=tk.get("BR", 0), weapon=True, a1u=110 + 20 * sin(T * 2), a1f=150, shadow=False)))
    stand(c, "yam", "guard", 350, T, .9, 1, GY + 40, weapon=True, mood="angry", a1u=200 - 60 * ss((t - 1) / 1.2), a1f=232 - 60 * ss((t - 1) / 1.2), head=-4)
    sparkle(c, T, 10, 2407, 500, 1000, 400, 1000); vig(c)
def s_vachan(c, t, D, tk, T):
    u = ss(t / D); z = 1.34 + .06 * u; cam(c, z, 500, 880); bg(c, "devlok", p_devlok, 20 * u)
    yb = 1180 + 10 * sin(T * 1.5); glow(c, 560, 800, 420, (255, 236, 170), .5)
    lotus_seat(c, 560, yb, .9, T)
    stand(c, "brahma", "talk", 560, T, 1.0, -1, yb - 10, talk=tk.get("BR", 0), weapon=True, a1u=80 + 30 * sin(T * 1.8), a1f=120, head=4 * sin(T * 1.3), shadow=False)
    petals(c, T, 14, 2408); vig(c)
def s_roka(c, t, D, tk, T):
    u = ss(t / D); z = 1.4 + .06 * u; cam(c, z, 480, fy(z) - 120); bg(c, "devlok", p_devlok, -20 * u)
    k = ss((t - .3) / 1.0); n = ss((t - D * .5) / .6)
    if n < .5: stand(c, "yam", "guard", 480, T, 1.06, 1, GY + 30, weapon=True, talk=tk.get("YM", 0), a1u=140 - 100 * k, a1f=200 - 90 * k, head=6 * k)
    else: stand(c, "yamnd", "namaste", 480, T, 1.06, 1, GY + 30, talk=tk.get("YM", 0), head=10)
    glow(c, 1000, 760, 300, (255, 236, 170), .4); vig(c)
def s_jeet(c, t, D, tk, T):
    h = D * .45; u = ss(t / D)
    if t < h:
        q = ss(t / h); z = 1.08; cam(c, z, 540, fy(z) - 60); bg(c, "raakh", p_raakh, -30 * q)
        yamrath(c, 220, T, .86, 1, "stand", horses=True, a=1 - q)
        for i in range(10): c.drawCircle(300 + 60 * sin(i * 2.1), 1100 - 60 * i * q, 60, fill((220, 220, 240), .3 * q * (1 - q) * 4))
        stand(c, "ravan", "hero", 860, T, 1.05, -1, GY + 20, weapon=False, mood="angry")
    else:
        q = ss((t - h) / (D - h)); z = 1.12 + .06 * q; cam(c, z, 540, 1000); bg(c, "raakh", p_raakh, 30 * q)
        deck(c, 540, 1500 - 300 * q, .9 - .1 * q, T, "roar" if (t - h) < 1.4 else "point", 0, 1, head=-12)
        sparkle(c, T, 8, 2409, 200, 900, 600, 1200)
    vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.05 + .06 * u; cam(c, z, 540, 1040); bg(c, "samudra", p_samudra, 30 * u)
    for i, (m, x) in enumerate(zip(VARUNP, (680, 900))):
        y = GY + 40 + 20 * sin(T * 1.5 + i); stand(c, m, "guard", x, T + i, .9, -1, y, weapon=True, mood="angry", shadow=False)
    for j in range(3): y = GY + 60 + j * 40; c.drawPath(smooth([(-320 + i * 90, y + 16 * sin(i * 1.2 + T * 2 + j)) for i in range(22)], False), line((230, 250, 255), 8, .6))
    deck(c, 340, 1080 - 30 * sin(T), .58, T, "point", 0, 1)
    vig(c)

N, YM, MR, BR = (S, "+2%", "+0Hz"), (M, "-4%", "-18Hz"), (M, "-6%", "-28Hz"), (M, "-12%", "-12Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "रावण के सामने ख़ुद यमराज! हाथ में काल-दंड! क्या आज रावण का अंत होगा?", "Ravan ke saamne khud *Yamraj!* Haath mein *Kaal-danda!* Kya aaj Ravan ka ant hoga?", pad=.2),
 L("krodh", "N", N, "सेना के नाश का शोर सुना, तो यमराज क्रोध से लाल हो उठे।", "Sena ke *naash* ka shor suna, to Yamraj *krodh* se laal ho uthe.", pad=.2),
 L("saarthi", "YM", YM, "सारथी! मेरा रथ तुरंत वहाँ ले चलो!", "*Saarthi!* Mera *rath* turant wahaan le chalo!", pad=.2),
 L("rath", "N", N, "लाल घोड़ों वाला दिव्य रथ पल भर में रणभूमि पहुँचा। साथ थे मृत्यु, और काल।", "Laal ghodon wala divya *rath* pal bhar mein ranbhoomi pahuncha. Saath the *Mrityu*, aur Kaal.", pad=.2),
 L("bhaage", "N", N, "रावण के मंत्री भाग गए। पर रावण न हिला, न डरा।", "Ravan ke *mantri* bhaag gaye. Par Ravan na hila, na *dara.*", pad=.2),
 L("saatdin", "N", N, "सात दिन तक भयंकर युद्ध चला! बाण बरसे, पर कोई पीछे न हटा।", "*Saat din* tak bhayankar yuddh chala! Baan barse, par koi peeche na *hata.*", pad=.2),
 L("baan", "N", N, "देवता और ऋषि देखते रहे, और रावण ने मृत्यु, सारथी और यम पर बाण बरसाए।", "*Devta* aur rishi dekhte rahe, aur Ravan ne Mrityu, saarthi aur *Yam* par baan barsaaye.", pad=.2),
 L("agni", "N", N, "तब यम के क्रोध की आग, धुएँ और आँधी के साथ भड़क उठी!", "Tab Yam ke krodh ki *aag*, dhuen aur aandhi ke saath *bhadak* uthi!", pad=.2),
 L("mrityu", "MR", MR, "आज्ञा दीजिए प्रभु! मेरी एक दृष्टि से ये राक्षस अभी मिट जाएगा!", "Aagya dijiye prabhu! Meri ek *drishti* se ye rakshas abhi *mit* jaayega!", pad=.2),
 L("danda", "YM", YM, "शांत रहो! इसे मैं स्वयं मारूँगा!", "*Shaant* raho! Ise main *swayam* maaroonga!", pad=.2),
 L("brahma", "BR", BR, "रुको यम! मैंने इसे वर दिया है। मेरा वचन झूठा मत करो!", "*Ruko Yam!* Maine ise *var* diya hai. Mera vachan jhootha mat karo!", pad=.2),
 L("vachan", "BR", BR, "ये काल-दंड चला, तो सारी सृष्टि मिट जाएगी। इसे रोक लो!", "Ye Kaal-danda chala, to saari *srishti* mit jaayegi. Ise *rok* lo!", pad=.2),
 L("roka", "YM", YM, "आप हमारे स्वामी हैं। मैं दंड रोकता हूँ, और अदृश्य होता हूँ।", "Aap hamare *swami* hain. Main danda rokta hoon, aur *adrishya* hota hoon.", pad=.2),
 L("jeet", "N", N, "यम रथ सहित अंतर्धान हो गए। रावण ने अपनी जीत की घोषणा की, और पुष्पक पर चल पड़ा।", "Yam rath sahit *antardhaan* ho gaye. Ravan ne apni *jeet* ki ghoshna ki, aur Pushpak par chal pada.", pad=.3),
 L("end", "N", N, "अगले भाग में: रावण और वरुण के पुत्र!", "Agle bhaag mein: *Ravan aur Varun* ke putra!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, krodh=2, saarthi=2, rath=3, bhaage=1, saatdin=3, baan=2, agni=3, mrityu=2, danda=3, brahma=1, vachan=0, roka=0, jeet=2, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .26), (82, .16), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 233, 277, 330, 349, 440]; r = random.Random(24)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .2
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
        if n == "hook": au.add(f, s + .7, boom(1.2), .6); wh(s + .1, .3, .7)
        if n == "krodh": au.add(f, s + D * .2, boom(.9), .4)
        if n == "rath": wh(s + .1, .4, 2.0); [au.add(f, s + .3 + i * .25, thump(90, .2, 20), .3) for i in range(8)]
        if n == "saatdin": [wh(s + i * .5, .15, .3) for i in range(int(D / .5))]
        if n == "baan": [wh(s + .3 + i * .6, .2, .3) for i in range(int(D / .6))]
        if n == "agni": wh(s + .1, .5, 2.0); au.add(f, s + .5, boom(1.4), .6)
        if n == "danda": au.add(f, s + D * .45, boom(1.4), .7)
        if n == "brahma": chime(s + .2, .3); au.add(f, s + .1, au.sweep(300, 1200, 1.8, 3), .25)
        if n == "roka": au.add(f, s + D * .5, au.bell(523, 2.5), .2)
        if n == "jeet": wh(s + .3, .4, 1.5); au.add(f, s + D * .45, boom(1.2), .5); chime(s + D * .5, .2)
        if n == "end": wh(s + .2, .3, 1.5); chime(s + 1.2, .25)
if __name__ == "__main__": run("bhaag024", LINES, SH, ("RAMAYAN  |  BHAAG 24", "RAVAN AUR YAMRAJ"), mus, fx)
