"""Ramayan bhaag 29 (Uttar kaand, sarg 23d): Ravan and king Mandhata. From Sumeru Ravan goes towards the moon region and
meets the sage Parvata. A shining car full of song passes: Parvata says its rider is a hero who never turned back and gave
his life for his master, now going to heaven. Ravan asks for a king who will give him battle; Parvata: these kings seek
heaven, but Mandhata, lord of the seven islands, will fight you, he is coming. Mandhata, son of Yuvanashva, lord of
Ayodhya, comes in a golden car like Mahendra's; Ravan: give me battle! Mandhata laughs: if your life is not dear to you,
fight. Ravan: Varuna, Kubera and Yama could not harm me, why fear a man? The titans rain arrows; Mandhata's golden-feathered
shafts drive back Prahasta and the others; his mace strikes Ravan's car and Ravan falls senseless. Revived, Ravan fights
back: Raudra against Agneya, Gandharva against Brahma; then Ravan takes up the Pashupata (won from Rudra by penance) and
the three worlds tremble. Pulastya and Galava stop them; the two make peace and go home.
Script: scripts/029.md. Ravan, Prahasta, Pulastya and (added in this part) Mandhata, Parvat, Galav from cast/ramayan.json;
the hero in the car, the singer and the rakshas soldiers are one-time figures. 60 fps.
    python engine/bhaag029.py preview   -> out/preview_bhaag029.jpg
    python engine/bhaag029.py           -> out/sample_bhaag029.mp4
"""
import lab, rig
from math import radians, degrees
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, vig, embers, thump, boom, clang, GY
import factory as fa
from bhaag001 import petals
from front import front, turn
from bhaag003 import pushpak, sparkle
from bhaag006 import wgrad, cloudbank
from bhaag007 import rath, baan
from bhaag008 import ghoda
import bhaag024                       # registers the whole cast file (and ravanbow)
from bhaag023 import deck, flash
from bhaag024 import fade, fy, baans
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast: main ones from the design file (Mandhata, Parvat, Galav added there in this part); one-time ones here
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Mandhata", "Parvat", "Galav", "Pulastya", "Ravan", "Prahasta"): rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["ravanbow"] = fa.make(dict(BY["Ravan"], weapon="bow"))
rig.CAST["mandhatabow"] = fa.make(dict(BY["Mandhata"], weapon="bow"))
FAUJ = []
for i in range(3):
    k = f"fauj29_{i}"; sp = fa.auto("rakshas", 2902 + i, CASTF, k); sp.update(weapon="bow"); rig.CAST[k] = fa.make(sp); FAUJ.append(k)

# ---------------- places, painted once (all new: the night road to the moon, the golden heaven sky, the cloud
# battlefield, the sky of the astras, the calm dawn of the peace, the moon region of the teaser)
def p_chandrapath(c):
    """Night high above the earth: deep blue sky, stars, a pale moon far up on the right, a silver cloud floor."""
    r = random.Random(2911); wgrad(c, [(0, (8, 14, 50)), (.55, (40, 60, 130)), (1, (30, 40, 90))], -320, H + 320)
    for i in range(140): c.drawCircle(r.uniform(-300, W + 300), r.uniform(-300, 1200), r.uniform(1.5, 4), fill((255, 255, 240), r.uniform(.3, .9)))
    glow(c, 880, 330, 220, (220, 235, 255), .5); c.drawCircle(880, 330, 90, fill((240, 244, 255)))
    cloudbank(c, r, 10, 1150, 1450, (120, 140, 200), .6)
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((150, 165, 215)))
    cloudbank(c, r, 12, 1400, 1550, (190, 200, 240), 1.); cloudbank(c, r, 12, 1600, 1900, (160, 175, 225), 1.)
def p_rann(c):
    """The battlefield in the sky: a violet-gold evening, big rolling clouds, a rose-grey cloud ground."""
    r = random.Random(2913); wgrad(c, [(0, (60, 40, 100)), (.45, (200, 110, 120)), (.65, (250, 190, 120)), (1, (120, 70, 90))], -320, H + 320)
    glow(c, 200, 760, 300, (255, 230, 170), .5)
    cloudbank(c, r, 10, 300, 1000, (150, 90, 140), .55)
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((170, 120, 140)))
    cloudbank(c, r, 12, 1390, 1560, (210, 160, 170), 1.); cloudbank(c, r, 12, 1600, 1900, (180, 130, 150), 1.)
def p_astra(c):
    """The sky of the great weapons: storm-dark blue-violet, heavy clouds, a cold light low in the middle."""
    r = random.Random(2914); wgrad(c, [(0, (10, 8, 30)), (.5, (50, 30, 80)), (.7, (90, 60, 110)), (1, (30, 20, 40))], -320, H + 320)
    cloudbank(c, r, 12, 150, 1000, (40, 30, 70), .7)
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((60, 50, 80)))
    cloudbank(c, r, 12, 1390, 1560, (80, 70, 110), 1.); cloudbank(c, r, 12, 1600, 1900, (60, 50, 90), 1.)
def p_shanti(c):
    """The peace: a calm pale dawn, pink and pearl clouds, a soft sun behind the sages."""
    r = random.Random(2915); wgrad(c, [(0, (130, 170, 230)), (.5, (250, 220, 220)), (.7, (255, 236, 200)), (1, (220, 190, 200))], -320, H + 320)
    glow(c, 540, 820, 380, (255, 250, 230), .6)
    cloudbank(c, r, 8, 400, 1000, (255, 240, 240), .5)
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((240, 220, 220)))
    cloudbank(c, r, 12, 1390, 1560, (255, 240, 240), 1.); cloudbank(c, r, 12, 1600, 1900, (240, 214, 220), 1.)
def p_chandra(c):
    """Teaser: the moon region, a giant silver moon filling the sky, deep blue night, stars."""
    r = random.Random(2916); wgrad(c, [(0, (4, 8, 30)), (.6, (20, 40, 90)), (1, (10, 20, 50))], -320, H + 320)
    for i in range(160): c.drawCircle(r.uniform(-300, W + 300), r.uniform(-300, H + 300), r.uniform(1.5, 4), fill((255, 255, 240), r.uniform(.3, .9)))
    glow(c, 540, 760, 700, (210, 230, 255), .6); c.drawCircle(540, 760, 420, fill((236, 240, 252)))
    for x, y, rr in ((420, 640, 70), (660, 860, 50), (560, 980, 36), (700, 600, 30), (380, 880, 44)): c.drawCircle(x, y, rr, fill((200, 208, 228)))

# ---------------- things
def gada_hit(c, x, y, k):
    """The flash of the mace blow: a burst of white-gold lines AROUND the point of impact (one effect)."""
    if k <= 0: return
    glow(c, x, y, 260 * k, (255, 250, 220), .7 * k)
    for i in range(12): q = i / 12 * 2 * pi; c.drawLine(x + cos(q) * 70 * k, y + sin(q) * 70 * k, x + cos(q) * 220 * k, y + sin(q) * 220 * k, line((255, 240, 180), 8, k))
def orb(c, x, y, rr, rgb, T, a=1.):
    """A flying astra: a bright ball with a tail of sparks (no glow; the clash point has the only glow)."""
    c.drawCircle(x, y, rr, fill(rgb, a)); c.drawCircle(x, y, rr * .55, fill((255, 255, 240), a))
    for i in range(8): q = i / 8 * 2 * pi + T * 4; c.drawLine(x + cos(q) * rr, y + sin(q) * rr, x + cos(q) * rr * 1.6, y + sin(q) * rr * 1.6, line(rgb, 6, .8 * a))
def hans(c, x, y, s, T):
    """A white swan flying (side view, wings beating)."""
    w = 40 * sin(T * 6); c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, smooth([(-70, 0), (-20, -18), (40, -10), (70, -40), (90, -44), (78, -30), (50, 4), (-30, 16)]), (250, 250, 255), 4)
    shape(c, poly([(90, -44), (112, -38), (88, -36)]), (250, 150, 40), 2)
    shape(c, smooth([(-30, -6), (0, -60 - w), (30, -8)]), (236, 240, 250), 4); c.restore()
def kingrath(c, x, T, k, d, who, n="guard", rider_dy=0., horses=True, rgb=(250, 200, 70), flag=(255, 250, 240), **kw):
    """A golden car (like Mahendra's) with white horses; the king standing in it."""
    if horses:
        for i in range(2): ghoda(c, x + d * (560 + i * 70) * k, GY + 40 - i * 30 * k, .78 * k, T + i * .13, d, ((246, 242, 232), (226, 220, 210))[i])
    rath(c, x, GY + 40, k, T, d, rgb=rgb, flag=flag, rider=lambda c: stand(c, who, n, x + d * 10 * k, T, .9 * k, d, GY - 140 * k + rider_dy, shadow=False, **kw))
def quake(c, T, a): c.translate(8 * a * sin(T * 47), 6 * a * sin(T * 53))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    e = .7; sx, sy = punchcam(t, [(e, 1.2)], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = .96 + .04 * u; cam(c, z, 540 + 130 * ss((t - e) / .5), fy(z) - 100); bg(c, "rann", p_rann, -30 * u)
    hit = t >= e; fall = ss((t - e - .5) / .8)
    stand(c, "mandhata", "strike" if hit else "wind", 300, T, 1.1, 1, GY + 30, weapon=True, mood="angry", head=-6)
    stand(c, "ravan", "hit" if hit else "guard", 830 + 20 * ss((t - e) / .25), T, 1.0, -1, GY + 30, weapon=True, mood="angry" if not hit else "sad")
    gada_hit(c, 720, 1080, max(0., 1 - abs(t - e - .1) / .45) if t > e - .1 else 0)
    flash(c, t, e, .45); embers(c, T, 12, (255, 220, 160)); vig(c)
def s_parvat(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .05 * u; cam(c, z, 540, 1000 + 10 * u); bg(c, "chandrapath", p_chandrapath, 30 - 60 * u)
    k = ss((t - D * .45) / .4)
    deck(c, 290, 1540, .8, T, "hero" if k < .5 else "namaste", 0, 1, mood="n", head=4)
    a = ss((t - .3) / 1.0); y = GY + 60 + 8 * sin(T * 1.4)
    fade(c, a, lambda: (cloudbank(c, random.Random(2917), 4, y - 20, y + 40, (220, 226, 250), .9), stand(c, "parvat", "namaste", 935, T, 1.05, -1, y, weapon=False, mood="n", shadow=False)))
    sparkle(c, T, 10, 2918, 600, 1050, 400, 900); vig(c)
def s_maang(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .05 * u; cam(c, z, 520, fy(z, GY + 40) - 150); bg(c, "chandrapath", p_chandrapath, 20 * u)
    k = ss((t - D * .5) / .3)
    stand(c, "ravan", "talk" if k < .5 else "point", 470, T, 1.08, 1, GY + 40, weapon=False, mood="angry", talk=tk.get("RV", 0), head=-4 + 3 * sin(T * 1.6))
    embers(c, T, 10, (200, 210, 255)); vig(c)
def s_mandhata(c, t, D, tk, T):
    u = ss(t / D); z = 1.42 + .06 * u; cam(c, z, 600, fy(z, GY + 40) - 150); bg(c, "chandrapath", p_chandrapath, -20 * u)
    k = ss((t - D * .55) / .3)
    glow(c, 260, 1020, 160 + 140 * k, (255, 230, 150), .6 * k)
    stand(c, "parvat", "talk" if k < .5 else "point", 680, T, 1.05, -1, GY + 40, weapon=False, mood="n", talk=tk.get("PV", 0), head=-6 * k + 3 * sin(T * 1.2))
    vig(c)
def s_aagman(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .04 * u; cam(c, z, 540, fy(z) - 70); bg(c, "rann", p_rann, 40 - 80 * u)
    x = -400 + 800 * ss(t / (D * .45))
    for i in range(6): c.drawCircle(x - 220 - i * 60, GY + 20 - (i % 3) * 20, 40 + i * 8, fill((240, 220, 220), .35 * (1 - i / 6)))
    kingrath(c, x, T, 1.12, 1, "mandhata", "hero", horses=False, weapon=True, mood="n")
    k = ss((t - D * .7) / .3)
    stand(c, "ravan", "guard" if k < .5 else "roar", 950, T, 1.0, -1, GY + 30, weapon=True, mood="angry", talk=.5 * k * (1 + sin(T * 9)) / 2)
    vig(c)
def s_hasna(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .06 * u; cam(c, z, 520, fy(z, GY + 40) - 150); bg(c, "rann", p_rann, 20 * u)
    k = ss((t - D * .55) / .3); lau = max(0., 1 - t / 1.3)
    stand(c, "mandhata", "talk" if k < .5 else "point", 470, T, 1.08, 1, GY + 40, weapon=True, mood="happy", talk=tk.get("MD", 0), head=-10 * lau * (1 + sin(T * 14)) / 2 + 3 * sin(T * 1.4))
    sparkle(c, T, 8, 2921, 600, 1000, 500, 1000); vig(c)
def s_garv(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.3, .8)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.5 + .06 * u; cam(c, z, 580, fy(z, GY + 40) - 150); bg(c, "rann", p_rann, -20 * u)
    k = ss((t - D * .5) / .3)
    stand(c, "ravan", "roar" if k < .5 else "hero", 620, T, 1.08, -1, GY + 40, weapon=True, mood="angry", talk=tk.get("RV", 0), head=-6 + 3 * sin(T * 1.7))
    embers(c, T, 16, (255, 160, 90)); vig(c)
def s_baan(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .04 * u; cam(c, z, 560, fy(z) - 80); bg(c, "rann", p_rann, 30 * u)
    h = D * .5; k = ss((t - h) / .6)
    pull = (t * 1.4) % 1
    stand(c, "mandhatabow", "guard", 230, T, 1.0, 1, GY + 30, weapon=True, mood="angry", a1u=88, a1f=90, a2u=80 + 30 * pull, a2f=150 + 30 * pull, head=-4)
    for i, (m, x) in enumerate(zip(FAUJ, (1060, 940, 1180))):
        stand(c, m, "guard" if k < .5 else "stagger", x + 120 * k, T + i * .5, .82, -1, GY - 10 - 40 * (i == 2), weapon=True, mood="angry")
    stand(c, "prahasta", "guard" if k < .5 else "hit", 790 + 120 * k, T, .95, -1, GY + 30, weapon=True, mood="angry" if k < .5 else "sad")
    if t < h: baans(c, t, T, 860, 350, (760, 980), 7, 2922)
    baans(c, t + .3, T, 360, 900, (720, 960), 10 if t >= h else 4, 2923)
    vig(c)
def s_gada(c, t, D, tk, T):
    e = D * .38; sx, sy = punchcam(t, [(e, 1.3)], amp=18); c.translate(sx, sy)
    u = ss(t / D); z = 1.0 + .05 * u; cam(c, z, 560, fy(z) - 100); bg(c, "rann", p_rann, -20 * u)
    hit = t >= e; sink = ss((t - e - .6) / .9)
    rath(c, 780, GY + 40, 1.0, T * .3, -1, rgb=(70, 30, 50), flag=(200, 40, 40),
         rider=lambda c: stand(c, "ravan", "hit" if hit else "guard", 790, T, .9, -1, GY - 140 + 180 * sink, weapon=True, mood="sad" if hit else "angry", shadow=False))
    w = ss((t - .3) / (e - .4))
    stand(c, "mandhata", "strike" if hit else "wind", 240 + 30 * w, T, 1.1, 1, GY + 30, weapon=True, mood="angry", head=-8)
    gada_hit(c, 580, 1060, max(0., 1 - abs(t - e - .1) / .5) if t > e - .1 else 0)
    flash(c, t, e, .5); vig(c)
def s_astra(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .3, .7), (D * .78, .8)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .04 * u; cam(c, z, 540, fy(z) - 110); bg(c, "astra", p_astra, 20 * u)
    h = D * .5; ph = 0 if t < h else 1; q = ss(((t if t < h else t - h) - .3) / (h * .6))
    L, Rr = ((230, 40, 40), (255, 150, 40)) if ph == 0 else ((160, 80, 230), (255, 246, 210))
    cx, cy = 540, 960
    pull = min(1., ((t if t < h else t - h)) / .5)
    stand(c, "ravanbow", "guard", 200, T, 1.0, 1, GY + 30, weapon=True, mood="angry", a1u=88, a1f=90, a2u=110 - 30 * pull, a2f=180 - 30 * pull)
    stand(c, "mandhatabow", "guard", 880, T, 1.0, -1, GY + 30, weapon=True, mood="angry", a1u=88, a1f=90, a2u=110 - 30 * pull, a2f=180 - 30 * pull)
    if q < 1:
        orb(c, 330 + (cx - 60 - 330) * q, 900 + (cy - 900) * q, 46, L, T); orb(c, 750 + (cx + 60 - 750) * q, 900 + (cy - 900) * q, 46, Rr, T)
    else:
        b = ss(((t if t < h else t - h) - .3 - h * .6) / .3)
        glow(c, cx, cy, 160 + 120 * b, mix(L, Rr, .5), .8 - .3 * b)
        for i in range(14): a_ = i / 14 * 2 * pi + T; c.drawCircle(cx + cos(a_) * 200 * b, cy + sin(a_) * 200 * b, 10, fill(L if i % 2 else Rr, 1 - b * .5))
    vig(c)
def s_pashupat(c, t, D, tk, T):
    a = ss((t - .3) / 1.0); c.save(); quake(c, T, a)
    u = ss(t / D); z = 1.32 + .08 * u; cam(c, z, 520, fy(z, GY + 40) - 150); bg(c, "astra", p_astra, -20 * u)
    tip = (750, 760)
    glow(c, *tip, 140 + 120 * a + 20 * sin(T * 9), (170, 210, 255), .75 * a)
    for i in range(6): q = i / 6 * 2 * pi + T * 2; c.drawLine(tip[0] + cos(q) * 60, tip[1] + sin(q) * 60, tip[0] + cos(q) * (120 + 100 * a), tip[1] + sin(q) * (120 + 100 * a), line((220, 236, 255), 6, .8 * a))
    stand(c, "ravanbow", "guard", 520, T, 1.1, 1, GY + 40, weapon=True, mood="angry", a1u=60 + 50 * a, a1f=60 + 50 * a, a2u=60 + 40 * a, a2f=150, head=-14 * a)
    c.restore()
    c.drawPaint(fill((10, 10, 40), .25 * a * (1 + sin(T * 7)) / 2)); embers(c, T, 18, (190, 220, 255)); vig(c)
def s_shanti(c, t, D, tk, T):
    u = ss(t / D); z = .98 + .04 * u; cam(c, z, 540, fy(z) - 80); bg(c, "shanti", p_shanti, -20 * u)
    a = ss(t / .9); nm = ss((t - D * .5) / .4)
    stand(c, "ravan", "guard" if nm < .5 else "namaste", 190, T, .8, 1, GY - 30, weapon=nm < .5, mood="angry" if nm < .5 else "n")
    stand(c, "mandhata", "guard" if nm < .5 else "namaste", 960, T, .8, -1, GY - 30, weapon=nm < .5, mood="n")
    glow(c, 540, 860, 380 * a, (255, 246, 220), .55 * a)
    fade(c, a, lambda: (front(c, "pulastya", 460, GY + 40 - 30 * (1 - a), 1.0, T, sit=0, arms="abhay", mood="n"),
                        front(c, "galav", 640, GY + 40 - 30 * (1 - a), 1.0, T + .7, sit=0, arms="abhay", mood="n")))
    petals(c, T, 14, 2924); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .06 * u; cam(c, z, 540, 960); bg(c, "chandra", p_chandra, -30 * u)
    for i in range(5): hans(c, (T * 120 + i * 260) % 1500 - 300, 360 + i * 70 + 20 * sin(T + i), .9 - .08 * i, T + i)
    deck(c, 540, 1560 - 160 * u, .82, T, "point", 0, 1, mood="happy", head=-10)
    sparkle(c, T, 10, 2925, 100, 1000, 300, 1200); vig(c)

N, RV, PV, MD = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "-8%", "-14Hz"), (M, "+2%", "+8Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "जिसे यम और वरुण भी छू न सके, उस रावण को एक मनुष्य राजा ने गिरा दिया!", "Jise *Yam aur Varun* bhi chhoo na sake, us Ravan ko ek *manushya raja* ne gira diya!", pad=.2),
 L("parvat", "N", N, "सुमेरु से रावण चंद्रलोक की ओर चला। रास्ते में उसे मिले पर्वत मुनि।", "Sumeru se Ravan *Chandralok* ki or chala. Raaste mein use mile *Parvat muni.*", pad=.2),
 L("maang", "RV", RV, "मुनिवर, मुझे ऐसा राजा बताओ जो मुझसे युद्ध करे!", "Munivar, mujhe aisa *raja* batao jo mujhse *yuddh* kare!", pad=.2),
 L("mandhata", "PV", PV, "सात द्वीपों के स्वामी मान्धाता तुमसे लड़ेंगे। वे आ रहे हैं!", "*Saat dweepon* ke swami *Mandhata* tumse ladenge. Ve aa rahe hain!", pad=.2),
 L("aagman", "N", N, "अयोध्या के राजा मान्धाता इन्द्र जैसे सुनहरे रथ पर आए। रावण गरजा: युद्ध करो!", "*Ayodhya* ke raja Mandhata Indra jaise *sunahre rath* par aaye. Ravan garja: yuddh karo!", pad=.2),
 L("hasna", "MD", MD, "हा हा! अगर तुम्हें अपने प्राण प्यारे नहीं, तो आओ, लड़ो!", "Ha ha! Agar tumhe apne *praan pyaare* nahi, to aao, *lado!*", pad=.2),
 L("garv", "RV", RV, "वरुण, कुबेर और यम भी मेरा कुछ न बिगाड़ सके। एक मनुष्य से क्या डरना!", "*Varun, Kuber aur Yam* bhi mera kuch na bigaad sake. Ek *manushya* se kya darna!", pad=.2),
 L("baan", "N", N, "राक्षसों ने बाणों की वर्षा की। पर मान्धाता के सुनहरे बाणों ने प्रहस्त समेत पूरी सेना को पीछे धकेल दिया।", "Rakshason ne baanon ki varsha ki. Par Mandhata ke *sunahre baanon* ne Prahast samet poori sena ko *peeche dhakel* diya.", pad=.2),
 L("gada", "N", N, "फिर मान्धाता की गदा बिजली की तरह रावण के रथ पर गिरी, और रावण मूर्छित होकर गिर पड़ा!", "Phir Mandhata ki *gada* bijli ki tarah Ravan ke rath par giri, aur Ravan *murchhit* hokar gir pada!", pad=.2),
 L("astra", "N", N, "होश आते ही रावण ने पलटवार किया। रौद्र के सामने आग्नेय, गन्धर्व के सामने ब्रह्मास्त्र टकराया!", "Hosh aate hi Ravan ne *palatwaar* kiya. Raudra ke saamne Aagney, Gandharv ke saamne *Brahmastra* takraaya!", pad=.2),
 L("pashupat", "N", N, "तब रावण ने शिव जी से मिला पाशुपत अस्त्र उठाया। तीनों लोक काँप उठे!", "Tab Ravan ne Shiv ji se mila *Pashupat astra* uthaya. *Teenon lok* kaanp uthe!", pad=.2),
 L("shanti", "N", N, "तभी पुलस्त्य और गालव मुनि ने दोनों को रोका, और दोनों राजा मेल करके घर लौट गए।", "Tabhi *Pulastya aur Galav* muni ne dono ko roka, aur dono raja *mel* karke ghar laut gaye.", pad=.3),
 L("end", "N", N, "अगले भाग में: आकाश के लोक पार करता रावण पहुँचा चन्द्रलोक!", "Agle bhaag mein: aakaash ke lok paar karta Ravan pahuncha *Chandralok!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, parvat=1, maang=2, mandhata=1, aagman=2, hasna=1, garv=2, baan=3, gada=3, astra=3, pashupat=3, shanti=0, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .22), (82.5, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .11 * q + f))
    sc = [220, 247, 262, 330, 349, 440]; r = random.Random(29)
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
        if n == "hook": wh(s + .3, .3, .4); au.add(f, s + .7, boom(1.2), .7); au.add(f, s + .7, clang(), .3)
        if n == "parvat": chime(s + .4, .18)
        if n == "aagman": [au.add(f, s + .2 + i * .25, thump(80, .25, 12), .3) for i in range(int(D * .6 / .25))]
        if n == "garv": au.add(f, s + .3, boom(1.0), .35)
        if n == "baan": [wh(s + .3 + i * .45, .2, .3) for i in range(int(D / .45))]
        if n == "gada": wh(s + D * .38 - .3, .35, .4); au.add(f, s + D * .38, boom(1.4), .8); au.add(f, s + D * .38, clang(), .35)
        if n == "astra": [au.add(f, s + D * (.3 + .48 * i) + .2, boom(1.2), .55) for i in range(2)]
        if n == "pashupat": au.add(f, s + .4, boom(2.0), .6); au.add(f, s + 1.2, boom(1.6), .4)
        if n == "shanti": chime(s + .3, .25)
        if n == "end": wh(s + .2, .3, 1.5); chime(s + .6, .2)
if __name__ == "__main__": run("bhaag029", LINES, SH, ("RAMAYAN  |  BHAAG 29", "RAVAN AUR MANDHATA"), mus, fx)
