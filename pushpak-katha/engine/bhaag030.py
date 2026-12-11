"""Ramayan bhaag 30 (Uttar kaand, sarg 23e): Ravan in the moon region. After Pulastya and Galava leave, Ravan rises through
the realms of the sky: the swans, the clouds, the Siddhas and Charanas, the Bhutas and Vinayakas, the Ganga whose water the
elephants led by Kumuda scatter as rain and snow, Garuda, the Seven Rishis, the sky-Ganga on the path of the sun; and far
beyond, the Moon with the stars and planets. The Moon blazes and its cold rays burn Ravan's counsellors; Prahasta, wishing
him victory, begs to leave. Ravan in anger twangs his bow and shoots at the Moon. Brahma comes at once: do not oppress the
Moon, who wishes the good of all; I give you a formula. Ravan with joined palms asks for it, to be fearless of gods and
asuras. Brahma: do not recite it daily, only when life is in danger, holding a rudraksha string; and he gives the hymn of
the hundred and eight names of Shiva, which destroys sin and gives refuge.
Script: scripts/030.md. Ravan, Prahasta, Brahma from cast/ramayan.json; the Siddhas and the counsellors are one-time
figures; the Moon is drawn as the shining moon (no face). 60 fps.
    python engine/bhaag030.py preview   -> out/preview_bhaag030.jpg
    python engine/bhaag030.py           -> out/sample_bhaag030.mp4
"""
import lab, rig
from math import radians, degrees
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, vig, embers, thump, boom, clang, GY
import factory as fa
from bhaag001 import petals, shadow_of, sit_ground
from front import front
from bhaag003 import pushpak, sparkle, lotus_seat
from bhaag006 import wgrad, cloudbank
from bhaag007 import baan
from bhaag021 import haathi
import bhaag024                       # registers the whole cast file (and ravanbow)
from bhaag023 import deck, flash
from bhaag024 import fade, fy
from bhaag029 import hans
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast: main ones from the design file; one-time ones (Siddhas, counsellors, the mystery figure) here
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Prahasta", "Brahma"): rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["ravanbow"] = fa.make(dict(BY["Ravan"], weapon="bow"))
SIDDH = []
for i in range(3):
    k = f"siddh30_{i}"; sp = fa.auto("rishi", 3001 + i, CASTF, k); rig.CAST[k] = fa.make(sp); SIDDH.append(k)
MANTRI = []
for i in range(2):
    k = f"mantri30_{i}"; sp = fa.auto("rakshas", 3011 + i, CASTF, k); sp.update(weapon="none"); rig.CAST[k] = fa.make(sp); MANTRI.append(k)
rig.CAST["purush30"] = fa.make(fa.auto("rishi", 3021, CASTF, "purush30"))

# ---------------- places, painted once (all new: the swan sky, the cloud and Siddha sky, the Ganga realm, the star road
# with the sky-Ganga, the moon region, the western ocean of the teaser)
def p_hanslok(c):
    """The first realm: a clear bright morning sky, soft white clouds far below."""
    r = random.Random(3031); wgrad(c, [(0, (70, 130, 220)), (.55, (160, 200, 245)), (.8, (250, 236, 210)), (1, (230, 210, 200))], -320, H + 320)
    glow(c, 820, 420, 260, (255, 250, 220), .5)
    cloudbank(c, r, 10, 1250, 1500, (255, 255, 255), .7); cloudbank(c, r, 12, 1550, 1950, (245, 245, 252), 1.)
def p_siddha(c):
    """The realms of the clouds and of the Siddhas: lavender-rose sky, towers of cloud."""
    r = random.Random(3032); wgrad(c, [(0, (90, 80, 170)), (.5, (210, 160, 210)), (.8, (255, 210, 200)), (1, (200, 160, 190))], -320, H + 320)
    cloudbank(c, r, 10, 200, 900, (240, 220, 245), .55)
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((225, 200, 230)))
    cloudbank(c, r, 12, 1390, 1560, (250, 236, 250), 1.); cloudbank(c, r, 12, 1600, 1900, (230, 210, 236), 1.)
def p_gangalok(c):
    """The realm of the Ganga: a pale turquoise sky, a shining river of water lying across the clouds."""
    r = random.Random(3033); wgrad(c, [(0, (40, 110, 160)), (.5, (130, 200, 220)), (.75, (220, 240, 245)), (1, (170, 200, 215))], -320, H + 320)
    cloudbank(c, r, 8, 250, 700, (230, 245, 250), .5)
    c.drawPath(smooth([(-320, 820), (200, 760), (700, 800), (W + 320, 740), (W + 320, 900), (700, 960), (200, 920), (-320, 980)]), fill((190, 235, 250), .85))
    for i in range(9): y = 800 + i * 16; c.drawPath(smooth([(-300, y + 20), (300, y - 30), (800, y + 10), (W + 300, y - 40)], False), line((255, 255, 255), 3, .5))
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((210, 225, 235)))
    cloudbank(c, r, 12, 1390, 1560, (245, 250, 255), 1.); cloudbank(c, r, 12, 1600, 1900, (220, 232, 242), 1.)
def p_tarapath(c):
    """High above: violet-blue night, many stars, the seven bright stars of the Saptarishi."""
    r = random.Random(3034); wgrad(c, [(0, (10, 8, 40)), (.55, (50, 30, 100)), (1, (30, 20, 70))], -320, H + 320)
    for i in range(170): c.drawCircle(r.uniform(-300, W + 300), r.uniform(-300, H + 300), r.uniform(1.5, 4), fill((255, 255, 240), r.uniform(.3, .9)))
    for x, y in SAPTA: c.drawCircle(x, y, 12, fill((255, 252, 230))); c.drawCircle(x, y, 26, fill((255, 240, 200), .25))
    for (x0, y0), (x1, y1) in zip(SAPTA, SAPTA[1:]): c.drawLine(x0, y0, x1, y1, line((220, 220, 255), 2, .3))
SAPTA = [(120, 300), (260, 330), (380, 390), (500, 470), (540, 620), (720, 640), (760, 470)]
def p_chandralok(c):
    """The moon region: deep blue night, stars, a silver cloud floor (the Moon itself is drawn in the shot)."""
    r = random.Random(3035); wgrad(c, [(0, (4, 8, 36)), (.55, (24, 40, 100)), (1, (20, 30, 70))], -320, H + 320)
    for i in range(160): c.drawCircle(r.uniform(-300, W + 300), r.uniform(-300, 1300), r.uniform(1.5, 4), fill((255, 255, 240), r.uniform(.3, .9)))
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((120, 135, 185)))
    cloudbank(c, r, 12, 1390, 1560, (170, 185, 225), 1.); cloudbank(c, r, 12, 1600, 1900, (140, 155, 205), 1.)
def p_samudra(c):
    """Teaser: the western ocean at sunset, a lonely rocky island."""
    r = random.Random(3036); wgrad(c, [(0, (60, 40, 90)), (.45, (240, 130, 90)), (.58, (255, 200, 120)), (.62, (40, 70, 110)), (1, (20, 40, 70))], -320, H + 320)
    glow(c, 540, 1130, 260, (255, 220, 150), .5)
    c.drawPath(smooth([(220, 1500), (330, 1280), (540, 1230), (760, 1290), (870, 1500)]), fill((70, 56, 60)))
    c.drawPath(smooth([(330, 1290), (540, 1250), (750, 1300)], False), line((150, 110, 100), 8))

# ---------------- things
def chandra(c, x, y, rr, T, blaze=0., halo=True):
    """The Moon: a big silver disc with soft craters; blaze 0..1 makes its cold rays flare out (white-blue spikes)."""
    if halo: glow(c, x, y, rr * (1.8 + .9 * blaze), (200, 225, 255), .5 + .3 * blaze)
    for i in range(16):
        if blaze <= 0: break
        q = i / 16 * 2 * pi + T * .3; L_ = rr * (.35 + .25 * sin(T * 6 + i * 1.9)) * blaze
        c.drawLine(x + cos(q) * rr * 1.05, y + sin(q) * rr * 1.05, x + cos(q) * (rr * 1.1 + L_), y + sin(q) * (rr * 1.1 + L_), line((225, 240, 255), 10, .8 * blaze))
    c.drawCircle(x, y, rr, fill(mix((236, 240, 252), (255, 255, 255), blaze)))
    for a, b, q in ((-.3, -.2, .22), (.35, .25, .16), (.1, -.45, .12), (-.15, .42, .18), (.45, -.15, .1)): c.drawCircle(x + a * rr, y + b * rr, q * rr, fill((205, 212, 232), 1 - .5 * blaze))
def frost(c, T, n, seed, x0, x1, y0, y1, a=1.):
    """Icy sparks drifting down (the burning cold of the moon rays)."""
    r = random.Random(seed)
    for i in range(n):
        ph = r.random(); x = r.uniform(x0, x1) + 30 * sin(T * 2 + i); y = y0 + (y1 - y0) * ((T * .25 + ph) % 1)
        c.drawLine(x - 9, y, x + 9, y, line((235, 245, 255), 3, .8 * a)); c.drawLine(x, y - 9, x, y + 9, line((235, 245, 255), 3, .8 * a))
def mala(c, x, y, rr, n, T, k=1., a=1.):
    """A rudraksha string: k (0..1) of n brown beads on a ring, turning slowly (an object, no glow)."""
    m = int(n * k)
    for i in range(m):
        q = i / n * 2 * pi + T * .4 - pi / 2; bx, by = x + cos(q) * rr, y + sin(q) * rr * .9
        c.drawCircle(bx, by, 11, fill((90, 40, 26), a)); c.drawCircle(bx - 3, by - 3, 4, fill((190, 110, 70), a))
    if k >= 1: c.drawCircle(x, y + rr * .9 + 18, 14, fill((240, 190, 60), a))
def skyganga(c, T, a=1.):
    """The sky-Ganga: a roaring band of light flowing along the sun's path (bright waves moving)."""
    top = lambda x: 1080 - .25 * x; c.drawPath(smooth([(-320, top(-320)), (W + 320, top(W + 320)), (W + 320, top(W + 320) + 170), (-320, top(-320) + 170)]), fill((170, 210, 255), .45 * a))
    for i in range(14):
        x = (T * 260 + i * 110) % 1500 - 300; y = top(x) + 30 + (i * 37) % 120
        c.drawPath(smooth([(x - 60, y + 10), (x, y - 10), (x + 60, y + 6)], False), line((255, 255, 255), 5, .7 * a))
def spray(c, x, y, d, T, h=300, a=1.):
    """Water thrown up from a trunk tip in an arc, falling back as rain drops and snow."""
    for i in range(10):
        u = (T * .9 + i / 10) % 1; px = x + d * 260 * u; py = y - h * 4 * u * (1 - u)
        c.drawCircle(px, py, 9 - 4 * u, fill((210, 240, 255), .85 * a))
def rain(c, T, x0, x1, y0, y1, seed, n=24, a=1.):
    r = random.Random(seed)
    for i in range(n):
        x = r.uniform(x0, x1); ph = r.random(); y = y0 + (y1 - y0) * ((T * .7 + ph) % 1)
        if i % 3: c.drawLine(x, y, x - 6, y + 30, line((200, 230, 255), 4, .7 * a))
        else: c.drawCircle(x, y, 6, fill((255, 255, 255), .9 * a))
def cloudpad(c, x, y, k=1., rgb=(250, 245, 255)):
    for dx, dy, rr in ((-90, 0, 60), (-30, -20, 70), (40, -10, 66), (100, 6, 50)): c.drawCircle(x + dx * k, y + dy * k, rr * k, fill(rgb, .95))
def volley(c, t, T, x0, y0, tx, ty, n, seed, a=1.):
    """Arrows from the bow at (x0,y0) to points around (tx,ty)."""
    r = random.Random(seed)
    for i in range(n):
        ph = r.random(); w = (t * 1.5 + ph) % 1.
        if t * 1.5 + ph > .5: baan(c, x0, y0, tx + r.uniform(-120, 120), ty + r.uniform(-120, 120), w, a)
def draw_bow(c, who, x, y, s, T, pull, d=1, mood="angry", up=0.):
    """Ravan shooting: bow arm forward (raised by up 0..1 toward the sky), string hand pulling back."""
    stand(c, who, "guard", x, T, s, d, y, weapon=True, mood=mood, a1u=88 + 30 * up, a1f=90 + 30 * up, a2u=110 - 30 * pull + 20 * up, a2f=180 - 30 * pull, head=-10 * up)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    e = 1.0; sx, sy = punchcam(t, [(e, .8), (e + 1.3, .6)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.22 + .06 * u; cam(c, z, 560, fy(z, GY + 40) - 230); bg(c, "chandralok", p_chandralok, -30 * u)
    bl = .6 + .4 * ss(t / .8)
    chandra(c, 900, 560, 230, T, bl); frost(c, T, 16, 3041, 200, 1000, 300, 1300, bl)
    pull = (t * 1.5) % 1
    draw_bow(c, "ravanbow", 470, GY + 40, 1.12, T, pull, up=.6)
    if t > .4: volley(c, t - .4, T, 650, 820, 880, 520, 6, 3042)
    flash(c, t, e, .3, (230, 240, 255)); vig(c)
def s_udaan(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .05 * u; cam(c, z, 540, 960); bg(c, "hanslok", p_hanslok, 40 * u)
    deck(c, 520, 1760 - 380 * ss(t / (D * .7)), .82, T, "hero" if t > D * .5 else "point", 0, 1, mood="happy", head=-8)
    for i in range(5): hans(c, (T * 170 + i * 270) % 1600 - 350, 420 + i * 90 + 20 * sin(T + i), 1.1 - .1 * i, T + i)
    for i, m in enumerate(SIDDH[:2]):
        a = ss((t - D * .6 - i * .3) / .5); x = (95, 985)[i]; y = 1080 + 10 * sin(T * 1.3 + i)
        fade(c, a, lambda m=m, x=x, y=y, i=i: (cloudpad(c, x, y + 10, .8), stand(c, m, "namaste", x, T + i, .45, (1, -1)[i], y, weapon=False, mood="happy", shadow=False)))
    vig(c)
def s_ganga(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .05 * u; cam(c, z, 540, 1000); bg(c, "gangalok", p_gangalok, 30 * u)
    for x, fc, k in ((170, 1, .62), (910, -1, .62)):           # haathi(d) draws the trunk toward -d: fc = side it faces
        haathi(c, x, GY + 40, k, T * .4, -fc, (200, 150, 60))
        spray(c, x + fc * 330 * k, GY + 40 - 20 * k, fc, T + x, 380)
    rain(c, T, 100, 980, 500, 1350, 3043, 30, ss(t / .6))
    deck(c, 540, 1080 + 10 * sin(T), .5, T, "stand", 0, 1, mood="n")
    vig(c)
def s_sapta(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .05 * u; cam(c, z, 540, 960); bg(c, "tarapath", p_tarapath, 30 - 60 * u)
    tw = .5 + .5 * sin(T * 3)
    for x, y in SAPTA: c.drawCircle(x, y, 30 + 10 * tw, fill((255, 240, 200), .18))
    skyganga(c, T)
    x = -200 + 1300 * ss(t / D)
    deck(c, x, 1450 - 260 * ss(t / D), .78, T, "point" if t < D * .5 else "hero", 0, 1, mood="happy", head=-12, tilt=-6)
    sparkle(c, T, 10, 3044, 100, 1000, 300, 1200); vig(c)
def s_chandra(c, t, D, tk, T):
    u = ss(t / D); z = .95 + .1 * u; cam(c, z, 540, 900 + 40 * u); bg(c, "chandralok", p_chandralok, -40 * u)
    chandra(c, 540, 640, 330, T, 0.)
    for i, (rgb, rr) in enumerate((((255, 160, 90), 560), ((150, 200, 255), 470), ((255, 220, 120), 640))):  # planets around the moon
        q = T * (.25 + .08 * i) + i * 2.1; c.drawCircle(540 + cos(q) * rr, 640 + sin(q) * rr * .45, 18 + 6 * i, fill(rgb))
    deck(c, 540, 1700 - 200 * ss(t / D), .6 + .2 * u, T, "hero", 0, 1, mood="happy", head=-14)
    vig(c)
def s_jalan(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.5, .6)], amp=8); c.translate(sx, sy)
    u = ss(t / D); z = 1.05 + .05 * u; cam(c, z, 540, fy(z) - 40); bg(c, "chandralok", p_chandralok, 20 * u)
    bl = ss((t - .3) / .8); chandra(c, 860, 420, 240, T, bl)
    for i, (m, x, s) in enumerate(zip(MANTRI + ["prahasta"], (870, 600, 290), (.8, .8, .98))):
        st = (t * 1.2 + i * .4) % 1 < .5
        stand(c, m, "block" if st else "stagger", x, T + i * .4, s, 1, GY + 30 - 40 * (i < 2), weapon=False, mood="sad")
    frost(c, T, 24, 3045, 100, 1080, 300, 1400, bl); vig(c)
def s_prahast(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .05 * u; cam(c, z, 560, fy(z, GY + 40) - 150); bg(c, "chandralok", p_chandralok, 20 * u)
    chandra(c, 860, 620, 200, T, .7, halo=False); frost(c, T, 14, 3046, 300, 1000, 500, 1300, .8)
    k = ss((t - D * .35) / .3)
    stand(c, "prahasta", "namaste" if k < .5 else "talk", 600, T, 1.08, -1, GY + 40, weapon=False, mood="sad", talk=tk.get("PR", 0), head=4 * sin(T * 1.5))
    vig(c)
def s_baan(c, t, D, tk, T):
    e = D * .55
    if t < e:
        sx, sy = punchcam(t, [(.4, .7)], amp=10); c.translate(sx, sy)
        u = ss(t / e); z = 1.12 + .06 * u; cam(c, z, 540, fy(z, GY + 40) - 160); bg(c, "chandralok", p_chandralok, -20 * u)
        chandra(c, 860, 500, 220, T, .5); volley(c, t, T, 560, 860, 840, 520, 8, 3047)
        draw_bow(c, "ravanbow", 330, GY + 40, 1.1, T, (t * 1.6) % 1, up=.6)
    else:
        br = ss((t - e) / .9); z = 1.1 + .06 * ss((t - e) / (D - e)); cam(c, z, 540, fy(z) - 120); bg(c, "chandralok", p_chandralok, 40)
        chandra(c, 540, 700, 300, T, 0., halo=False)
        yb = 1100 + 200 * br
        fade(c, br, lambda: (lotus_seat(c, 540, yb + 10, .85, T), stand(c, "brahma", "stand", 540, T, .9, -1, yb, weapon=True, a1u=110, a1f=150, shadow=False)))
        petals(c, T, 10, 3051)
        flash(c, t, e, .4, (255, 245, 220))
    vig(c)
def s_brahma(c, t, D, tk, T):
    u = ss(t / D); z = 1.42 + .06 * u; cam(c, z, 580, fy(z, GY + 20) - 150); bg(c, "chandralok", p_chandralok, -20 * u)
    stand(c, "brahma", "talk", 640, T, 1.0, -1, GY + 10, talk=tk.get("BR", 0), weapon=True, a1u=110 + 20 * sin(T * 2), a1f=150, shadow=False); lotus_seat(c, 640, GY + 20, .9, T)
    sparkle(c, T, 8, 3048, 300, 900, 500, 1100); vig(c)
def s_ravan(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .05 * u; cam(c, z, 520, fy(z, GY + 40) - 150); bg(c, "chandralok", p_chandralok, 20 * u)
    k = ss((t - .3) / .5)
    stand(c, "ravan", "guard" if k < .5 else "namaste", 470, T, 1.08, 1, GY + 40, weapon=k < .5, mood="n", talk=tk.get("RV", 0), head=6 * k + 3 * sin(T * 1.4))
    petals(c, T, 10, 3049); vig(c)
def s_maala(c, t, D, tk, T):
    u = ss(t / D); z = 1.35 + .06 * u; cam(c, z, 560, fy(z, GY + 20) - 150); bg(c, "chandralok", p_chandralok, -30 * u)
    stand(c, "brahma", "talk", 720, T, 1.0, -1, GY + 10, talk=tk.get("BR", 0), weapon=True, a1u=110 + 20 * sin(T * 2), a1f=150, shadow=False); lotus_seat(c, 720, GY + 20, .9, T)
    mala(c, 370, 900 + 14 * sin(T * 1.5), 120, 36, T, ss((t - .3) / 1.4))
    vig(c)
def s_shiv(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .05 * u; cam(c, z, 540, fy(z) - 90); bg(c, "chandralok", p_chandralok, 20 * u)
    stand(c, "brahma", "stand", 850, T, .62, -1, GY - 40, weapon=True, a1u=60 + 10 * sin(T * 2), a1f=100, shadow=False); lotus_seat(c, 850, GY - 30, .58, T)
    stand(c, "ravan", "namaste", 220, T, .85, 1, GY + 30, weapon=False, mood="happy", head=-6)
    mala(c, 560, 600, 170, 108, T, ss((t - .2) / (D * .7)), .95)
    petals(c, T, 14, 3050); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .08 * u; cam(c, z, 540, 1050); bg(c, "samudra", p_samudra, -30 * u)
    for i in range(10):
        x = (T * 60 + i * 160) % 1500 - 200; y = 1520 + (i % 4) * 90
        c.drawPath(smooth([(x - 70, y + 10), (x, y - 14), (x + 70, y + 10)], False), line((200, 220, 240), 5, .6))
    a = ss((t - .4) / 1.0)
    fade(c, a, lambda: shadow_of(c, lambda: front(c, "purush30", 540, sit_ground(.9, 1250), .9, T, sit=1, arms="knees", shadow=False), (60, 40, 30), .95, (255, 220, 120)))
    deck(c, 40 + 170 * ss(t / D), 1100, .5, T, "point", 0, 1, mood="angry")
    vig(c)

N, RV, PR, BR = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "+0%", "-28Hz"), (M, "-12%", "-12Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "चन्द्रमा की ठंडी किरणें आग बन गईं, और रावण ने चन्द्रमा पर ही बाण चला दिए!", "Chandrama ki *thandi kirnein* aag ban gayin, aur Ravan ne *Chandrama* par hi baan chala diye!", pad=.2),
 L("udaan", "N", N, "मान्धाता से मेल के बाद रावण ऊपर उठा, हंसों, बादलों और सिद्धों के लोक पार करता।", "Mandhata se mel ke baad Ravan *upar* utha, hanson, baadalon aur *Siddhon* ke lok paar karta.", pad=.2),
 L("ganga", "N", N, "गंगा के लोक में कुमुद जैसे हाथी जल उछालते हैं, जिससे वर्षा और बर्फ़ बनती है।", "*Ganga* ke lok mein Kumud jaise *haathi* jal uchhaalte hain, jisse *varsha* aur barf banti hai.", pad=.2),
 L("sapta", "N", N, "फिर गरुड़ और सप्तर्षियों के लोक, और सूरज के मार्ग पर गरजती आकाश-गंगा।", "Phir Garud aur *Saptarishiyon* ke lok, aur suraj ke maarg par garajti *aakaash-Ganga.*", pad=.2),
 L("chandra", "N", N, "और उससे भी अस्सी हज़ार योजन ऊपर, तारों और ग्रहों से घिरा चन्द्रलोक!", "Aur usse bhi *assi hazaar yojan* upar, taaron aur grahon se ghira *Chandralok!*", pad=.2),
 L("jalan", "N", N, "पर रावण को देखते ही चन्द्रमा धधक उठा। उसकी ठंडी किरणें मंत्रियों को जलाने लगीं।", "Par Ravan ko dekhte hi Chandrama *dhadhak* utha. Uski thandi kirnein *mantriyon* ko jalaane lagin.", pad=.2),
 L("prahast", "PR", PR, "महाराज, जय हो! पर यहाँ से चलिए, इन ठंडी किरणों में आग जैसी जलन है!", "Maharaj, *jay* ho! Par yahan se chaliye, in thandi kirnon mein *aag jaisi jalan* hai!", pad=.2),
 L("baan", "N", N, "क्रोध में रावण ने चन्द्रमा पर बाण बरसाए। तभी वहाँ ब्रह्मा जी आ पहुँचे।", "Krodh mein Ravan ne Chandrama par *baan* barsaaye. Tabhi wahan *Brahma ji* aa pahunche.", pad=.2),
 L("brahma", "BR", BR, "रावण, चन्द्रमा को पीड़ा मत दो, ये सबका भला चाहते हैं। मैं तुम्हें एक मंत्र देता हूँ।", "Ravan, Chandrama ko *peeda mat do*, ye sabka bhala chaahte hain. Main tumhe ek *mantra* deta hoon.", pad=.2),
 L("ravan", "RV", RV, "प्रभु, वह मंत्र दीजिए, जिससे मैं देवताओं से निडर हो जाऊँ!", "Prabhu, woh mantra dijiye, jisse main *devtaon* se *nidar* ho jaoon!", pad=.2),
 L("maala", "BR", BR, "इसे रोज़ मत जपना, केवल प्राण संकट में, रुद्राक्ष की माला लेकर।", "Ise roz mat japna, keval *praan sankat* mein, *Rudraksh ki maala* lekar.", pad=.2),
 L("shiv", "N", N, "और ब्रह्मा जी ने उसे शिव जी के एक सौ आठ नामों की स्तुति दी, जो शरण देती है।", "Aur Brahma ji ne use *Shiv ji* ke ek sau aath *naamon* ki stuti di, jo sharan deti hai.", pad=.3),
 L("end", "N", N, "अगले भाग में: एक तेजस्वी महापुरुष, जिसने एक ही वार में रावण को गिरा दिया!", "Agle bhaag mein: ek tejasvi *Mahapurush*, jisne ek hi vaar mein Ravan ko *gira diya!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, udaan=1, ganga=1, sapta=2, chandra=2, jalan=3, prahast=1, baan=3, brahma=1, ravan=1, maala=0, shiv=0, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.5, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .11 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(30)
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
        if n == "hook": [wh(s + .5 + i * .66, .25, .3) for i in range(int(D / .66))]; au.add(f, s + 1.0, boom(1.0), .4)
        if n == "udaan": wh(s + .2, .25, 1.2)
        if n == "ganga": wh(s + .3, .15, 2.0)
        if n == "chandra": chime(s + .3, .22)
        if n == "jalan": au.add(f, s + .5, boom(1.2), .4); wh(s + .4, .2, 1.5)
        if n == "baan": au.add(f, s + .2, clang(), .25); [wh(s + .3 + i * .6, .2, .3) for i in range(int(D * .7 / .6))]; au.add(f, s + D * .62, au.sweep(300, 1200, 1.6, 3), .3)
        if n == "brahma": au.add(f, s + .2, au.bell(660, 2.5), .25)
        if n == "maala": chime(s + .4, .2)
        if n == "shiv": au.add(f, s + .3, au.bell(523, 3.0), .3); chime(s + 2.0, .18)
        if n == "end": wh(s + .2, .3, 1.5); au.add(f, s + 1.2, boom(1.4), .4)
if __name__ == "__main__": run("bhaag030", LINES, SH, ("RAMAYAN  |  BHAAG 30", "RAVAN CHANDRALOK MEIN"), mus, fx)
