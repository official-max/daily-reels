"""Ramayan bhaag 54 (Uttar kaand, sarg 37f, first half): Ravan ranges the earth challenging the strong; he sees Narada
returning from Brahmaloka "like unto a second sun, passing through the clouds", and with joined palms asks where the
most powerful beings live. Narada: a large island in the Milky Ocean, people of enormous stature, effulgent as the
moon's beams, arms like iron bars; they worship Narayana with their whole being and so dwell on Sveta-dvipa. Ravan:
"I will enter into conflict with these people!" On the way the Pushpaka is tossed about like a straw by adverse winds;
the counsellors: "we are overcome by fear ... how then shall we be able to fight?" and flee in all directions. Ravan
sends the car away and, assuming a terrible form, enters the island alone. (Second half, bhaag 55: the women of the
island and Narad's laughter.)
Script: scripts/054.md. Ravan and Narad from the cast (unchanged); counsellors, warriors and the island women are
nameless (factory / one-off spec). 60 fps.
    python engine/bhaag054.py preview   -> out/preview_bhaag054.jpg
    python engine/bhaag054.py           -> out/sample_bhaag054.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, embers, GY, clouds
import factory as fa
from front import front
import bhaag021                      # registers Narad's veena (fa.WEAPONS["veena"])
from bhaag001 import petals
from bhaag003 import pushpak
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Narad"): rig.CAST[n.lower()] = fa.make(BY[n])
def _minor(key, kind, seed, weapon=False, **upd):
    sp = fa.auto(kind, seed, CASTF, key); sp.update(upd); p = fa.make(sp)
    if not weapon: p["weapon"] = None
    rig.CAST[key] = p
_minor("mantri", "rakshas", 5401, cloth=[120, 40, 90], edge=[230, 200, 120])
_minor("mantri2", "rakshas", 5402, cloth=[60, 90, 60], edge=[200, 200, 210])
_minor("yoddha", "rakshas", 5403, weapon=True)
_minor("yoddha2", "rakshas", 5404, weapon=True)
for i, (cl, jw) in enumerate((([250, 250, 255], [180, 210, 255]), ([255, 248, 236], [255, 214, 120]))):
    rig.CAST[f"stri{i}"] = fa.make(dict(name=f"Shvet-dweep stri {i}", kind="human", sex="f", age="young", skin=[252, 246, 238],
        hair="braid", hair_rgb=[40, 34, 60], crown="tiara", tilak="dot", eyes="kind", top="blouse", lower="saree",
        cloth=cl, edge=[200, 220, 255], jewel=jw, weapon="none", pose="stand", size=1.0)); rig.CAST[f"stri{i}"]["weapon"] = None

# ---------------- places, painted once (all new)
def p_dharti(c):
    """A dusty plain at a hard yellow noon: rocky hills, cracked brown earth (Ravan's march of conquest)."""
    r = random.Random(5401); wgrad(c, [(0, (150, 170, 200)), (.5, (240, 214, 160)), (1, (200, 150, 90))], -320, H + 320)
    mountains(c, r, 1150, 300, (150, 110, 80), False); mountains(c, r, 1300, 200, (120, 84, 60), False)
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((170, 124, 80)))
    for i in range(16):
        x, y = r.uniform(-300, 1380), r.uniform(1450, 2300)
        c.drawPath(poly([(x, y), (x + r.uniform(-60, 60), y + 30), (x + r.uniform(-90, 90), y + 50)]), line((120, 84, 56), 4, .7))
    for i in range(8): shape(c, oval(r.uniform(-300, 1380), r.uniform(1460, 2200), r.uniform(30, 80), r.uniform(14, 26)), (140, 100, 70), 3)
def p_megh(c):
    """High above the clouds at morning: deep blue top, peach light low, a white sea of clouds."""
    r = random.Random(5402); wgrad(c, [(0, (40, 80, 170)), (.5, (150, 190, 240)), (.8, (255, 220, 190)), (1, (255, 236, 220))], -320, H + 320)
    cloudbank(c, r, 8, 700, 1000, (255, 255, 255), .55, .7, 1.3)
    cloudbank(c, r, 14, 1350, 1700, (255, 250, 245), .95, 1.0, 1.8)
    c.drawRect(R(-320, 1650, W + 320, H + 320), fill((250, 244, 240)))
    cloudbank(c, r, 10, 1750, 2200, (235, 230, 240), .9, 1.0, 1.7)
def p_kshir(c):
    """The Milky Ocean at dawn: violet-blue sky, a pale milky sea; far out the white island with gold-topped towers."""
    r = random.Random(5403); wgrad(c, [(0, (50, 50, 120)), (.4, (150, 130, 200)), (.55, (250, 200, 190)), (.6, (200, 210, 235)), (1, (170, 180, 215))], -320, H + 320)
    c.drawRect(R(-320, 1150, W + 320, H + 320), fill((206, 214, 236)))
    glow(c, 640, 1100, 420, (255, 250, 220), .6)
    isl = smooth([(240, 1170), (380, 1070), (560, 1030), (740, 1050), (900, 1110), (1040, 1170)]); shape(c, isl, (255, 255, 255), 5)
    for x, h in ((430, 130), (520, 200), (620, 250), (720, 180), (820, 120)):
        shape(c, poly([(x - 26, 1080), (x - 26, 1060 - h), (x + 26, 1060 - h), (x + 26, 1080)]), (250, 250, 255), 4)
        shape(c, smooth([(x - 34, 1060 - h), (x, 1010 - h), (x + 34, 1060 - h)]), (255, 210, 80), 4)
    for i in range(26):
        y = r.uniform(1200, 2300); x = r.uniform(-300, 1380); w = r.uniform(60, 200) * (y / 1600)
        c.drawLine(x - w, y, x + w, y, line((255, 255, 255), 6, .8))
def p_toofan(c):
    """A storm over the Milky Ocean: violet-grey sky, torn clouds, white-capped waves, lightning-pale light."""
    r = random.Random(5404); wgrad(c, [(0, (40, 36, 70)), (.5, (110, 110, 150)), (.75, (180, 186, 210)), (1, (90, 96, 130))], -320, H + 320)
    for i in range(7): cloudbank(c, r, 2, 150 + i * 120, 220 + i * 120, (70, 66, 100), .6, .9, 1.6)
    c.drawRect(R(-320, 1500, W + 320, H + 320), fill((150, 160, 190)))
    for i in range(30):
        y = r.uniform(1520, 2300); x = r.uniform(-300, 1380); w = r.uniform(60, 160)
        c.drawPath(smooth([(x - w, y), (x, y - 30), (x + w, y)], False), line((240, 244, 255), 7, .8))
def p_tat(c):
    """The shore of Sveta-dvipa: white sand, white trees with pale blossoms, a moonlit sky (the island, close)."""
    r = random.Random(5405); wgrad(c, [(0, (60, 70, 130)), (.5, (180, 190, 230)), (1, (240, 240, 250))], -320, H + 320)
    glow(c, 820, 500, 300, (255, 255, 240), .5); c.drawCircle(820, 500, 90, fill((255, 255, 245)))
    for x in (-150, 80, 980, 1220):
        c.drawLine(x, 1420, x + 20, 900, line((230, 230, 240), 34))
        for k in range(6): c.drawCircle(x + 20 + r.uniform(-140, 140), 900 + r.uniform(-120, 60), r.uniform(70, 110), fill((236, 238, 255), .9))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((246, 244, 238)))
    for i in range(14): shape(c, oval(r.uniform(-300, 1380), r.uniform(1460, 2200), r.uniform(30, 90), r.uniform(10, 24)), (226, 222, 214), 2)

# ---------------- things
G = GY + 40
def winds(c, T, n=12, a=.45, rgb=(255, 255, 255), v=1.4):
    """Wind streaks (screen space) racing right to left."""
    c.save(); c.resetMatrix()
    for i in range(n):
        q = (T * v + i * .083) % 1; yy = 260 + i * 150 + 40 * sin(i * 3); xx = 1400 - 2100 * q
        c.drawLine(xx, yy, xx + 320, yy - 20, line(rgb, 9, a * sin(pi * q)))
    c.restore()
def cloud(c, x, y, k=1., a=.95):
    for i in range(5): c.drawCircle(x + (i - 2) * 70 * k, y + 30 * k - (2 - abs(i - 2)) * 16 * k, 90 * k, fill((255, 255, 255), a))
def clouds_by(c, T, sp=900, y0=1300, y1=1900, seed=5490, n=6, a=.8):
    r = random.Random(seed)
    for i in range(n):
        cx = (r.uniform(0, 1900) - T * sp) % 1900 - 400; cy = r.uniform(y0, y1)
        for q in range(-2, 3): c.drawCircle(cx + q * 70, cy - (2 - abs(q)) * 22, 80, fill((255, 255, 255), a))
def deck(c, xp, yp, k, T, tilt=0., crew=True, rmood="angry", rhead=0., scared=0.):
    """Pushpak with Ravan (and two counsellors) standing on its deck; the whole car rotates by tilt around its middle."""
    c.save(); c.translate(xp, yp - 250 * k); c.rotate(tilt); c.translate(-xp, -(yp - 250 * k))
    pushpak(c, xp, yp, k, T)
    yy = yp + 10 * sin(T * 2) - 60 * k
    if crew:
        stand(c, "mantri", "block" if scared > .5 else "stand", xp - 250 * k, T, .85 * k, 1, yy, weapon=False, mood="sad" if scared > .5 else "n", head=-10 * scared + 3 * sin(T * 2), shadow=False)
        stand(c, "mantri2", "block" if scared > .5 else "stand", xp + 260 * k, T + 1, .85 * k, -1, yy, weapon=False, mood="sad" if scared > .5 else "n", head=-10 * scared + 3 * sin(T * 2.3), shadow=False)
    stand(c, "ravan", "hero", xp, T, 1.15 * k, 1, yy, weapon=False, mood=rmood, head=rhead, shadow=False)
    c.restore()

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Storm over the Milky Ocean: Ravan big, facing us (face below the hook text); behind him his rakshasas run off
    to both sides and the Pushpak flies away; wind streaks."""
    u = ss(t / D); z = 1.04 + .12 * u; sx = 8 * sin(T * 23) * (1 - u); c.translate(sx, 0)
    cam(c, z, 540, hy(z, G - 840, 680)); bg(c, "toofan", p_toofan, -40 * u, -30 * u)
    pushpak(c, 860 + 220 * u, 820 - 160 * u, .34, T, tilt=-14 + 8 * sin(T * 3))
    walk(c, "mantri", 200, -300, t, 0, D * .9, .62, -1, G - 220, A=50, mood="sad", head=-14)
    walk(c, "mantri2", 880, 1380, t, 0, D, .62, 1, G - 230, A=50, mood="sad", head=-14)
    g = ss((t - .4) / .8)
    front(c, "ravan", 540, G + 6 * sin(T * 1.5), 1.12, T, sit=0, arms=("rest", "talk", g), mood="angry", shadow=False)
    winds(c, T, 12, .5)
    vig(c)
def s_digvijay(c, t, D, tk, T):
    """A dusty plain: Ravan marches on, two rakshasa warriors behind him; dust; he raises his fist (challenge)."""
    u = ss(t / D); z = 1.1; cam(c, z, 300 + 300 * u, hy(z, G - 860, 520)); bg(c, "dharti", p_dharti, -60 * u)
    walk(c, "yoddha", -200, 300, t, 0, D * .8, .86, 1, G - 70, A=40, mood="angry", head=4)
    walk(c, "yoddha2", -360, 140, t, .2, D * .85, .86, 1, G - 90, A=40, mood="angry", head=2)
    k = ss((t - D * .75) / .4)
    if t < D * .75: walk(c, "ravan", 80, 640, t, 0, D * .75, 1.06, 1, G + 20, A=40, mood="angry", head=6)
    else: stand(c, "ravan", "hero", 640, T, 1.06, 1, G + 20, weapon=False, mood="angry", a1u=52 + 90 * k, a1f=98 + 60 * k, head=-6 * k)
    dust(c, 500 + 160 * u, G + 20, (t % 1.2), 10, 260, seed=54)
    vig(c)
def s_narad(c, t, D, tk, T):
    """Above the clouds: Narad on a cloud glides in, shining like a second sun; then Ravan, big, looks up at him."""
    cut = D * .55
    if t < cut:
        u = ss(t / cut); z = 1.15 + .1 * u; cam(c, z, 540, hy(z, G - 900, 560)); bg(c, "megh", p_megh, -50 * u)
        x = 900 - 360 * ss(t / (cut * .8)); y = G - 60 + 12 * sin(T * 1.4)
        glow(c, x, y - 420, 520 + 30 * sin(T * 2), (255, 236, 160), .6 * ss(t / .5) + .2)
        cloud(c, x, y, 1.3)
        stand(c, "narad", "talk", x, T, 1.08, -1, y, weapon=True, mood="happy", head=4 + 4 * sin(T * 1.7), a1u=50 + 8 * sin(T * 5), a1f=100 + 10 * sin(T * 5), shadow=False)
        clouds_by(c, T, 260, 1600, 1900, 5491, 5)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.08 + .06 * u; cam(c, z, 540, hy(z, G - 900, 500)); bg(c, "megh", p_megh, 30)
        y = G - 160 + 12 * sin(T * 1.4); cloud(c, 860, y, 1.1)
        stand(c, "narad", "stand", 860, T, .95, -1, y, weapon=True, mood="happy", head=6 + 4 * sin(T * 1.7), shadow=False)
        k = ss((t2 - .4) / .6)
        stand(c, "ravan", "namaste" if k > .5 else "stand", 360, T, .95, 1, G + 30, weapon=False, mood="happy" if k > .5 else "n", head=-10 + 3 * sin(T * 1.3), shadow=False)
        clouds_by(c, T, 260, 1700, 1950, 5492, 5)
    vig(c)
def s_prashn(c, t, D, tk, T):
    """Close two-shot above the clouds: Ravan, palms joined, then talking with his hand; Narad listens and nods."""
    u = ss(t / D); z = 1.14 + .06 * u; cam(c, z, 560, hy(z, G - 900, 470)); bg(c, "megh", p_megh, 20 - 30 * u)
    y = G - 120 + 10 * sin(T * 1.4); cloud(c, 920, y, 1.1)
    stand(c, "narad", "stand", 920, T, .98, -1, y, weapon=True, mood="happy", head=8 + 7 * sin(T * 2.1), shadow=False)
    if t < 1.2: stand(c, "ravan", "namaste", 370, T, 1.0, 1, G + 30, weapon=False, mood="happy", head=-6, shadow=False)
    else: stand(c, "ravan", "talk", 370, T, 1.0, 1, G + 30, weapon=False, talk=tk.get("RV", 0), mood="angry" if t > D * .7 else "happy", head=-6 + 3 * sin(T * 1.3), a1u=50, a1f=110, shadow=False)
    clouds_by(c, T, 200, 1750, 1950, 5493, 4)
    vig(c)
def s_dweep(c, t, D, tk, T):
    """Narad, close, tells of the island; then the Milky Ocean with the shining white island far out."""
    cut = D * .5
    if t < cut:
        u = ss(t / cut); z = 1.5 + .06 * u; cam(c, z, 600, hy(z, G - 900, 470)); bg(c, "megh", p_megh, -40)
        y = G - 40 + 10 * sin(T * 1.4); cloud(c, 600, y, 1.2)
        stand(c, "narad", "talk", 600, T, 1.1, -1, y, weapon=True, talk=tk.get("NR", 0), mood="happy", head=2 + 3 * sin(T * 1.5), a1u=50, a1f=110, shadow=False)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.0 + .25 * u; cam(c, z, 600, 1100 - 40 * u); bg(c, "kshir", p_kshir, 0, 0)
        glow(c, 640, 1060, 340 + 40 * sin(T * 2), (255, 255, 230), .35)
        r = random.Random(5410)
        for i in range(18):
            x = (r.uniform(-300, 1400) - T * 40) % 1700 - 300; yy = r.uniform(1220, 2100)
            c.drawLine(x - 50, yy, x + 50, yy, line((255, 255, 255), 6, .5 + .4 * sin(T * 3 + i)))
    vig(c)
def s_bhakti(c, t, D, tk, T):
    """Narad smiles and speaks of their devotion to Narayan, petals drift; Ravan, close in front, listens amazed."""
    u = ss(t / D); z = 1.14 + .06 * u; cam(c, z, 560, hy(z, G - 900, 480)); bg(c, "megh", p_megh, -20 + 30 * u)
    y = G - 110 + 10 * sin(T * 1.4); cloud(c, 910, y, 1.15)
    stand(c, "narad", "talk", 910, T, 1.0, -1, y, weapon=True, talk=tk.get("NR", 0), mood="happy", head=4 + 3 * sin(T * 1.5), a1u=48, a1f=108, shadow=False)
    k = ss((t - D * .5) / .6)
    stand(c, "ravan", "stand", 360, T, 1.0, 1, G + 30, weapon=False, mood="n" if k < .5 else "angry", head=-8 + 6 * sin(T * 1.1) - 6 * k, lean=-4 + 2 * k, shadow=False)
    petals(c, T, 18, 5404)
    vig(c)
def s_aandhi(c, t, D, tk, T):
    """The Pushpak flies over the Milky Ocean; then the storm hits: the car is tossed about like a straw."""
    cut = D * .35
    if t < cut:
        u = ss(t / cut); z = 1.0; cam(c, z, 540, 1050); bg(c, "kshir", p_kshir, -100 * u, 30 * u)
        deck(c, 420 + 200 * u, 1460, 1.0, T, tilt=-3, rmood="angry", rhead=-4)
        clouds_by(c, T, 700, 1600, 1950, 5494, 5, .7)
    else:
        t2 = t - cut; sh = ss(t2 / .5)
        sx, sy = 14 * sh * sin(T * 31), 10 * sh * sin(T * 27); c.translate(sx, sy)
        z = 1.05; cam(c, z, 540, 1050); bg(c, "toofan", p_toofan, -30 * sin(T), 20 * sin(T * 1.3))
        tilt = sh * (24 * sin(t2 * 3.2) + 8 * sin(t2 * 7.1)); x = 540 + 160 * sin(t2 * 2.1) * sh; y = 1440 + 120 * sin(t2 * 2.7) * sh
        deck(c, x, y, .95, T, tilt=tilt, rmood="angry", rhead=-6, scared=sh)
        winds(c, T, 14, .6, v=2.2)
        r = random.Random(5420)
        c.save(); c.resetMatrix()
        for i in range(12):   # leaves and spray flying
            px = (r.uniform(0, 1400) - T * 1300 * r.uniform(.8, 1.3)) % 1500 - 200; py = r.uniform(300, 1700) + 40 * sin(T * 4 + i)
            c.drawCircle(px, py, r.uniform(6, 12), fill((240, 244, 255), .8))
        c.restore()
    vig(c)
def s_mantri(c, t, D, tk, T):
    """Close on the frightened counsellor on the tossing deck, leaning back from the wind; the other clings behind."""
    u = ss(t / D); rot = 6 * sin(T * 3.1) + 3 * sin(T * 7)
    c.translate(10 * sin(T * 29), 6 * sin(T * 23))
    z = 1.45 + .06 * u; cam(c, z, 560, hy(z, G - 900, 470))
    c.rotate(rot * .4); bg(c, "toofan", p_toofan, 40 * sin(T * 1.2), 0)
    c.save(); c.translate(540, G + 260); c.rotate(rot); c.translate(-540, -(G + 260))
    pushpak(c, 540, G + 380, 1.4, T)
    stand(c, "mantri2", "block", 860, T, 1.0, -1, G + 20, weapon=False, mood="sad", head=-12 + 4 * sin(T * 3), shadow=False)
    stand(c, "mantri", "talk", 400, T, 1.12, 1, G + 30, weapon=False, talk=tk.get("MT", 0), mood="sad", head=-6 + 4 * sin(T * 2.6), lean=-10 + 3 * sin(T * 3), a1u=60, a1f=118, shadow=False)
    c.restore()
    winds(c, T, 12, .55, v=2.2)
    vig(c)
def s_bhaage(c, t, D, tk, T):
    """Payoff: the rakshasas run off to both sides, the Pushpak flies away; Ravan grows into a terrible form and
    walks onto the white shore alone."""
    cut = D * .42
    if t < cut:
        u = ss(t / cut); z = 1.08; cam(c, z, 540, hy(z, G - 840, 640)); bg(c, "toofan", p_toofan, -20 * u)
        pushpak(c, 760 + 400 * u, 960 - 380 * u, .4 - .14 * u, T, tilt=-10)
        walk(c, "mantri", 420, -300, t, 0, cut * .9, .7, -1, G - 200, A=55, mood="sad", head=-14)
        walk(c, "mantri2", 660, 1380, t, .1, cut, .7, 1, G - 210, A=55, mood="sad", head=-14)
        walk(c, "yoddha", 300, -340, t, .2, cut, .66, -1, G - 240, A=55, mood="sad", head=-14)
        front(c, "ravan", 540, G + 10, 1.1, T, sit=0, arms=("rest", "talk", ss((t - .5) / .6)), mood="angry", shadow=False)
        winds(c, T, 10, .45)
    else:
        t2 = t - cut; D2 = D - cut; u = ss(t2 / D2); g = ss(t2 / 1.2); s = 1.0 + .2 * g
        z = 1.08 + .06 * u; cam(c, z, 600 + 160 * u, hy(z, G - 900, 520)); bg(c, "tat", p_tat, -60 * u)
        glow(c, 500 + 260 * ss((t2 - .8) / (D2 - .8)), G - 470 * s, 460 + 30 * sin(T * 3), (150, 30, 60), .55 * g)
        walk(c, "ravan", 500, 760, t2, .8, D2, s, 1, G + 30, A=40, mood="angry", head=-4)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: on the white shore Ravan stands alone; two tall shining women of the island come up to him, smiling."""
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 620, hy(z, G - 1000, 520)); bg(c, "tat", p_tat, 40 - 30 * u)
    k = ss((t - 1.4) / .6)
    stand(c, "ravan", "stand", 470, T, .86, 1, G + 40, weapon=False, mood="angry" if k < .5 else "n", head=4 - 20 * k + 3 * sin(T * 1.3), lean=-6 * k, a1u=30 + 30 * k, a1f=90)
    walk(c, "stri0", 1300, 860, t, 0, 2.2, 1.16, -1, G + 20, A=34, mood="happy", head=6)
    walk(c, "stri1", 1500, 1040, t, .3, 2.6, 1.12, -1, G + 10, A=34, mood="happy", head=4)
    petals(c, T, 10, 5405)
    vig(c)

N = (S, "+2%", "+0Hz"); RV = (M, "+4%", "-22Hz"); NR = (M, "+0%", "+9Hz"); MT = (M, "+12%", "-26Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+4Hz"), "रावण के अपने राक्षस, उसे अकेला छोड़कर क्यों भाग गए?", "Ravan ke apne *rakshas*, use akela chhodkar *kyon* bhaag gaye?", pad=.12),
 L("digvijay", "N", (S, "+8%", "+0Hz"), "लंका का राजा रावण, हर बलवान को ललकारता, पूरी धरती पर घूम रहा था।", "Lanka ka raja Ravan, har *balwaan* ko lalkaarta, poori *dharti* par ghoom raha tha.", pad=.12),
 L("narad", "N", (S, "-6%", "+2Hz"), "तभी बादलों में, दूसरे सूर्य जैसे चमकते देवर्षि नारद दिखे।", "Tabhi badalon mein, doosre *surya* jaise chamakte Devarshi *Narad* dikhe.", pad=.12),
 L("prashn", "RV", RV, "देवर्षि, बताइए, सबसे बलवान लोग कहाँ रहते हैं? मैं उनसे लड़ूँगा!", "Devarshi, bataiye, sabse *balwaan* log kahan rehte hain? Main unse *ladunga*!", pad=.12),
 L("dweep", "NR", (M, "+2%", "+9Hz"), "क्षीर सागर के द्वीप पर! वहाँ के लोग विशाल हैं, चाँद जैसे उजले, भुजाएँ लोहे जैसी!", "*Ksheer sagar* ke dweep par! Wahan ke log vishaal hain, chaand jaise ujle, bhujaayen *lohe* jaisi!", pad=.12, pre=.3),
 L("bhakti", "NR", (M, "+0%", "+9Hz"), "वे नारायण के परम भक्त हैं। इसी भक्ति से उन्हें श्वेतद्वीप मिला है।", "Woh *Narayan* ke param bhakt hain. Isi bhakti se unhe *Shvet-dweep* mila hai.", pad=.12),
 L("aandhi", "N", (S, "+12%", "+2Hz"), "रावण युद्ध के लिए चल पड़ा। पर वहाँ की प्रचंड आँधी ने पुष्पक को तिनके की तरह उछाल दिया!", "Ravan yuddh ke liye chal pada. Par wahan ki prachand *aandhi* ne Pushpak ko *tinke* ki tarah uchhaal diya!", pad=.12),
 L("mantri", "MT", MT, "महाराज, हम डर से बेहाल हैं! यहाँ टिक नहीं सकते, तो लड़ेंगे कैसे?", "Maharaj, hum *dar* se behaal hain! Yahan tik nahi sakte, to *ladenge* kaise?", pad=.12),
 L("bhaage", "N", (S, "+4%", "-2Hz"), "राक्षस चारों ओर भाग गए! और रावण, भयंकर रूप धरकर, अकेला द्वीप में घुसा।", "Rakshas chaaron or *bhaag* gaye! Aur Ravan, bhayankar roop dharkar, *akela* dweep mein ghusa.", pad=.2, pre=.3),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: अकेले रावण के साथ क्या हुआ, और नारद क्यों हँसे?", "Agle bhaag mein: akele *Ravan* ke saath kya hua, aur Narad kyon *hanse*?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, digvijay=2, narad=1, prashn=2, dweep=1, bhakti=1, aandhi=3, mantri=3, bhaage=3, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.4, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 294, 330, 392, 440]; r = random.Random(54)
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
        if n == "hook": au.add(f, s + .15, boom(.8), .5); wh(s + .3, .35, 1.6)
        if n == "digvijay": au.add(f, s + D * .75, boom(.5), .35)
        if n == "narad": au.add(f, s + .4, au.bell(1175, 2.6), .18)
        if n == "prashn": au.add(f, s + .3, au.bell(784, 2.0), .12)
        if n == "dweep": wh(s + D * .5, .25, .6); au.add(f, s + D * .5 + .2, au.bell(988, 3.0), .18)
        if n == "bhakti": au.add(f, s + .4, au.bell(880, 2.6), .16)
        if n == "aandhi": wh(s + D * .35, .5, 2.0); wh(s + D * .35 + 1.8, .4, 2.0); au.add(f, s + D * .35, boom(.7), .4)
        if n == "mantri": wh(s + .1, .35, 2.2)
        if n == "bhaage": wh(s + .1, .3, 1.2); au.add(f, s + D * .42 + .2, boom(1.0), .5)
        if n == "end": au.add(f, s + .3, au.bell(988, 2.4), .2)
if __name__ == "__main__": run("bhaag054", LINES, SH, ("RAMAYAN  |  BHAAG 54", "NARAD AUR RAVAN"), mus, fx)
