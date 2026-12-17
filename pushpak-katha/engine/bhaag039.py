"""Ramayan bhaag 39 (Uttar kaand, sarg 29): In the darkness gods and rakshasas fight; only Indra, Ravan and Meghnad are
not deluded. Ravan roars and has his driver take the chariot through the enemy ranks. Indra to the gods: capture
Dashagriva alive, a boon protects him from death (as I took Bali captive). Indra encircles Ravan; the rakshasas cry
"we are lost!". Ravani, with the maaya given by Pashupati, routs the gods and rushes on Indra; Indra leaves his
chariot, mounts Airavata and pursues the now invisible Ravani, who shoots from the sky, and when Indra is exhausted
binds him with his maaya and leads him to his own side. The gods drive Ravan back; invisible Ravani: father, stop,
victory is ours, the king of the gods is captive. Ravan: you have conquered the lord of the gods; ascend Vasava's
chariot and go to the city. Ravani leaves with Indra in chains.
Script: scripts/039.md. Ravan, Indra, Meghnad from cast/ramayan.json. 60 fps.
    python engine/bhaag039.py preview   -> out/preview_bhaag039.jpg
    python engine/bhaag039.py           -> out/sample_bhaag039.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, thump, boom, GY, stars
import factory as fa
from bhaag001 import bolt, shadow_of
from bhaag006 import wgrad, cloudbank
from bhaag007 import rath
from bhaag023 import flash, ghost
from bhaag024 import fade, baans
from bhaag025 import swirl
from bhaag034 import hy, sparks
from bhaag028 import speed
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast (approved designs, unchanged)
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Indra", "Meghnad"): rig.CAST[n.lower()] = fa.make(BY[n])
DEV = []
for i in range(4):
    sp = fa.auto("sainik", 3900 + i, CASTF, f"devsainik39_{i}"); sp.update(cloth=[(60, 110, 200), (230, 180, 60), (240, 240, 250), (60, 150, 140)][i]); rig.CAST[sp["name"]] = fa.make(sp); DEV.append(sp["name"])
sp = fa.auto("rakshas", 3910, CASTF, "rakshas39"); rig.CAST["rakshas39"] = fa.make(sp)
sp = fa.auto("rishi", 3911, CASTF, "rishi39"); rig.CAST["rishi39"] = fa.make(sp)

# ---------------- places, painted once (all new)
def p_tamas(c):
    """Hook: the maaya darkness, deep violet with faint stars and drifting dark clouds."""
    r = random.Random(3901); wgrad(c, [(0, (10, 4, 24)), (.5, (54, 22, 90)), (.8, (90, 40, 130)), (1, (20, 8, 34))], -320, H + 320); stars(c, r, 60, 1000)
    for i in range(20): c.drawCircle(r.uniform(-300, W + 300), r.uniform(-200, 1200), r.uniform(120, 240), fill((30, 12, 50), .35))
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((34, 18, 54)))
    cloudbank(c, r, 14, 1400, 1490, (62, 36, 92), .95, 1.0, 1.6)
def p_ranraat(c):
    """The battlefield in the darkness: blue-black sky, burning red fires low on the clouds, broken banners."""
    r = random.Random(3902); wgrad(c, [(0, (8, 10, 24)), (.55, (40, 36, 60)), (.72, (150, 60, 40)), (1, (30, 20, 30))], -320, H + 320)
    for i in range(6): x = r.uniform(-200, W + 200); glow(c, x, 1250, 220, (255, 120, 40), .35)
    for i in range(8): x = r.uniform(-250, W + 250); c.drawLine(x, 1390, x + r.uniform(-50, 50), 1000, line((30, 20, 26), 8)); c.drawPath(poly([(x, 1020), (x + 70, 1045), (x + 10, 1070)]), fill((90, 40, 50)))
    cloudbank(c, r, 10, 1060, 1250, (70, 50, 70), .55, 1.0, 1.8)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((50, 40, 56)))
    cloudbank(c, r, 14, 1400, 1490, (80, 66, 90), .95, 1.0, 1.6)
def p_aadesh(c):
    """Indra's command: a storm-gold sky, light breaking through grey clouds."""
    r = random.Random(3903); wgrad(c, [(0, (40, 46, 80)), (.45, (150, 140, 150)), (.7, (240, 200, 130)), (1, (70, 70, 90))], -320, H + 320)
    glow(c, 540, 700, 600, (255, 230, 160), .35)
    cloudbank(c, r, 12, 150, 500, (60, 66, 96), .7, 1.0, 2.2)
    cloudbank(c, r, 10, 1000, 1250, (130, 130, 150), .6, 1.0, 1.8)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((110, 110, 130)))
    cloudbank(c, r, 14, 1400, 1490, (160, 160, 180), .95, 1.0, 1.6)
def p_maaya(c):
    """Meghnad's maaya: magenta-violet whirl of cloud."""
    r = random.Random(3904); wgrad(c, [(0, (24, 6, 30)), (.5, (110, 30, 110)), (.75, (190, 80, 160)), (1, (40, 10, 44))], -320, H + 320)
    for i in range(9): rr = 200 + i * 110; c.drawCircle(540, 900, rr, line((230, 140, 230), 10, .08))
    cloudbank(c, r, 10, 1050, 1250, (80, 20, 80), .6, 1.0, 1.8)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((60, 20, 64)))
    cloudbank(c, r, 14, 1400, 1490, (100, 40, 100), .95, 1.0, 1.6)
def p_megh(c):
    """Airavat's sky: steel-blue clouds, pale light, a sea of cloud below."""
    r = random.Random(3905); wgrad(c, [(0, (30, 50, 90)), (.55, (120, 150, 190)), (.75, (200, 210, 230)), (1, (80, 100, 140))], -320, H + 320)
    cloudbank(c, r, 10, 200, 600, (60, 80, 120), .6, 1.0, 2.0)
    cloudbank(c, r, 12, 1000, 1250, (170, 186, 214), .7, 1.0, 1.8)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((170, 186, 214)))
    cloudbank(c, r, 14, 1400, 1490, (220, 228, 244), .95, 1.0, 1.6)
def p_bandhan(c):
    """The binding: dark violet void with a pale spotlight on the cloud floor."""
    r = random.Random(3906); wgrad(c, [(0, (6, 2, 14)), (.6, (36, 14, 60)), (1, (12, 4, 22))], -320, H + 320)
    glow(c, 640, 1350, 520, (190, 150, 255), .3)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((30, 16, 46)))
    cloudbank(c, r, 14, 1400, 1490, (54, 34, 80), .95, 1.0, 1.6)
def p_laal(c):
    """Ravan's side at the end of the battle: dark red sky, low orange horizon."""
    r = random.Random(3907); wgrad(c, [(0, (30, 6, 16)), (.45, (120, 30, 40)), (.72, (240, 120, 60)), (1, (60, 20, 30))], -320, H + 320)
    cloudbank(c, r, 12, 250, 800, (60, 14, 30), .6, 1.0, 2.0)
    cloudbank(c, r, 10, 1000, 1250, (150, 60, 60), .5, 1.0, 1.8)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((80, 40, 50)))
    cloudbank(c, r, 14, 1400, 1490, (110, 60, 70), .95, 1.0, 1.6)
def p_vijay(c):
    """Ravan's pride: a gold-crimson sunset with Lanka's towers far off."""
    r = random.Random(3908); wgrad(c, [(0, (60, 10, 30)), (.5, (200, 70, 50)), (.72, (255, 190, 90)), (1, (90, 30, 30))], -320, H + 320)
    glow(c, 540, 1150, 500, (255, 220, 140), .5)
    for x, h in ((-60, 380), (120, 250), (300, 430), (820, 400), (980, 280), (1140, 360)):
        c.drawPath(poly([(x - 50, 1300), (x - 50, 1300 - h), (x, 1300 - h - 120), (x + 50, 1300 - h), (x + 50, 1300)]), fill((70, 16, 30)))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((90, 34, 40)))
    cloudbank(c, r, 14, 1400, 1490, (130, 60, 60), .9, 1.0, 1.6)
def p_aashram(c):
    """Teaser: a forest ashram at dusk, orange sky, dark trees, a hut."""
    r = random.Random(3909); wgrad(c, [(0, (40, 20, 50)), (.5, (220, 110, 60)), (.7, (255, 180, 100)), (1, (60, 40, 30))], -320, H + 320)
    for i in range(9): x = -250 + i * 200 + r.uniform(-40, 40); h = r.uniform(500, 800); c.drawLine(x, 1330, x, 1330 - h, line((40, 22, 20), 22)); [c.drawCircle(x + r.uniform(-90, 90), 1330 - h + r.uniform(-60, 80), r.uniform(70, 120), fill((36, 40, 26))) for _ in range(5)]
    c.drawPath(poly([(760, 1330), (760, 1180), (900, 1080), (1040, 1180), (1040, 1330)]), fill((70, 40, 26)))
    c.drawRect(R(-320, 1330, W + 320, H + 320), fill((80, 60, 40)))
    for y in (1400, 1520, 1700): c.drawLine(-320, y, W + 320, y, line((60, 44, 30), 3, .5))

# ---------------- things
G = GY + 40
def P_(c, who, n, x, T, s, d, y, **k): k.setdefault("weapon", True); return stand(c, who, n, x, T, s, d, y, **k)
def airavat(c, x, y, k, T, d=1, rider=None, walk=1.):
    """Airavat, Indra's white elephant (side view, trunk toward d) with a golden howdah; rider(c) is drawn behind
    the body so only the upper body shows above the howdah."""
    g = T * 5 * walk; W_ = (240, 240, 246); GO = (250, 200, 70)
    def leg(lx, ph, back):
        a = 9 * sin(g + ph) * walk; c.save(); c.translate(lx, -200); c.rotate(a); shape(c, poly([(-36, 0), (-32, 200), (36, 200), (36, 0)]), mix(W_, (150, 150, 170), .35 * back), 5)
        c.drawRect(R(-34, 184, 36, 200), fill(GO)); c.restore()
    c.save(); c.translate(x, y); c.scale(k * d, k); leg(-120, 1.6, 1); leg(110, 4.7, 1); c.restore()
    if rider: rider(c)
    c.save(); c.translate(x, y); c.scale(k * d, k)
    shape(c, smooth([(-200, -200), (-170, -330), (0, -380), (150, -340), (200, -240), (170, -170), (-180, -160)]), W_, 7)
    shape(c, poly([(-150, -330), (100, -350), (120, -220), (-160, -200)]), (200, 40, 60), 5)
    for i in range(6): c.drawCircle(-140 + i * 50, -208, 9, fill(GO))
    c.drawLine(-150, -330, 100, -350, line(GO, 12))
    shape(c, poly([(-130, -420), (60, -428), (70, -340), (-140, -330)]), GO, 6); shape(c, poly([(-110, -404), (40, -410), (48, -356), (-118, -350)]), (200, 40, 60), 4)
    shape(c, oval(220, -300, 92, 86), W_, 6)
    shape(c, poly([(170, -390), (280, -394), (270, -370), (180, -366)]), GO, 4)
    tr = smooth([(270, -260), (300, -160), (290, -60), (320 + 30 * sin(g * .7), -10)], False); c.drawPath(tr, line(INK, 50)); c.drawPath(tr, line(W_, 38))
    for dy in (0, 26): shape(c, smooth([(250, -230 + dy), (330, -200 + dy), (370, -170 + dy), (330, -186 + dy), (260, -210 + dy)]), (255, 250, 236), 4)
    shape(c, smooth([(150, -360), (90, -300), (100, -200), (170, -220), (190, -320)]), (236, 220, 226), 5)
    c.drawCircle(250, -320, 9, fill(INK))
    c.drawPath(smooth([(-200, -200), (-230, -140), (-220, -100)], False), line(W_, 10))
    leg(-90, 0, 0); leg(140, 3.1, 0)
    c.restore()
def loops(c, T, x, y, rx, ry, u, front):
    """Maaya bonds: glowing violet rope loops AROUND a person (back half before, front half after the body)."""
    for i, dy in enumerate((-.9, 0., .9)):
        r_ = rx * (1.8 - .8 * u); q = R(x - r_, y + dy * ry - r_ * .22, x + r_, y + dy * ry + r_ * .22)
        a0, sw = (0, 180) if front else (180, 180)
        p = skia.Path(); p.addArc(q, a0 + 8 * sin(T * 3 + i), sw)
        c.drawPath(p, line((200, 140, 255), 26, .35 * u)); c.drawPath(p, line((240, 210, 255), 9, .95 * u))
def arrows_down(c, t, T, x0, x1, n=5, seed=3920):
    """Arrows falling from the sky (from nobody visible)."""
    r = random.Random(seed)
    for i in range(n):
        ph = r.uniform(0, 1); w = (t * 1.3 + ph) % 1.; xs = r.uniform(x0, x1); x = xs - 220 * w; y = -100 + 1200 * w
        c.drawLine(x + 70, y - 130, x, y, line(INK, 9)); c.drawLine(x + 70, y - 130, x, y, line((240, 220, 180), 4)); c.drawPath(poly([(x - 14, y + 24), (x + 10, y - 8), (x - 6, y - 14)]), fill((230, 230, 240)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.25, .6), (1.4, .8)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.5 + .12 * u; cam(c, z, 540, hy(z, G - 830, 640)); bg(c, "tamas", p_tamas, -30 * u)
    look = 16 * sin(T * 2.2); hit = t > 1.4
    P_(c, "indra", "guard" if not hit else "block", 540 - 30 * ss((t - 1.4) / .3), T, 1.04, 1, G, mood="angry" if not hit else "sad", head=-6 + look)
    swirl(c, T, 540, G - 520, 380, .6 + .4 * u)
    arrows_down(c, t, T, 700, 1200, 3, 3921)
    flash(c, t, 1.4, .3, (220, 180, 255)); vig(c)
def s_ravan(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.3, .8)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = .98 + .06 * u; cam(c, z, 540, hy(z, G - 160 - 860, 470)); bg(c, "ranraat", p_ranraat, 80 * u)
    for i, n in enumerate(DEV[:3]): P_(c, n, "run", 230 - i * 150 - 300 * ss((t - .2 - i * .15) / (D * .7)), T * 1.8 + i, .58, -1, G - 140 - 20 * (i % 2), mood="sad")
    x = 960 - 380 * ss(t / (D * .6)); k = ss((t - .2) / .4)
    rath(c, x, G + 40, 1.16, T * 1.6, -1, rgb=(120, 30, 50), flag=(255, 190, 50), tilt=2 * sin(T * 3),
         rider=lambda c: stand(c, "ravan", "roar" if k > .5 and t < D * .7 else "guard", x - 10, T, 1.0, -1, G - 160, weapon=True, mood="angry", talk=.5 * k * (1 + sin(T * 9)) / 2, shadow=False))
    speed(c, T, .5, 3922); sparks(c, T, 10, x, G, .6); vig(c)
def s_aadesh(c, t, D, tk, T):
    u = ss(t / D); z = 1.6 + .1 * u; cam(c, z, 500, hy(z, G - 830, 420)); bg(c, "aadesh", p_aadesh, -40 * u)
    k = ss((t - .2) / .5)
    P_(c, "indra", "hero", 440, T, 1.04, 1, G, mood="angry", talk=tk.get("IN", 0), a1u=50, a1f=110, a2u=-40 + 190 * k + 6 * sin(T * 3), a2f=60 + 110 * k, head=-6 + 3 * sin(T * 1.6))
    vig(c)
def s_gher(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .55, .7)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = .94 + .08 * u; cam(c, z, 540, hy(z, G - 880, 470)); bg(c, "ranraat", p_ranraat, -50 * u)
    k = ss(t / (D * .6))
    for i, (x0, x1, d) in enumerate(((-160, 200, 1), (1240, 880, -1))): P_(c, DEV[2 + i], "guard", x0 + (x1 - x0) * k, T + i, .74, d, G - 120, mood="angry")
    for i, (x0, x1, d) in enumerate(((-200, 40, 1), (1280, 1040, -1))): P_(c, DEV[i], "guard", x0 + (x1 - x0) * k, T + 2 + i, .92, d, G + 30, mood="angry")
    turn_ = 1 if sin(T * 1.6) > 0 else -1
    P_(c, "ravan", "block" if t > D * .55 else "guard", 540, T, .98, turn_, G, mood="angry", head=-4)
    vig(c)
def s_maaya(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.3, .7)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.55 + .12 * u; cam(c, z, 540, hy(z, G - 830, 420)); bg(c, "maaya", p_maaya, 40 * u)
    a = 1 - .6 * ss((t - D * .6) / (D * .4))
    fade(c, a, lambda: P_(c, "meghnad", "hero", 520, T, 1.04, 1, G, mood="angry", head=-6 + 2 * sin(T * 2)))
    swirl(c, T, 520, G - 450, 420, 1.)
    vig(c)
def s_airavat(c, t, D, tk, T):
    u = ss(t / D); z = 1.22 + .1 * u; x = 470 + 60 * u; K = 1.45; cam(c, z, x + 60, hy(z, G + 60 - 200 * K - 860, 430)); bg(c, "megh", p_megh, -80 * u)
    up = ss((t - D * .45) / .5)
    airavat(c, x, G + 60, K, T, 1, rider=lambda c: P_(c, "indra", "guard", x - 30 * K, T, 1.04, 1, G + 60 - 215 * K, mood="angry" if up < .5 else "sad", head=-6 - 18 * up + 12 * sin(T * 1.8) * (1 - up), shadow=False))
    if t > D * .4: arrows_down(c, t - D * .4, T, 500, 1200, 4, 3923)
    vig(c)
def s_bandhan(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .4, .8)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.25 + .15 * u; cam(c, z, 560, hy(z, G - 860, 470)); bg(c, "bandhan", p_bandhan, 30 * u)
    fade(c, .25 + .3 * ss(t / D), lambda: ghost(c, lambda: P_(c, "meghnad", "hero", 260, T, 1.1, 1, G - 20, mood="angry"), (170, 120, 230), .9))
    b = ss((t - .3) / (D * .55)); x, s = 740, 1.06; cy = G - 330 * s
    loops(c, T, x, cy, 120 * s, 70 * s, b, False)
    P_(c, "indra", "kneel" if b > .4 else "stagger", x, T, s, -1, G, mood="sad", weapon=b < .4, head=14 + 10 * b, a1u=30 - 20 * b, a1f=70 - 40 * b)
    loops(c, T, x, cy, 120 * s, 70 * s, b, True)
    vig(c)
def s_pita(c, t, D, tk, T):
    u = ss(t / D); z = 1.04 + .08 * u; cam(c, z, 560, hy(z, G - 880, 460)); bg(c, "laal", p_laal, 30 * u)
    baans(c, t, T, 1250, 950, (G - 760, G - 560), 4, 3924)
    lk = ss((t - .5) / .4)
    P_(c, "ravan", "stagger" if t < .5 else "guard", 900, T, .96, -1 if lk > .5 else 1, G, mood="sad" if lk < .5 else "n", head=12 - 14 * lk)
    a = .55 + .1 * sin(T * 3); glow(c, 200, G - 420, 380, (190, 120, 255), .25)
    fade(c, a, lambda: P_(c, "meghnad", "stand", 200, T, 1.06, 1, G, mood="n", weapon=False, talk=tk.get("MG", 0), a1u=50, a1f=110))
    vig(c)
def s_garv(c, t, D, tk, T):
    u = ss(t / D); z = 1.7 + .12 * u; cam(c, z, 520, hy(z, G - 900, 420)); bg(c, "vijay", p_vijay, -40 * u)
    k = ss((t - D * .55) / .4)
    P_(c, "ravan", "stand", 520, T, 1.0, 1, G, mood="n", talk=tk.get("RV", 0), a1u=50, a1f=110, a2u=10 + 150 * k, a2f=30 + 120 * k, head=-4 + 2 * sin(T * 1.4))
    sparks(c, T, 8, 520, G - 300, .5); vig(c)
def s_end(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.5, .7)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.3 + .08 * u; cam(c, z, 540, hy(z, G - 860, 430)); bg(c, "aashram", p_aashram, -30 * u)
    k = ss((t - .3) / .8)
    shadow_of(c, lambda: P_(c, "rishi39", "stand", 330, T, 1.08, 1, G, weapon=False, a1u=60 + 100 * k, a1f=90 + 70 * k, head=-4), rgb=(30, 14, 20), rim=(255, 200, 90))
    P_(c, "indra", "kneel", 820, T, .9, -1, G, mood="sad", weapon=False, head=16 + 4 * sin(T * 1.2))
    vig(c)

N, IN, RV, MG = (S, "+2%", "+0Hz"), (M, "-2%", "-4Hz"), (M, "+2%", "-22Hz"), (M, "+8%", "-14Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+14%", "+3Hz"), "जिस इंद्र से तीनों लोक डरते थे, उसे रावण के बेटे ने कैसे बाँध लिया?", "Jis *Indra* se teenon lok darte the, use Ravan ke bete ne kaise *baandh* liya?", pad=.15),
 L("ravan", "N", (S, "+14%", "-2Hz"), "अंधेरे के युद्ध में रावण गरजा, और उसने अपना रथ देव-सेना के बीच दौड़ा दिया!", "Andhere ke yuddh mein *Ravan* garja, aur usne apna *rath* dev-sena ke beech dauda diya!", pad=.15),
 L("aadesh", "IN", (M, "+4%", "-6Hz"), "देवताओ, वरदान के कारण रावण मर नहीं सकता। उसे ज़िंदा पकड़ो!", "Devtao, vardaan ke kaaran Ravan mar nahi sakta. Use *zinda* pakdo!", pad=.15),
 L("gher", "N", (S, "+12%", "+0Hz"), "इंद्र ने रावण को चारों ओर से घेर लिया, और राक्षस चिल्लाए, हाय, हम हार गए!", "Indra ne Ravan ko chaaron ore se *gher* liya, aur rakshas chillaaye, haay, hum *haar* gaye!", pad=.15),
 L("maaya", "N", (S, "+8%", "-4Hz"), "तब मेघनाद ने शिव जी से मिली माया चलाई, और सीधा इंद्र पर टूट पड़ा!", "Tab *Meghnad* ne Shiv ji se mili *maaya* chalaai, aur seedha *Indra* par toot pada!", pad=.15, pre=.2),
 L("airavat", "N", (S, "+6%", "+0Hz"), "इंद्र रथ छोड़कर ऐरावत हाथी पर चढ़े, पर मेघनाद तो अदृश्य हो चुका था!", "Indra rath chhodkar *Airavat* haathi par chadhe, par Meghnad to *adrishya* ho chuka tha!", pad=.15),
 L("bandhan", "N", (S, "-4%", "-3Hz"), "आकाश से बाण बरसाकर, थके हुए इंद्र को मेघनाद ने माया से बाँध लिया!", "Aakash se baan barsaakar, thake hue Indra ko Meghnad ne *maaya* se *baandh* liya!", pad=.25, pre=.4),
 L("pita", "MG", MG, "पिताजी, युद्ध रोकिए! देवराज इंद्र बंदी हो चुके हैं, जीत हमारी है!", "Pitaji, yuddh rokiye! Devraj Indra *bandi* ho chuke hain, *jeet* hamari hai!", pad=.15),
 L("garv", "RV", (M, "-2%", "-22Hz"), "बेटा, तुमने देवराज को जीत लिया! इंद्र के रथ पर चढ़ो, और लंका चलो!", "Beta, tumne *devraj* ko jeet liya! Indra ke *rath* par chadho, aur *Lanka* chalo!", pad=.25),
 L("end", "N", (S, "+4%", "-2Hz"), "अगले भाग में: इंद्र की इस हार के पीछे छिपा था, गौतम ऋषि का एक श्राप!", "Agle bhaag mein: Indra ki is *haar* ke peeche chhupa tha, *Gautam rishi* ka ek *shrap!*", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, ravan=3, aadesh=2, gher=3, maaya=2, airavat=2, bandhan=1, pita=1, garv=2, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.4, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [220, 233, 262, 294, 311, 370, 392]; r = random.Random(39)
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
        if n == "hook": au.add(f, s + .15, boom(1.2), .5); au.add(f, s + 1.4, boom(.8), .4)
        if n == "ravan": [au.add(f, s + .2 + i * .35, thump(70, .3, 12), .25) for i in range(int(D / .35) - 1)]; au.add(f, s + .3, boom(1.0), .45)
        if n == "aadesh": au.add(f, s + .3, thump(), .5)
        if n == "gher": au.add(f, s + D * .55, boom(1.0), .45)
        if n == "maaya": chime(s + .3, .16); wh(s + D * .6, .2, .9)
        if n == "airavat": [au.add(f, s + .3 + i * .6, thump(55, .4, 8), .3) for i in range(int(D / .6) - 1)]; [wh(s + D * .4 + i * .5, .14, .25) for i in range(int(D * .6 / .5))]
        if n == "bandhan": au.add(f, s + D * .4, boom(1.4), .45); chime(s + D * .5, .14)
        if n == "pita": [wh(s + .3 + i * .7, .1, .25) for i in range(int(D / .7) - 1)]
        if n == "garv": au.add(f, s + D * .55, boom(.9), .35)
        if n == "end": au.add(f, s + .5, boom(1.0), .45); chime(s + 1.4, .2)
if __name__ == "__main__": run("bhaag039", LINES, SH, ("RAMAYAN  |  BHAAG 39", "INDRA BANDI"), mus, fx)
