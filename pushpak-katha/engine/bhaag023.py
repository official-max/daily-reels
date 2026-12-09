"""Ramayan bhaag 23 (Uttar kaand, sarg 21): Ravan reaches Yamlok. Narada hurries ahead to Yama, who sits by a fire
judging every being by its deeds; Yama offers him a seat and asks if all is well and why he has come. Narada: Dashagriva
is coming to overcome you; you are invincible, yet I came in haste. Then Pushpaka, bright as the sun, comes from afar
and dispels the darkness of that realm. Ravana sees the wicked bearing the fruit of their deeds (the blood-red
Vaitarani, the burning sand) and the virtuous in palaces with music, enjoying the fruit of their gifts. He audaciously
frees those being punished; there is a great uproar and Yama's soldiers rush in. They smash Pushpaka, which is restored
by the power of Brahma. Countless soldiers surround Ravana like clouds round a mountain; his armour is cut, he leaps to
the ground, rises like a second Antaka, fits the Pashupata shaft, cries "Stay! Stay!" and looses it: circled by fire
and smoke it spreads like a forest fire, Yama's soldiers fall, and the roar of the rakshasas shakes the earth.
Script: scripts/023.md. Ravan, Narad and Yam (new) from cast/ramayan.json; Yamdoot soldiers and souls made here. 60 fps.
    python engine/bhaag023.py preview   -> out/preview_bhaag023.jpg
    python engine/bhaag023.py           -> out/sample_bhaag023.mp4
"""
import lab, rig
from math import radians, degrees
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, vig, clouds, embers, thump, boom, GY
import factory as fa
from bhaag001 import petals, throne, seated, sit_ground, lamp, pillar, arch
from bhaag003 import pushpak, sparkle
from bhaag006 import wgrad, cloudbank
from front import front, turn
import bhaag021                      # registers Narad's veena (fa.WEAPONS["veena"])
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast: Ravan, Narad, Yam from the design file; Yamdoots and the musicians made here
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for sp in CASTF: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
rig.CAST["ravanbow"] = fa.make(dict(BY["Ravan"], weapon="bow"))
DOOT = []
for i, w in enumerate(("trishul", "gada", "danda", "trishul")):
    k = f"yamdoot{i}"; sp = fa.auto("sainik", 2301 + i, CASTF, k)
    sp.update(skin=[96, 92, 110], cloth=[40, 30, 50], edge=[200, 60, 40], crown="helmet", weapon=w, eyes="fierce", build="strong")
    rig.CAST[k] = fa.make(sp); DOOT.append(k)
GAYAK = dict(kind="human", name="Gayak", age="young", build="normal", skin=[232, 190, 150], hair="long", hair_rgb=[30, 20, 20], beard="none", crown="none", tilak="u", eyes="kind", top="uttariya", lower="dhoti", cloth=[250, 240, 220], edge=[90, 170, 220], jewel=[250, 210, 70], weapon="veena", size=.95)
NARTAKI = dict(kind="human", sex="f", name="Nartaki", age="young", build="normal", skin=[236, 196, 160], hair="long", hair_rgb=[20, 14, 14], beard="none", crown="tiara", tilak="bindi", eyes="kind", top="blouse", lower="saree", cloth=[230, 60, 110], edge=[255, 210, 70], jewel=[255, 210, 70], weapon="none", size=.92)
rig.CAST["jeev"] = fa.make(dict(kind="human", name="Jeev", age="adult", build="thin", hair="short", beard="stubble", crown="none", tilak="none", eyes="sleepy", top="bare", lower="dhoti", weapon="none"))
rig.CAST["gayak"] = fa.make(GAYAK); rig.CAST["nartaki"] = fa.make(NARTAKI)

def flash(c, t, at, a=.6, rgb=(255, 250, 230)): c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .14)))
def ghost(c, draw, rgb=(200, 210, 230), a=.6):
    """A pale soul: the figure painted in one soft colour."""
    c.saveLayer(None, skia.Paint(Alphaf=a, ColorFilter=skia.ColorFilters.Blend(col(rgb, 1), skia.BlendMode.kSrcATop))); draw(); c.restore()

# ---------------- places, painted once
def agni(c, x, y, T, k=1.0):
    """A fire bowl on a stand."""
    shape(c, poly([(x - 50 * k, y), (x + 50 * k, y), (x + 30 * k, y + 50 * k), (x - 30 * k, y + 50 * k)]), (120, 100, 90), 4)
    c.drawLine(x, y + 50 * k, x, y + 200 * k, line((90, 76, 70), 14 * k))
    for i in range(5):
        q = i - 2; h = (120 + 40 * sin(T * 9 + i * 1.7)) * k * (1 - abs(q) * .2)
        c.drawPath(smooth([(x + q * 18 * k - 22 * k, y), (x + q * 18 * k, y - h), (x + q * 18 * k + 22 * k, y)]), fill(mix((255, 90, 30), (255, 220, 90), i % 2), .9))
def p_yamsabha(c):
    """Yama's hall of judgement: black basalt pillars, a violet-red glow, the golden seat of the lord of dharma."""
    r = random.Random(2301); wgrad(c, [(0, (20, 10, 30)), (.5, (90, 30, 50)), (1, (40, 20, 30))], -320, H + 320)
    for x in range(-200, W + 300, 280): arch(c, x + 140, 1100, 110, 520, (120, 70, 90))
    glow(c, 540, 820, 600, (255, 120, 80), .4)
    throne(c)
    for x in (-40, 210, 870, 1120): pillar(c, x, 360, 1320, 46, (60, 54, 70), (200, 90, 50))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((40, 30, 40))); c.drawPath(poly([(380, 1260), (700, 1260), (1150, H + 320), (-70, H + 320)]), fill((110, 30, 40)))
    for y in (1300, 1420, 1580, 1780): c.drawLine(-320, y, W + 320, y, line((70, 50, 60), 3, .5))
def p_andhkaar(c):
    """The dark realm of death: black-violet sky, smoky clouds, bare rocks, one thin red line on the horizon."""
    r = random.Random(2302); wgrad(c, [(0, (8, 6, 16)), (.55, (40, 20, 40)), (.62, (120, 40, 40)), (.66, (40, 20, 30)), (1, (16, 10, 16))], -320, H + 320)
    cloudbank(c, r, 10, 200, 900, (60, 40, 70), .6)
    for x, h in ((-80, 420), (160, 260), (900, 360), (1130, 480)):
        shape(c, poly([(x - 110, 1300), (x - 40, 1300 - h), (x + 20, 1300 - h - 30), (x + 100, 1300)]), (30, 22, 32), 5)
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((26, 18, 24)))
def p_vaitarni(c):
    """The river Vaitarani, red as blood, steaming; burning sand on the bank, a wood of sword-leaved trees, smoke."""
    r = random.Random(2303); wgrad(c, [(0, (20, 8, 16)), (.45, (110, 30, 30)), (1, (60, 20, 20))], -320, H + 320)
    for i in range(12):
        x = -260 + i * 140; h = r.uniform(260, 420); y = 1040
        c.drawLine(x, y, x, y - h, line((30, 16, 20), 16))
        for k in range(6): yy = y - h + k * 40; s = 1 if k % 2 else -1; shape(c, poly([(x, yy), (x + s * 90, yy - 40), (x + s * 20, yy + 10)]), (150, 160, 170), 3)
    c.drawRect(R(-320, 1040, W + 320, 1180), fill((230, 140, 60)))
    for i in range(40): x = r.uniform(-300, W + 300); y = r.uniform(1050, 1170); c.drawCircle(x, y, r.uniform(3, 8), fill((255, 210, 120), .7))
    c.drawRect(R(-320, 1180, W + 320, H + 320), fill((150, 20, 30)))
    for j in range(10): y = 1200 + j * j * 7 + j * 20; c.drawPath(smooth([(-320 + i * 70, y + 10 * sin(i * 1.4 + j)) for i in range(26)], False), line((210, 60, 60), 5, .6))
def p_punya(c):
    """Where the virtuous live: white and gold palaces, lamps, a lotus pool, soft dawn light."""
    r = random.Random(2304); wgrad(c, [(0, (120, 160, 230)), (.5, (250, 210, 190)), (1, (250, 236, 210))], -320, H + 320)
    glow(c, 540, 700, 600, (255, 240, 200), .7)
    for x, w, h in ((-160, 360, 700), (330, 420, 820), (860, 380, 660)):
        shape(c, poly([(x, 1200), (x, 1200 - h * .6), (x + w, 1200 - h * .6), (x + w, 1200)]), (248, 240, 226), 6)
        shape(c, poly([(x - 30, 1200 - h * .6), (x + w / 2, 1200 - h), (x + w + 30, 1200 - h * .6)]), (250, 200, 70), 6)
        for k in range(3): shape(c, poly([(x + 40 + k * (w - 80) / 2.4, 1200), (x + 40 + k * (w - 80) / 2.4, 1200 - h * .4), (x + 80 + k * (w - 80) / 2.4, 1200 - h * .4), (x + 80 + k * (w - 80) / 2.4, 1200)]), (200, 120, 60), 4)
    c.drawRect(R(-320, 1200, W + 320, H + 320), fill((230, 210, 170)))
    c.drawOval(R(-100, 1540, 600, 1760), fill((90, 160, 200))); [c.drawCircle(80 + i * 110, 1640 + 20 * sin(i), 22, fill((250, 150, 180))) for i in range(4)]
    for x in (100, 980): lamp(c, x, 520)
def p_ranbhoomi(c):
    """The battlefield of Yamlok: red-black sky, smoke, cracked dark ground going far away."""
    r = random.Random(2305); wgrad(c, [(0, (30, 8, 16)), (.5, (130, 40, 30)), (.6, (200, 90, 40)), (1, (40, 20, 20))], -320, H + 320)
    cloudbank(c, r, 9, 250, 900, (70, 30, 40), .55)
    mountains(c, r, 1150, 90, (60, 24, 30), (100, 50, 50))
    c.drawRect(R(-320, 1200, W + 320, H + 320), fill((60, 34, 30)))
    for i in range(14): x = r.uniform(-300, W + 300); c.drawPath(smooth([(x, 1220 + i * 40), (x + 60, 1260 + i * 40), (x + 30, 1320 + i * 40)], False), line((40, 20, 20), 4, .6))
def p_yamrath(c):
    """Teaser: a storm-red sky over Yamlok, black clouds, fire on the horizon."""
    r = random.Random(2306); wgrad(c, [(0, (40, 6, 16)), (.5, (170, 40, 30)), (.65, (255, 140, 60)), (1, (50, 20, 20))], -320, H + 320)
    cloudbank(c, r, 10, 150, 800, (50, 20, 30), .7)
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((50, 28, 26)))

# ---------------- things
def deck(c, xp, yp, k, T, n="hero", rx=0, d=1, s=1.15, who="ravan", extra=None, tilt=0., **kw):
    """Pushpak with Ravan standing in front of it on the deck."""
    yy = yp + 10 * sin(T * 2); pushpak(c, xp, yp, k, T, tilt=tilt)
    if extra: extra(yy)
    stand(c, who, n, xp + rx * k, T, s * k, d, yy - 60 * k, weapon=kw.pop("weapon", False), mood=kw.pop("mood", "angry"), shadow=False, **kw)
def spear(c, x, y, a, L=260, al=1.):
    """A thrown spear flying at angle a (degrees)."""
    u = (cos(radians(a)), sin(radians(a))); b = (x - u[0] * L, y - u[1] * L)
    c.drawLine(*b, x, y, line(INK, 12, al)); c.drawLine(*b, x, y, line((150, 110, 70), 6, al))
    shape(c, poly([(x + u[0] * 40, y + u[1] * 40), (x - u[1] * 14, y + u[0] * 14), (x + u[1] * 14, y - u[0] * 14)]), (210, 216, 226), 3)
def volley(c, T, n, seed, x0, x1, y0, y1, d=-1):
    r = random.Random(seed)
    for i in range(n):
        ph = r.random(); sp_ = r.uniform(.8, 1.3); q = (T * sp_ + ph) % 1.0
        x = x0 + (x1 - x0) * q if d > 0 else x1 - (x1 - x0) * q; y = r.uniform(y0, y1) - 80 * q
        spear(c, x, y, -12 if d > 0 else 192, al=min(1., 4 * (1 - q)))
def shards(c, t, e, back=0., n=14, cx=540, cy=1300, seed=7):
    """Gold pieces of Pushpak flying off at time e (back: 0..1 they fly back again)."""
    if t < e: return
    r = random.Random(seed); q = min(1., (t - e) / .6) * (1 - back)
    for i in range(n):
        a = r.uniform(0, 2 * pi); d = r.uniform(150, 420) * q
        x, y = cx + cos(a) * d, cy + sin(a) * d * .7 - 60 * q; sz = r.uniform(16, 34)
        c.save(); c.translate(x, y); c.rotate(degrees(a) + 200 * q); shape(c, poly([(-sz, -sz * .5), (sz, -sz * .3), (sz * .6, sz * .6), (-sz * .4, sz * .5)]), (250, 196, 60) if i % 3 else (190, 50, 60), 3); c.restore()
def doots(c, T, xs, y, s, d=-1, n="guard", **k):
    for i, x in enumerate(xs): stand(c, DOOT[i % len(DOOT)], n, x, T + i * .7, s, d, y, mood="angry", **k)
def firewall(c, T, x0, x1, y, h, a=1.):
    for i in range(int((x1 - x0) / 40)):
        x = x0 + i * 40; hh = h * (.6 + .4 * abs(sin(T * 6 + i * 1.3)))
        c.drawPath(smooth([(x - 40, y), (x, y - hh), (x + 40, y)]), fill(mix((255, 80, 20), (255, 220, 80), (i % 3) / 2), .85 * a))
    for i in range(6): c.drawCircle(x0 + (x1 - x0) * (i + .5) / 6 + 30 * sin(T + i), y - h - 60 - (T * 60 + i * 50) % 200, 90, fill((40, 30, 40), .35 * a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    e = .5; sx, sy = punchcam(t, [(e, 1.0), (1.6, .8)], amp=14); c.translate(sx, sy); u = ss(t / D); z = 1.04 + .06 * u
    cam(c, z, 540, 1080); bg(c, "ranbhoomi", p_ranbhoomi, -40 * u)
    deck(c, 540, 1620, .92, T, "roar" if t > e else "guard", -10, 1, head=-12)
    volley(c, T, 7, 2310, -200, 1300, 700, 1200)
    doots(c, T, (-40, 1120), GY + 420, 1.05, 1); doots(c, T, (1120,), GY + 420, 1.05, -1)
    flash(c, t, e, .3, (255, 160, 100)); vig(c)
def s_narad(c, t, D, tk, T):
    u = ss(t / D); z = 1.16 - .04 * u; cam(c, z, 500, 1010); bg(c, "yamsabha", p_yamsabha)
    for x in (180, 900): agni(c, x, 1000, T, .9)
    seated(c, "yam", T, 540, .94, arms="abhay" if (t % 3) > 1.2 else "talk")
    nx = -120 + 330 * ss(t / (D * .6)); stand(c, "narad", "namaste" if t > D * .62 else "stand", nx, T, .9, 1, GY + 40, weapon=True, f1x=60 * sin(T * 6) if t < D * .6 else 24, f2x=-60 * sin(T * 6) if t < D * .6 else -26)
    vig(c)
def s_yam(c, t, D, tk, T):
    u = ss(t / D); z = 1.42 + .06 * u; cam(c, z, 540, 860); bg(c, "yamsabha", p_yamsabha, 20 * u)
    for x in (180, 900): agni(c, x, 1000, T, .9)
    up = ss((t - .2) / .8); g0 = sit_ground(.94); y = g0 + (GY + 20 - g0) * up
    ff = lambda: front(c, "yam", 540, y, .94 + .06 * up, T, sit=1 - up, arms=("knees", "rest", up), shadow=False)
    sd = lambda: stand(c, "yam", "talk", 540, T, 1.0, -1, y, weapon=False, mood="n", talk=tk.get("YM", 0), a1u=50 + 20 * sin(T * 1.8), a1f=120)
    turn(c, 540, (t - 1.0) / .3, ff, sd)
    vig(c)
def s_chetavni(c, t, D, tk, T):
    e = D * .3; u = ss(t / D); z = 1.5 + .06 * u; cam(c, z, 330, 860); bg(c, "yamsabha", p_yamsabha, -30 * u)
    k = ss((t - e) / .4)
    stand(c, "narad", "point" if k > .5 else "talk", 250, T, 1.0, 1, GY + 20, weapon=True, talk=tk.get("NR", 0), a1u=60 + 30 * k, a1f=110 - 20 * k, head=-6 * k + 4 * sin(T * 1.6))
    vig(c)
def s_aagman(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .1 * u; cam(c, z, 540, 1000); bg(c, "andhkaar", p_andhkaar, 30 * u)
    k = ss(t / (D * .8)); x = 900 - 360 * k; y = 1000 + 380 * k; s = .3 + .5 * k
    c.drawPaint(fill((255, 210, 140), .35 * k)); glow(c, x, y - 200 * s, 900 * s + 200, (255, 236, 170), .5 + .3 * k)
    deck(c, x, y, s, T, "hero", 0, -1)
    vig(c)
def s_narak(c, t, D, tk, T):
    u = ss(t / D); z = 1.06 + .05 * u; cam(c, z, 540 + 40 * u, 1060); bg(c, "vaitarni", p_vaitarni, 40 - 80 * u)
    for i, x in enumerate((180, 420, 680)):
        yy = 1280 + 30 * sin(T * 1.5 + i)
        ghost(c, lambda x=x, yy=yy, i=i: stand(c, "jeev", "kneel", x, T + i, .55, 1, yy, weapon=False, mood="sad", head=24, a1u=150, a1f=160, shadow=False), (180, 170, 190), .55)
    for i in range(8): x = (i * 160 + T * 30) % 1400 - 160; c.drawCircle(x, 1180 - (T * 50 + i * 70) % 300, 50, fill((80, 60, 70), .3))
    deck(c, 820, 1300, .66, T, "stand", 0, -1, mood="n", head=12)
    vig(c)
def s_punya(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .06 * u; cam(c, z, 540, 1040); bg(c, "punya", p_punya, -40 * u)
    stand(c, "gayak", "stand", 330, T, 1.0, 1, GY + 40, weapon=True, a1u=60, a1f=120, head=6 + 6 * sin(T * 2))
    w = sin(T * 3); stand(c, "nartaki", "stand", 760 + 20 * w, T, 1.0, -1 if w > 0 else 1, GY + 40, weapon=False, a1u=150 + 25 * w, a1f=170, a2u=120 - 25 * w, a2f=160, head=10 * w, j=20 * abs(sin(T * 3)))
    petals(c, T, 26, 2311); vig(c)
def s_mukti(c, t, D, tk, T):
    e = D * .35; sx, sy = punchcam(t, [(e, 1.0)], amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .05 * u; cam(c, z, 540, 1060); bg(c, "vaitarni", p_vaitarni, 30 * u)
    k = ss((t - e) / .4)
    for i, x in enumerate((160, 380, 920)):
        run_ = ss((t - e - .2 * i) / 1.2); xx = x + (220 if x > 540 else -220) * run_; yy = GY + 60 - 120 * run_
        ghost(c, lambda xx=xx, yy=yy, i=i, run_=run_: stand(c, "jeev", "kneel" if run_ < .05 else "roar", xx, T + i, .62, -1 if xx > 540 else 1, yy, weapon=False, shadow=False), (200, 200, 220), .6)
    if 0 <= t - e < .5:
        for i in range(10): a = i * .63; rr = 80 + 500 * (t - e); c.drawLine(540 + cos(a) * rr, 1100 + sin(a) * rr * .6, 540 + cos(a) * (rr + 60), 1100 + sin(a) * (rr + 60) * .6, line((255, 230, 150), 6, 1 - (t - e) / .5))
    stand(c, "ravan", "roar" if k > .5 else "point", 540, T, 1.15, 1, GY + 60, weapon=False, mood="angry", head=-10, shadow=True)
    vig(c)
def s_hamla(c, t, D, tk, T):
    evs = [D * .4, D * .7]; sx, sy = punchcam(t, [(e, 1.1) for e in evs], amp=18); c.translate(sx, sy)
    u = ss(t / D); z = 1.04 + .05 * u; cam(c, z, 540, 1040); bg(c, "ranbhoomi", p_ranbhoomi, -30 * u)
    deck(c, 540, 1180, .8, T, "block", 0, -1, tilt=4 * sin(T * 5) * ss((t - evs[0]) / .2))
    shards(c, t, evs[0], 0, cx=540, cy=1000)
    for i, x in enumerate((60, 260)): stand(c, DOOT[i], "strike" if (t + i * .4) % 1.2 < .5 else "wind", x + 40 * u, T + i, .95, 1, GY + 260)
    for i, x in enumerate((840, 1040)): stand(c, DOOT[i + 2], "strike" if (t + i * .4 + .3) % 1.2 < .5 else "wind", x - 40 * u, T + i, .95, -1, GY + 260)
    vig(c)
def s_brahma(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 540, 1000); bg(c, "ranbhoomi", p_ranbhoomi, 30 * u)
    back = ss((t - .3) / 1.4); glow(c, 540, 900, 520, (255, 236, 160), .25 + .45 * back)
    shards(c, 1.0, 0, back, cx=540, cy=1000)
    deck(c, 540, 1240, .85, T, "hero", 0, 1, mood="n")
    sparkle(c, T, 10, 2312, 200, 900, 500, 1100); vig(c)
def s_ghera(c, t, D, tk, T):
    h = D * .6; u = ss(t / D)
    if t < h:
        q = ss(t / h); z = 1.12 + .06 * q; cam(c, z, 540, 1040); bg(c, "ranbhoomi", p_ranbhoomi, -30 * u)
        deck(c, 540, 1300, .9, T, "hit" if (t % .8) < .3 else "block", 0, 1)
        ring = 1 - .25 * q
        for i, (x, d) in enumerate(((60, 1), (240, 1), (840, -1), (1020, -1))): stand(c, DOOT[i], "strike" if (t + i * .3) % .9 < .4 else "guard", 540 + (x - 540) * ring, T + i, 1.0, d, GY + 300)
    else:
        q = t - h; z = 1.1 + .06 * ss(q / (D - h)); cam(c, z, 540, 1020); bg(c, "ranbhoomi", p_ranbhoomi, -30 * u)
        jl = ss(q / .7); y = GY - 130 * (1 - jl) + 140
        stand(c, "ravan", "land" if jl > .9 else "leap", 540, T, 1.15, 1, y + 60, weapon=False, mood="angry", shadow=jl > .9, j=0)
        if jl > .9 and q < 1.2: c.drawOval(R(300, y + 30, 780, y + 110), fill((120, 90, 80), .5 * (1.2 - q)))
    vig(c)
def s_pashupat(c, t, D, tk, T):
    u = ss(t / D); z = 1.36 + .08 * u; cam(c, z, 560, 860); bg(c, "ranbhoomi", p_ranbhoomi, 20 * u)
    k = ss((t - D * .4) / .8)
    glow(c, 720, 900, 260 + 120 * k, (255, 170, 80), .2 + .5 * k)
    stand(c, "ravanbow", "guard", 480, T, 1.15, 1, GY + 40, weapon=True, mood="angry", a1u=88, a1f=90, a2u=80 + 20 * k, a2f=150 + 30 * k, head=-4)
    embers(c, T, 18, (255, 160, 80)); vig(c)
def s_thahro(c, t, D, tk, T):
    e = .25; sx, sy = punchcam(t, [(e, 1.2)], amp=18); c.translate(sx, sy)
    u = ss(t / D); z = 1.5; cam(c, z, 560, 840); bg(c, "ranbhoomi", p_ranbhoomi, -20 * u)
    stand(c, "ravanbow", "guard", 480, T, 1.15, 1, GY + 40, weapon=True, mood="angry", talk=tk.get("RV", 0), a1u=88, a1f=90, a2u=100, a2f=180, head=-10)
    q = max(0., t - .6); ax = 760 + 1600 * q
    if q > 0: c.drawLine(ax - 260, 870, ax, 860, line((255, 220, 120), 14)); glow(c, ax, 860, 120, (255, 160, 60), .7)
    flash(c, t, .6, .4, (255, 200, 120)); vig(c)
def s_aag(c, t, D, tk, T):
    evs = [D * .6]; sx, sy = punchcam(t, [(e, 1.3) for e in evs], amp=20); c.translate(sx, sy)
    u = ss(t / D); z = 1.06 + .04 * u; cam(c, z, 540, 1040); bg(c, "ranbhoomi", p_ranbhoomi, 30 * u)
    sp = ss(t / (D * .4))
    for i, x in enumerate((640, 820, 1000)):
        f = ss((t - D * .25 - .2 * i) / .5); stand(c, DOOT[i], "down" if f > .5 else "stagger", x, T + i, .8, -1, GY - 20)
    firewall(c, T, 560, 560 + 700 * sp, GY + 10, 260, sp)
    stand(c, "ravan", "roar" if t > evs[0] else "hero", 260, T, 1.12, 1, GY + 300, weapon=False, mood="angry", head=-14)
    embers(c, T, 30, (255, 150, 60)); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .05 * u; cam(c, z, 540, 1040); bg(c, "yamrath", p_yamrath, 30 * u)
    glow(c, 180, 950, 360, (255, 140, 70), .35 + .1 * sin(T * 3))
    stand(c, "yam", "guard", 170 + 20 * u, T, 1.12, 1, GY + 40, weapon=True, mood="angry")
    stand(c, "ravan", "guard", 960 - 20 * u, T, 1.0, -1, GY + 40, weapon=True, mood="angry")
    embers(c, T, 20, (255, 160, 80)); vig(c)

N, RV, NR, YM = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "+0%", "+9Hz"), (M, "-4%", "-18Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "मृत्यु के लोक में घुस आया रावण! और यमराज की सेना ने उसे घेर लिया!", "Mrityu ke lok mein ghus aaya *Ravan!* Aur Yamraj ki *sena* ne use gher liya!", pad=.2),
 L("narad", "N", N, "नारद पहले ही यमराज के पास पहुँचे, जो अग्नि के पास बैठे कर्मों का न्याय कर रहे थे।", "Narad pehle hi *Yamraj* ke paas pahunche, jo agni ke paas baithe *karmon* ka nyaay kar rahe the.", pad=.2),
 L("yam", "YM", YM, "पधारिए देवर्षि! कुशल तो है? धर्म पर कोई संकट तो नहीं?", "Padhaariye *devarshi!* Kushal to hai? *Dharm* par koi sankat to nahi?", pad=.2),
 L("chetavni", "NR", NR, "धर्मराज! रावण आपको जीतने आ रहा है! आप अजेय हैं, फिर भी बताने आया।", "Dharmraj! *Ravan* aapko jeetne aa raha hai! Aap *ajey* hain, phir bhi bataane aaya.", pad=.2),
 L("aagman", "N", N, "तभी सूरज जैसा चमकता पुष्पक आया, और यमलोक का अँधेरा मिट गया।", "Tabhi *suraj* jaisa chamakta Pushpak aaya, aur Yamlok ka *andhera* mit gaya.", pad=.2),
 L("narak", "N", N, "रावण ने देखा: पापी लाल वैतरणी और जलती रेत में अपने कर्मों का दंड भोग रहे थे।", "Ravan ne dekha: *paapi* laal *Vaitarni* aur jalti ret mein apne karmon ka dand bhog rahe the.", pad=.2),
 L("punya", "N", N, "और पुण्यात्मा महलों में संगीत के बीच दान का फल पा रहे थे।", "Aur *punyaatma* mahalon mein sangeet ke beech *daan* ka phal paa rahe the.", pad=.2),
 L("mukti", "N", N, "रावण ने ज़बरदस्ती दंड पा रहे जीवों को छुड़ा दिया! भारी शोर मच गया।", "Ravan ne zabardasti dand paa rahe jeevon ko *chhuda* diya! Bhaari *shor* mach gaya.", pad=.2),
 L("hamla", "N", N, "यम के सैनिक दौड़े, और भालों, गदाओं से पुष्पक तोड़ डाला!", "Yam ke *sainik* daude, aur bhaalon, gadaon se *Pushpak* tod daala!", pad=.2),
 L("brahma", "N", N, "पर ब्रह्मा जी के प्रभाव से पुष्पक फिर जुड़ गया!", "Par *Brahma ji* ke prabhaav se Pushpak phir *jud* gaya!", pad=.2),
 L("ghera", "N", N, "लाखों सैनिकों ने रावण को घेर लिया। कवच कटा, तो घायल रावण धरती पर कूद पड़ा।", "Laakhon sainikon ne Ravan ko *gher* liya. *Kavach* kata, to ghaayal Ravan dharti par kood pada.", pad=.2),
 L("pashupat", "N", N, "क्रोधित रावण ने धनुष पर दिव्य पाशुपत अस्त्र चढ़ाया।", "Krodhit Ravan ne dhanush par divya *Pashupat* astra chadhaaya.", pad=.2),
 L("thahro", "RV", RV, "ठहरो! ठहरो!", "*Thahro!* Thahro!", pad=.2),
 L("aag", "N", N, "बाण वन की आग जैसा फैला, यम के सैनिक गिर पड़े, और गर्जना से धरती काँप उठी!", "Baan van ki *aag* jaisa phaila, Yam ke sainik gir pade, aur garjana se *dharti* kaanp uthi!", pad=.3),
 L("end", "N", N, "अगले भाग में: रावण और यमराज का युद्ध!", "Agle bhaag mein: *Ravan aur Yamraj* ka yuddh!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, narad=1, yam=1, chetavni=1, aagman=2, narak=0, punya=0, mukti=2, hamla=3, brahma=2, ghera=3, pashupat=2, thahro=3, aag=3, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .26), (82, .16), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 233, 277, 330, 349, 440]; r = random.Random(23)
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
        if n == "hook": au.add(f, s + .5, boom(1.2), .6); wh(s + .3, .3, .8); au.add(f, s + 1.6, boom(1.0), .4)
        if n == "narad": au.add(f, s + .2, au.bell(523, 2.5), .2)
        if n == "chetavni": au.add(f, s + D * .3, boom(.8), .3)
        if n == "aagman": wh(s + .1, .4, 2.0); chime(s + D * .6, .25)
        if n == "mukti": au.add(f, s + D * .35, boom(1.2), .55); wh(s + D * .4, .3, 1.0)
        if n == "hamla": [au.add(f, s + D * e, clang(), .5) for e in (.4, .7)]
        if n == "brahma": chime(s + .3, .3)
        if n == "ghera": au.add(f, s + D * .6 + .7, boom(1.2), .55)
        if n == "pashupat": wh(s + D * .4, .3, 1.2)
        if n == "thahro": au.add(f, s + .25, boom(1.4), .6); wh(s + .6, .5, .6)
        if n == "aag": wh(s + .1, .5, 2.0); au.add(f, s + D * .6, boom(1.6), .8)
        if n == "end": au.add(f, s + .2, boom(1.4), .5); chime(s + 1.2, .25)
from hanuman import clang
if __name__ == "__main__": run("bhaag023", LINES, SH, ("RAMAYAN  |  BHAAG 23", "RAVAN YAMLOK MEIN"), mus, fx)
