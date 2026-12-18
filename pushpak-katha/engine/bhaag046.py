"""Ramayan bhaag 46 (Uttar kaand, sarg 35, first half): Ram asks Agastya about Hanuman. On mount Sumeru, Kesari's
wife Anjana bore Vayu's son. She went into a thicket to pick fruits; the hungry child cried, saw the sun rising like
a bunch of red java flowers, took it for a fruit and sprang into the sky. Devas, Danavas and Yakshas marvelled:
neither Vayu nor Garuda nor thought is so swift; what will he be when grown? Vayu followed him with cool breath so
the sun would not scorch him; he came near the sun. Surya: "that little one does not know his error" and did not
burn him. That day Rahu had come to seize the sun; touching the child in the sun's chariot he sprang away in fear,
went to Indra and complained: "you gave the sun and moon to me for my hunger, why to another? another Rahu seized it".
(Second half, bhaag 47: Indra on Airavata, the thunderbolt, Vayu's wrath.)
Script: scripts/046.md. Surya, Indra from cast/ramayan.json (unchanged); new designs: Bal Hanuman (the child, colours
of the approved Hanuman), Rahu. 60 fps.
    python engine/bhaag046.py preview   -> out/preview_bhaag046.jpg
    python engine/bhaag046.py           -> out/sample_bhaag046.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front, turn
from bhaag001 import throne, seated, sit_ground, petals      # also registers Indra's vajra
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag039 import airavat
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Surya", "Indra", "Rahu"): rig.CAST[n.lower()] = fa.make(BY[n])
BAL = fa.make(BY["Bal Hanuman"]); BAL["hs"] = 1.5; BAL["bulk"] = .84      # a child: big head on a small body
rig.CAST["bal"] = BAL
DEVA = fa.make(dict(fa.auto("sainik", 4601, CASTF, "deva46"), crown="tall", weapon="none", top="uttariya", cloth=[250, 236, 210]))
rig.CAST["deva"] = DEVA
YAKSH = fa.make(fa.auto("rakshas", 4602, CASTF, "danav46")); YAKSH["weapon"] = None; rig.CAST["danav"] = YAKSH

# ---------------- places, painted once (all new)
def p_sumeru(c):
    """Mount Sumeru at dawn: golden peaks, a green thicket, a flat rock where the child sits."""
    r = random.Random(4601); wgrad(c, [(0, (70, 50, 120)), (.42, (240, 140, 120)), (.6, (255, 210, 150)), (1, (120, 90, 60))], -320, H + 320)
    mountains(c, r, 1000, 330, (230, 170, 80), False); mountains(c, r, 1140, 220, (190, 120, 70), False)
    for x in (-220, 60, 980, 1260):
        c.drawLine(x, 1420, x, 900, line((90, 60, 44), 40))
        for q in range(6): c.drawCircle(x + (q - 2.5) * 70, 860 - (2.5 - abs(q - 2.5)) * 40, 115, fill((50, 120, 60)))
    for i in range(12): c.drawCircle(r.uniform(-300, 1380), r.uniform(1220, 1400), r.uniform(60, 110), fill((60, 140, 70), .95))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((150, 120, 80)))
    shape(c, smooth([(240, 1440), (300, 1380), (780, 1376), (860, 1440)]), (170, 150, 130), 6)
    for i in range(14): shape(c, oval(r.uniform(-300, 1380), r.uniform(1480, 2200), r.uniform(30, 80), r.uniform(14, 30)), (130, 100, 70), 4)
def p_ugta(c):
    """The red sun rising over Sumeru, like a bunch of java flowers."""
    r = random.Random(4602); wgrad(c, [(0, (50, 30, 100)), (.4, (220, 90, 90)), (.62, (255, 180, 110)), (1, (110, 70, 60))], -320, H + 320)
    glow(c, 760, 860, 560, (255, 110, 60), .6); c.drawCircle(760, 860, 230, fill((230, 40, 40))); c.drawCircle(760, 860, 190, fill((250, 80, 50)))
    for i in range(7): q = i / 7 * 2 * pi; c.drawCircle(760 + cos(q) * 120, 860 + sin(q) * 120, 50, fill((255, 120, 70), .5))
    mountains(c, r, 1140, 260, (140, 70, 70), False)
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((110, 70, 60)))
    for i in range(10): c.drawCircle(r.uniform(-300, 1380), r.uniform(1280, 1400), r.uniform(60, 100), fill((70, 90, 50)))
def p_aakaash(c):
    """High sky at sunrise, warm clouds below."""
    r = random.Random(4603); wgrad(c, [(0, (40, 60, 150)), (.5, (140, 170, 230)), (.8, (255, 200, 160)), (1, (255, 170, 120))], -320, H + 320)
    cloudbank(c, r, 10, 300, 900, (255, 255, 255), .45, .9, 1.6); cloudbank(c, r, 14, 1600, 2200, (255, 230, 210), .9, 1.2, 2.0)
def p_devlok(c):
    """Devas on clouds in a golden sky."""
    r = random.Random(4604); wgrad(c, [(0, (80, 120, 210)), (.5, (190, 210, 250)), (.8, (255, 230, 170)), (1, (240, 200, 140))], -320, H + 320)
    for x, h in ((80, 360), (260, 460), (820, 420), (1000, 320)):
        c.drawPath(poly([(x - 44, 900), (x - 44, 900 - h), (x, 900 - h - 100), (x + 44, 900 - h), (x + 44, 900)]), fill((255, 240, 200), .5))
    cloudbank(c, r, 14, 860, 1000, (255, 255, 255), .75, 1.0, 1.8); cloudbank(c, r, 16, 1380, 1560, (255, 250, 240), .95, 1.2, 2.0)
    c.drawRect(R(-320, 1500, W + 320, H + 320), fill((250, 246, 236)))
def p_surya(c):
    """Close to the sun: a white-gold blaze, flames at the rim."""
    r = random.Random(4605); wgrad(c, [(0, (150, 30, 40)), (.5, (220, 80, 40)), (1, (120, 30, 40))], -320, H + 320)
    for i in range(28): q = i / 28 * 2 * pi; c.drawPath(poly([(440 + cos(q - .07) * 300, 700 + sin(q - .07) * 300), (440 + cos(q) * 470, 700 + sin(q) * 470), (440 + cos(q + .07) * 300, 700 + sin(q + .07) * 300)]), fill((255, 170, 60), .8))
    c.drawCircle(440, 700, 320, fill((255, 200, 80))); c.drawCircle(440, 700, 270, fill((255, 236, 170)))
    cloudbank(c, r, 12, 1420, 1600, (255, 150, 80), .9, 1.2, 2.0)
    c.drawRect(R(-320, 1520, W + 320, H + 320), fill((200, 80, 50)))
def p_grahan(c):
    """Beside the sun, the sky darkening where Rahu comes from."""
    r = random.Random(4606); wgrad(c, [(0, (20, 16, 50)), (.5, (80, 50, 110)), (1, (200, 110, 90))], -320, H + 320)
    for i in range(60): c.drawCircle(r.uniform(-300, 1380), r.uniform(-300, 900), r.uniform(1.5, 4), fill((255, 255, 230), r.uniform(.3, .9)))
    glow(c, 1080, 760, 620, (255, 170, 70), .7); c.drawCircle(1080, 760, 330, fill((255, 214, 120))); c.drawCircle(1080, 760, 270, fill((255, 240, 190)))
    cloudbank(c, r, 12, 1480, 1900, (110, 80, 120), .9, 1.2, 2.0)
def p_sabha(c):
    """Indra's hall in heaven: white pillars on clouds, a blue-gold sky, the golden throne."""
    r = random.Random(4607); wgrad(c, [(0, (40, 70, 150)), (.5, (130, 170, 230)), (1, (240, 220, 180))], -320, H + 320)
    for x in (-120, 120, 960, 1200):
        c.drawRect(R(x - 50, 200, x + 50, 1300), fill((250, 246, 236))); c.drawRect(R(x - 66, 170, x + 66, 220), fill((255, 210, 80))); c.drawRect(R(x - 66, 1280, x + 66, 1330), fill((255, 210, 80)))
        for k in range(3): c.drawLine(x - 30 + k * 30, 230, x - 30 + k * 30, 1270, line((220, 214, 200), 5))
    cloudbank(c, r, 12, 1250, 1400, (255, 255, 255), .8, 1.0, 1.8)
    c.drawRect(R(-320, 1380, W + 320, H + 320), fill((236, 226, 210)))
    throne(c, 700)
def p_megh(c):
    """Teaser: storm clouds of heaven, lightning light."""
    r = random.Random(4608); wgrad(c, [(0, (20, 24, 60)), (.5, (70, 80, 140)), (1, (150, 140, 170))], -320, H + 320)
    cloudbank(c, r, 16, 200, 900, (90, 100, 150), .8, 1.2, 2.0); cloudbank(c, r, 14, 1350, 1500, (200, 200, 230), .9, 1.2, 2.0)
    c.drawRect(R(-320, 1440, W + 320, H + 320), fill((180, 180, 210)))

# ---------------- things
G = GY + 40
def sunball(c, x, y, rr, T, a=1., red=0.):
    """The sun as a fruit-red (red=1) or golden disc with soft flames (its own glow, nothing else)."""
    core = mix((255, 214, 90), (240, 60, 40), red); rim = mix((255, 160, 60), (255, 110, 60), red)
    glow(c, x, y, rr * 2.4, rim, .55 * a)
    for i in range(16):
        q = i / 16 * 2 * pi + T * .3; L_ = rr * (.16 + .06 * sin(T * 5 + i * 2.1))
        c.drawPath(poly([(x + cos(q - .1) * rr, y + sin(q - .1) * rr), (x + cos(q) * (rr + L_), y + sin(q) * (rr + L_)), (x + cos(q + .1) * rr, y + sin(q + .1) * rr)]), fill(rim, .9 * a))
    c.drawCircle(x, y, rr, fill(core, a)); c.drawCircle(x - rr * .25, y - rr * .25, rr * .5, fill(mix(core, (255, 255, 230), .35), .6 * a))
def winds(c, T, n=10, a=.45, rgb=(220, 240, 255), y0=300, sp=1.4):
    for i in range(n):
        q = (T * sp + i * .097) % 1; yy = y0 + i * 150; xx = 1400 - 2100 * q
        c.drawPath(smooth([(xx, yy), (xx + 160, yy - 20), (xx + 340, yy + 10)], False), line(rgb, 12, a * sin(pi * q)))
def cool(c, x, y, T, r=300, a=1.):
    """Vayu's cool breath: blue-white wind ribbons circling the child (around him, never on him)."""
    for i in range(5):
        ph = T * 2.4 + i * 1.26; pts = [(x + cos(ph + k * .22) * r * (1 + .1 * i), y + sin(ph + k * .22) * r * .55 * (1 + .1 * i)) for k in range(7)]
        c.drawPath(smooth(pts, False), line((200, 236, 255), 14 - i, .55 * a))
def leaves(c, T, n=14, seed=46):
    r = random.Random(seed)
    for i in range(n):
        x0, v, ph = r.uniform(-100, W + 100), r.uniform(70, 130), r.uniform(0, 9); y = (r.uniform(0, H) + T * v) % (H + 200) - 100; x = x0 + sin(T * 1.2 + ph) * 50
        c.save(); c.translate(x, y); c.rotate((T * 70 + ph * 40) % 360); c.drawOval(R(-14, -6, 14, 6), fill((90, 160, 70), .85)); c.restore()
def clouds_by(c, T, sp=900, y0=1300, y1=1900, seed=4690, n=6, rgb=(255, 255, 255), a=.8, dirx=-1):
    r = random.Random(seed)
    for i in range(n):
        cx = (r.uniform(0, 1900) + dirx * T * sp) % 1900 - 400; cy = r.uniform(y0, y1)
        for q in range(-2, 3): c.drawCircle(cx + q * 70, cy - (2 - abs(q)) * 22, 80, fill(rgb, a))
def B_(c, n, x, T, s, d, y, **k):
    """The child Hanuman (side view)."""
    k.setdefault("weapon", False); return stand(c, "bal", n, x, T, s, d, y, **k)
def cry(T): return .55 + .45 * sin(T * 9)          # open-mouth crying

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """The child Hanuman springs up big from the bottom, both hands reaching for the huge red sun."""
    u = ss(t / D); z = 1.0 + .08 * u; cam(c, z, 540, 1000); bg(c, "aakaash", p_aakaash, 0, 60 - 160 * u)
    sunball(c, 830, 780 + 20 * sin(T), 170 + 20 * u, T, red=.8)
    winds(c, T, 7, .35, (255, 255, 255), 700)
    y = 2320 - 80 * u + 16 * sin(T * 2.2)
    B_(c, "leap", 400 + 40 * u, T, 1.25, 1, y, j=250, rot=-14, mood="happy", head=-10 + 4 * sin(T * 2), a1u=118 + 8 * sin(T * 3), a1f=128, a2u=104, a2f=120, shadow=False)
    clouds_by(c, T, 700, 1750, 2100, 4691, 6, a=.85)
    vig(c)
def s_maa(c, t, D, tk, T):
    """Sumeru at dawn: the mother has gone into the thicket for fruits; the hungry child sits on the rock and cries."""
    u = ss(t / D); z = 1.28 + .14 * u; cam(c, z, 540, hy(z, G - 640, 700)); bg(c, "sumeru", p_sumeru, 30 * u)
    leaves(c, T, 10)
    sway = 6 * sin(T * 4)
    B_(c, "kneel", 540, T, 1.15, 1 if (T % 3) < 1.6 else -1, G - 40, talk=cry(T), mood="sad", head=-18 + sway, a1u=80, a1f=150, a2u=70, a2f=150)
    vig(c)
def s_phal(c, t, D, tk, T):
    """The red sun comes up behind the hills; the child stops crying, stands and stares at it, smiling: a fruit!"""
    u = ss(t / D); z = 1.12 + .1 * u; cam(c, z, 560, hy(z, G - 700, 820)); bg(c, "ugta", p_ugta, -30 * u, 60 * (1 - u))
    k = ss((t - .8) / .8)
    B_(c, "stand", 380, T, 1.2, 1, G, mood="sad" if t < .9 else "happy", talk=cry(T) * (1 - k) if t < 1.2 else 0, head=-30 * k + 4 * sin(T * 2.2) - 10, a1u=40 + 100 * k, a1f=60 + 90 * k, lean=-6 * k)
    vig(c)
def s_udaan(c, t, D, tk, T):
    """He crouches and springs into the sky; the ground drops away, clouds rush past."""
    jump = 1.0
    if t < jump:
        z = 1.16; cam(c, z, 540, hy(z, G - 700, 820)); bg(c, "ugta", p_ugta, -30, 0)
        B_(c, "crouch", 420, T, 1.2, 1, G, mood="happy", head=-20, a1u=-40, a1f=-10)
    else:
        t2 = t - jump; sx, sy = punchcam(t2, [(0, .7)], 12); c.translate(sx, sy)
        if t2 < .45:
            z = 1.16; cam(c, z, 540, hy(z, G - 700, 820)); bg(c, "ugta", p_ugta, -30, 0); k = ss(t2 / .45)
            dust(c, 420, G, t2, 14, 320, seed=46)
            B_(c, "leap", 420 + 60 * k, T, 1.2, 1, G - 420 * k, j=120 + 130 * k, rot=-12 * k, mood="happy", head=-20, a1u=118, a1f=128, a2u=104, a2f=120, shadow=False)
        else:
            t3 = t2 - .45; k = ss(t3 / 1.0); z = 1.0; cam(c, z, 540, 1000); bg(c, "aakaash", p_aakaash, 0, -200 + 300 * k)
            sunball(c, 860, 560 + 40 * k, 120, T, red=.8)
            c.save(); c.resetMatrix(); r = random.Random(4692)
            for i in range(9):
                cx = r.uniform(-100, 1180); cy = (r.uniform(0, 2400) + T * 1600) % 2400 - 300
                for q in range(-2, 3): c.drawCircle(cx + q * 70, cy - (2 - abs(q)) * 22, 80, fill((255, 255, 255), .7))
            winds(c, T, 8, .4, (255, 255, 255), 500, 2.2); c.restore()
            B_(c, "leap", 420 + 20 * sin(T * 2), T, 1.2, 1, 2050 - 260 * k, j=250, rot=-16, mood="happy", head=-18, a1u=118, a1f=128, a2u=104, a2f=120, shadow=False)
    vig(c)
def s_deva(c, t, D, tk, T):
    """On the clouds of heaven a deva and a danava look up in wonder; the deva points: such speed!"""
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 560, hy(z, G - 860, 640)); bg(c, "devlok", p_devlok, -40 * u)
    sx = 1300 - 1800 * ss((t - .2) / 1.6)
    if -300 < sx < 1400: c.save(); c.resetMatrix(); B_(c, "fly", sx, T, .4, -1, 700, mood="happy", shadow=False); c.restore()
    stand(c, "danav", "stand", 860, T, 1.0, -1, G + 20, weapon=False, mood="n", head=-24 + 6 * sin(T * 1.7), a1u=30, a1f=60, lean=-8)
    pt = t > D * .35
    stand(c, "deva", "point" if pt else "talk", 330, T, 1.08, 1, G + 40, weapon=False, talk=tk.get("DV", 0), mood="happy", head=-22 if pt else -10, a1u=150 if pt else 55, a1f=160 if pt else 110, lean=-6)
    vig(c)
def s_vayu(c, t, D, tk, T):
    """The child flies on through the sky, Vayu's cool wind circling him; the sun grows ahead."""
    u = ss(t / D); z = 1.0; cam(c, z, 540, 1000); bg(c, "aakaash", p_aakaash, -100 * u, -40 * u)
    sunball(c, 900 + 40 * (1 - u), 700, 110 + 170 * u, T, red=.5 * (1 - u))
    x = 420 + 30 * sin(T * .9); y = 1240 + 24 * sin(T * 1.6)
    cool(c, x, y - 300, T, 330, ss(t / .6))
    B_(c, "fly", x, T, 1.15, 1, y, mood="happy", head=-40, shadow=False)
    clouds_by(c, T, 1000, 1500, 2000, 4693, 6)
    vig(c)
def s_surya(c, t, D, tk, T):
    """In the blaze of the sun, Surya, gentle, holds up his hand: he does not know his error, do not burn him."""
    u = ss(t / D); z = 1.2 + .08 * u; cam(c, z, 560, hy(z, G - 880, 640)); bg(c, "surya", p_surya, 30 * u)
    bx = 1150 - 300 * ss(t / 2.2); by = 1000 + 20 * sin(T * 2)
    B_(c, "fly", bx, T, .5, -1, by, mood="happy", shadow=False, head=-30)
    front(c, "surya", 440, G + 40, 1.12, T, sit=0, arms=("rest", "abhay", ss((t - .4) / .5)), talk=tk.get("SU", 0), mood="n" if t < D * .5 else "happy", shadow=False)
    vig(c)
def s_rahu(c, t, D, tk, T):
    """Rahu, dark and huge, comes grasping for the sun; he meets the child there, starts back in fear and flees."""
    u = ss(t / D); z = 1.06 + .06 * u; cam(c, z, 560, hy(z, G - 900, 620)); bg(c, "grahan", p_grahan, -30 * u)
    B_(c, "fly", 860, T, .7, -1, 1060 + 14 * sin(T * 2), mood="happy", head=-30, shadow=False)
    hit = D * .48
    if t < hit:
        walk(c, "rahu", -200, 400, t, 0, hit, 1.08, 1, G + 40, n="guard", A=46, mood="angry", head=-4, shadow=False)
    else:
        k = ss((t - hit) / .5); f = ss((t - hit - .9) / (D - hit - .9))
        if t - hit < .5: burst(c, 640, G - 560, t - hit, 160, (200, 180, 255))
        stand(c, "rahu", "stagger" if f < .1 else "run", 400 - 700 * f, T, 1.08, 1 if f < .1 else -1, G + 40, weapon=False, mood="sad", head=20 * k, lean=-20 * k if f < .1 else 24, shadow=False)
    vig(c)
def s_shikayat(c, t, D, tk, T):
    """Indra's hall: Rahu complains, scowling; Indra on his throne, astonished, rises a little."""
    u = ss(t / D); z = 1.08 + .06 * u; cam(c, z, 560, hy(z, 520, 330)); bg(c, "sabha", p_sabha, -20 * u)
    rise = ss((t - D * .72) / .6)
    if rise < .01: seated(c, "indra", T, x=700, s=.9, arms="knees", mood="n")
    else: front(c, "indra", 700, sit_ground(.9), .9, T, sit=1 - .5 * rise, arms=("knees", "abhay", rise), mood="n", shadow=False)
    stand(c, "rahu", "talk", 270, T, 1.0, 1, G + 40, weapon=False, talk=tk.get("RH", 0), mood="angry", a1u=60, a1f=118, lean=8)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: Indra rides out on Airavat, the vajra raised."""
    u = ss(t / D); z = 1.2 + .08 * u; x = 460 + 60 * u; K = 1.35; cam(c, z, x + 80, hy(z, G + 60 - 200 * K - 860, 520)); bg(c, "megh", p_megh, -80 * u)
    up = ss((t - .5) / .6)
    airavat(c, x, G + 60, K, T, 1, rider=lambda c: stand(c, "indra", "guard", x - 30 * K, T, 1.04, 1, G + 60 - 215 * K, weapon=True, mood="angry", a1u=38 + 30 * up, a1f=112 + 40 * up, head=-6, shadow=False))
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+8%", "+6Hz"), "अगर एक भूखा बच्चा सूरज को ही फल समझ ले, तो क्या होगा?", "Agar ek bhookha *bachcha* sooraj ko hi *phal* samajh le, to kya hoga?", pad=.15),
 L("maa", "N", (S, "-4%", "-2Hz"), "सुमेरु पर्वत पर माँ अंजना फल लाने गईं, और वायु-पुत्र नन्हे हनुमान भूख से रोने लगे।", "Sumeru parvat par maa *Anjana* phal laane gayin, aur Vayu-putra nanhe *Hanuman* bhookh se rone lage.", pad=.12),
 L("phal", "N", (S, "-8%", "+4Hz"), "तभी उन्होंने उगता लाल सूरज देखा... जैसे कोई पका हुआ फल!", "Tabhi unhone ugta laal *sooraj* dekha... jaise koi paka hua *phal*!", pad=.12, pre=.2),
 L("udaan", "N", (S, "+14%", "+4Hz"), "और नन्हे हनुमान, सूरज को पकड़ने आकाश में उछल पड़े!", "Aur nanhe Hanuman, sooraj ko pakadne *aakaash* mein *uchhal* pade!", pad=.12),
 L("deva", "DV", (M, "+8%", "+8Hz"), "इतनी तेज़ी? न वायु में, न गरुड़ में! बड़ा होकर यह क्या करेगा?", "Itni *tezi*? Na Vayu mein, na Garud mein! Bada hokar yeh kya *karega*?", pad=.15),
 L("vayu", "N", (S, "+4%", "+0Hz"), "बेटा जल न जाए, इसलिए पिता वायु ठंडी हवा बनकर साथ उड़े, और हनुमान सूरज के पास जा पहुँचे!", "Beta jal na jaaye, isliye pita *Vayu* thandi hawa bankar saath ude, aur Hanuman *sooraj* ke paas ja pahunche!", pad=.15),
 L("surya", "SU", (M, "-10%", "+6Hz"), "यह नन्हा अपनी भूल नहीं जानता। इसे जलाना नहीं है!", "Yeh nanha apni *bhool* nahi jaanta. Ise *jalaana* nahi hai!", pad=.15, pre=.4),
 L("rahu", "N", (S, "+10%", "+2Hz"), "उसी दिन राहु सूरज को ग्रसने आया था, पर बच्चे से टकराकर डर के मारे भाग खड़ा हुआ!", "Usi din *Rahu* sooraj ko grasne aaya tha, par bachche se takraakar *darr* ke maare bhaag khada hua!", pad=.15),
 L("shikayat", "RH", (M, "+4%", "-26Hz"), "इंद्र! सूरज तो मेरा भोजन था, आपने उसे किसी दूसरे राहु को क्यों दे दिया?", "Indra! Sooraj to mera *bhojan* tha, aapne use kisi *doosre Rahu* ko kyon de diya?", pad=.15),
 L("end", "N", (S, "+8%", "+2Hz"), "अगले भाग में: ऐरावत पर इंद्र, और नन्हे हनुमान पर चला वज्र!", "Agle bhaag mein: Airavat par *Indra*, aur nanhe Hanuman par chala *vajra*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, maa=1, phal=1, udaan=3, deva=2, vayu=2, surya=0, rahu=3, shikayat=2, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .2), (110, .14), (146.8, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [294, 330, 370, 440, 494, 587]; r = random.Random(46)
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
        if n == "hook": au.add(f, s + .1, boom(.8), .5); wh(s + .2, .35, 1.6)
        if n == "phal": au.add(f, s + .9, au.bell(660, 2.4), .22)
        if n == "udaan": au.add(f, s + 1.0, boom(.7), .55); wh(s + 1.0, .5, 1.6)
        if n == "deva": au.add(f, s + .2, au.bell(880, 2.0), .2)
        if n == "vayu": wh(s + .1, .35, 2.2); wh(s + D * .5, .3, 2.0)
        if n == "surya": au.add(f, s + .3, au.bell(523, 3.0), .25)
        if n == "rahu": au.add(f, s + D * .48, boom(.8), .55); wh(s + D * .6, .4, 1.2)
        if n == "shikayat": au.add(f, s + .2, boom(.6), .3)
        if n == "end": au.add(f, s + .5, boom(.9), .5); wh(s + .2, .3, 1.4)
if __name__ == "__main__": run("bhaag046", LINES, SH, ("RAMAYAN  |  BHAAG 46", "BAL HANUMAN AUR SOORAJ"), mus, fx)
