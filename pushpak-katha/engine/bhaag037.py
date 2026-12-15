"""Ramayan bhaag 37 (Uttar kaand, sarg 27): Having crossed Kailash, Ravan reaches Indraloka; the tumult of his army
sounds in Devaloka like an overflowing ocean. Indra trembles on his throne and tells the gods to prepare for war. But
fearing Ravan, he goes to Vishnu: Ravan owes his power to Brahma's boon; there is no refuge but You. Vishnu: fear not;
because of the boon the gods and asuras together cannot overcome him now; I shall not fight him today, but I swear I
myself will become the cause of his death. At the end of the night the armies meet; the rakshasas scatter the gods like
deer before lions. Sumali, Ravan's grandfather, scatters the whole host with his missiles. The eighth Vasu, Savitra,
stands fast and stops him; his darts shatter Sumali's chariot drawn by serpents; his flaming mace falls on Sumali like
a thunderbolt and nothing of him remains. The rakshasas flee.
Script: scripts/037.md. Ravan, Indra, Vishnu, Sumali from cast/ramayan.json; Savitra added to it. 60 fps.
    python engine/bhaag037.py preview   -> out/preview_bhaag037.jpg
    python engine/bhaag037.py           -> out/sample_bhaag037.mp4
"""
import lab, rig
from math import degrees
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, thump, boom, GY, stars
import factory as fa
from bhaag001 import petals, pillar, throne, seated, sit_ground          # also registers the vajra
from bhaag006 import wgrad, cloudbank, chakra as sudarshan
from bhaag007 import rath
from bhaag023 import volley, flash
from bhaag024 import fade, baans
from bhaag025 import naag
from bhaag029 import gada_hit
from bhaag031 import bl
from bhaag034 import walker, B, hy, sparks
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Indra", "Vishnu", "Sumali", "Savitra"): rig.CAST[n.lower()] = fa.make(BY[n])
DEV, RAK = [], []
for i in range(4):
    sp = fa.auto("sainik", 3700 + i, CASTF, f"devsainik37_{i}"); sp.update(cloth=[(60, 110, 200), (230, 180, 60), (240, 240, 250), (60, 150, 140)][i]); rig.CAST[sp["name"]] = fa.make(sp); DEV.append(sp["name"])
    sp = fa.auto("rakshas", 3710 + i, CASTF, f"rakshas37_{i}"); rig.CAST[sp["name"]] = fa.make(sp); RAK.append(sp["name"])

# ---------------- places, painted once (all new for this part: Indra's court at Amaravati, the night clouds where the
# rakshas army arrives, the blue-gold realm of Vishnu, the battlefield on the clouds at dawn, the red storm of the duel)
def p_amravati(c):
    """Indra's court: white marble, blue sky between the pillars, gold trim, the throne in the middle."""
    r = random.Random(3701); wgrad(c, [(0, (70, 120, 220)), (.55, (170, 210, 250)), (1, (240, 236, 250))], -320, H + 320)
    cloudbank(c, r, 7, 700, 1000, (255, 255, 255), .8)
    c.drawRect(R(-320, 1140, W + 320, H + 320), fill((236, 230, 240)))
    for i in range(10):
        for j in range(6):
            if (i + j) % 2: c.drawRect(R(-320 + i * 180, 1140 + j * 140, -140 + i * 180, 1280 + j * 140), fill((210, 200, 226)))
    for x in (-120, 150, 930, 1200): pillar(c, x, 220, 1150, 56, (250, 248, 244), (255, 200, 70))
    c.drawRect(R(-320, 180, W + 320, 236), fill((255, 200, 70))); c.drawRect(R(-320, 236, W + 320, 250), fill((200, 140, 40)))
    throne(c, 540)
def p_raatmegh(c):
    """Night above the clouds: deep blue sky, a red glow on the horizon where the army comes, a floor of grey cloud."""
    r = random.Random(3702); wgrad(c, [(0, (10, 10, 40)), (.5, (50, 24, 70)), (.7, (170, 60, 50)), (1, (40, 20, 40))], -320, H + 320); stars(c, r, 70, 800)
    glow(c, 300, 1150, 700, (255, 90, 40), .35)
    cloudbank(c, r, 10, 1150, 1300, (90, 70, 100), .9, 1.0, 1.8)
    c.drawRect(R(-320, 1360, W + 320, H + 320), fill((70, 56, 84)))
    cloudbank(c, r, 12, 1380, 1460, (100, 84, 116), .95, 1.0, 1.6)
def p_vaikunth(c):
    """Vishnu's realm: deep blue light with gold rays, white clouds, lotuses on a still pond."""
    r = random.Random(3703); wgrad(c, [(0, (20, 30, 110)), (.5, (60, 90, 190)), (1, (150, 170, 240))], -320, H + 320)
    glow(c, 640, 760, 760, (255, 230, 150), .45)
    for i in range(16): q = -pi / 2 + (i - 7.5) * .16; c.drawPath(poly([(640, 760), (640 + cos(q - .03) * 1400, 760 + sin(q - .03) * 1400), (640 + cos(q + .03) * 1400, 760 + sin(q + .03) * 1400)]), fill((255, 240, 190), .08))
    cloudbank(c, r, 9, 1150, 1330, (240, 244, 255), .9, 1.0, 1.6)
    c.drawRect(R(-320, 1380, W + 320, H + 320), fill((60, 120, 170)))
    for i in range(9):
        x, y = r.uniform(-250, W + 250), r.uniform(1520, 1900); c.drawOval(R(x - 90, y - 24, x + 90, y + 24), fill((40, 120, 80)))
        for q in range(-2, 3): c.drawPath(poly([(x + q * 18, y - 10), (x + q * 30, y - 70 + abs(q) * 16), (x + q * 18 + 22, y - 12)]), fill((250, 170, 200)))
    cloudbank(c, r, 8, 1330, 1400, (250, 250, 255), .95, 1.0, 1.4)
def p_bhor(c):
    """The battlefield on the clouds at the end of the night: pink-orange dawn, smoke, broken banners."""
    r = random.Random(3704); wgrad(c, [(0, (60, 50, 110)), (.45, (240, 130, 110)), (.65, (255, 200, 140)), (1, (120, 90, 110))], -320, H + 320)
    glow(c, 540, 1180, 500, (255, 230, 170), .5)
    for i in range(8): x = r.uniform(-250, W + 250); c.drawLine(x, 1380, x + r.uniform(-60, 60), 900, line((70, 50, 50), 8)); c.drawPath(poly([(x, 920), (x + 90, 950), (x, 990)]), fill(r.choice([(230, 60, 60), (250, 220, 80), (60, 110, 200)])))
    cloudbank(c, r, 10, 1000, 1200, (150, 120, 140), .5, 1.0, 1.8)
    c.drawRect(R(-320, 1380, W + 320, H + 320), fill((200, 170, 180)))
    cloudbank(c, r, 14, 1390, 1480, (230, 200, 206), .95, 1.0, 1.6)
def p_toofan(c):
    """The duel: a red storm sky over a cracked dark cloud-floor, lightning far behind."""
    r = random.Random(3705); wgrad(c, [(0, (40, 10, 30)), (.5, (150, 40, 40)), (.75, (230, 110, 60)), (1, (50, 20, 30))], -320, H + 320)
    cloudbank(c, r, 10, 300, 800, (70, 20, 40), .6, 1.0, 2.0)
    for x0 in (120, 900):
        p = [(x0, 300)]; [p.append((p[-1][0] + r.uniform(-60, 60), p[-1][1] + 110)) for _ in range(6)]
        c.drawPath(poly(p, False), line((255, 230, 200), 6, .5))
    c.drawRect(R(-320, 1380, W + 320, H + 320), fill((70, 40, 50)))
    cloudbank(c, r, 14, 1390, 1480, (100, 60, 70), .95, 1.0, 1.6)

# ---------------- things
G = GY + 40
def P_(c, who, n, x, T, s, d, y, **k): k.setdefault("weapon", True); return stand(c, who, n, x, T, s, d, y, **k)
def shake(c, t, a=6): c.translate(a * sin(t * 41), a * cos(t * 37))
def nagrath(c, x, T, k, d, rider=None, a=1., broke=0.):
    """Sumali's chariot drawn by two great serpents (heads raised in front)."""
    def draw():
        for i in range(2): naag(c, x + d * (330 + i * 170) * k, G + 30 - i * 30 * k, .62 * k, T + i * .7, d, rgb=((30, 110, 70), (60, 90, 40))[i])
        rath(c, x, G + 40, k, T * .4, d, rgb=(50, 30, 60), flag=(120, 220, 120), rider=rider)
    if a >= 1: draw()
    else: fade(c, a, draw)
def pieces(c, t, e, cx, cy, n=16, seed=3720):
    """Pieces of the broken chariot flying apart at time e (wood and gold, no one hurt on screen)."""
    if t < e: return
    r = random.Random(seed); q = min(1., (t - e) / .8)
    for i in range(n):
        a = r.uniform(pi, 2 * pi) if i % 3 else r.uniform(0, pi); d = r.uniform(180, 520) * q
        x, y = cx + cos(a) * d, cy + sin(a) * d * .7 + 500 * q * q; sz = r.uniform(18, 40)
        c.save(); c.translate(x, y); c.rotate(degrees(a) + 300 * q); shape(c, poly([(-sz, -sz * .4), (sz, -sz * .3), (sz * .7, sz * .5), (-sz * .5, sz * .4)]), (80, 50, 70) if i % 2 else (240, 180, 60), 3); c.restore()
def ash(c, t, x, y, a=1., seed=3721):
    """Dust rising and drifting where Sumali stood (he is gone, nothing else is shown)."""
    r = random.Random(seed)
    for i in range(26):
        sp = r.uniform(60, 160); h = t * sp + r.uniform(0, 200); xx = x + r.uniform(-160, 160) + 60 * t * r.uniform(-1, 1)
        c.drawCircle(xx, y - h, r.uniform(16, 40) * (1 + .4 * t), fill(r.choice([(120, 90, 100), (90, 70, 80), (160, 130, 120)]), .7 * a * max(0., 1 - t / 2.2)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    shake(c, t, 4 + 3 * sin(T * 3) ** 2)
    sx, sy = punchcam(t, [(.15, .8)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.62 + .1 * u; cam(c, z, 540, 860); bg(c, "amravati", p_amravati)
    glow(c, 540, 820, 420, (255, 80, 40), .25 + .12 * sin(T * 6))
    seated(c, "indra", T + 3 * sin(T * 20) * .02, x=540, s=.94, arms="knees", mood="sad")
    c.save(); c.resetMatrix(); c.drawPaint(fill((120, 10, 10), .1 + .06 * sin(T * 6))); c.restore(); vig(c)
def s_sena(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .55, .6)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 600, hy(z, G - 800, 450)); bg(c, "raatmegh", p_raatmegh, -60 * u)
    for i, n in enumerate(RAK): P_(c, n, "run" if i % 2 else "guard", -260 + i * 140 + 320 * u + 30 * sin(T * 3 + i), T * 1.4 + i, .62, 1, G - 120, mood="angry")
    x = 380 + 200 * ss(t / (D * .6)); k = ss((t - D * .5) / .4)
    rath(c, x, G + 40, 1.12, T, 1, rgb=(110, 24, 40), flag=(255, 190, 50),
         rider=lambda c: stand(c, "ravan", "guard" if k < .5 else "roar", x + 10, T, .98, 1, G - 160, weapon=True, mood="angry", talk=.6 * k * (1 + sin(T * 9)) / 2, shadow=False))
    sparks(c, T, 14, 700, G + 20, .8); vig(c)
def s_aadesh(c, t, D, tk, T):
    u = ss(t / D); z = 1.3 + .1 * u; cam(c, z, 540, 900); bg(c, "amravati", p_amravati)
    seated(c, "indra", T, x=540, s=.94, arms="talk", talk=tk.get("IN", 0), mood="angry")
    k = ss((t - D * .45) / .5)
    for i, (x, d) in enumerate(((215, 1), (865, -1))): P_(c, DEV[i], "guard" if k < .5 else "hero", x, T + i, .8, d, G - 40, mood="angry", **({} if k < .5 else dict(a1u=150, a1f=170)))
    vig(c)
def s_sharan(c, t, D, tk, T):
    u = ss(t / D); z = 1.14 + .06 * u; cam(c, z, 560, hy(z, G - 800, 420)); bg(c, "vaikunth", p_vaikunth, -40 * u)
    a = ss(t / (D * .6)); g = ss((t - D * .6) / .5)
    stand(c, "vishnu", "hero", 840, T, 1.08, -1, G, weapon=True, mood="n", head=-4 + 3 * sin(T * 1.2), shadow=False, a2u=40 + 70 * g, a2f=60 + 90 * g)
    if g < .01: walker(c, "indra", 0 + 300 * a, T, 1.0, 1, G, 5, mood="sad", head=10)
    else: P_(c, "indra", "namaste", 300, T, 1.0, 1, G, mood="sad", weapon=False, **B("stand", "namaste", g, head=10 + 6 * g))
    petals(c, T, 10, 3730); vig(c)
def s_vinti(c, t, D, tk, T):
    u = ss(t / D); z = 1.65 + .08 * u; cam(c, z, 500, hy(z, G - 760, 440)); bg(c, "vaikunth", p_vaikunth, 30 * u)
    P_(c, "indra", "namaste", 470, T, 1.0, 1, G, mood="sad", weapon=False, talk=tk.get("IN", 0), head=10 + 3 * sin(T * 1.8), lean=10 + 2 * sin(T * 2))
    vig(c)
def s_abhay(c, t, D, tk, T):
    u = ss(t / D); z = 1.6 + .08 * u; cam(c, z, 600, hy(z, G - 800, 420)); bg(c, "vaikunth", p_vaikunth, -30 * u)
    k = ss((t - .3) / .6)
    P_(c, "vishnu", "hero", 620, T, 1.08, -1, G, mood="n", talk=tk.get("VI", 0), a2u=40 + 70 * k + 6 * sin(T * 1.5), a2f=60 + 90 * k, head=-2 + 3 * sin(T * 1.2), shadow=False)
    petals(c, T, 8, 3731); vig(c)
def s_vachan(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .6, .5)], amp=8); c.translate(sx, sy)
    u = ss(t / D); z = 1.42 + .12 * u; cam(c, z, 560, hy(z, G - 800, 440)); bg(c, "vaikunth", p_vaikunth, 20 * u)
    k = ss((t - .4) / .8)
    P_(c, "vishnu", "hero", 600, T, 1.08, -1, G, mood="n", talk=tk.get("VI", 0), a2u=40 + 110 * k, a2f=60 + 110 * k, head=-4, shadow=False)
    if k > .01: sudarshan(c, 600 + 190, G - 650 + 10 * sin(T * 2), .8 * k, T, k)
    vig(c)
def s_takkar(c, t, D, tk, T):
    e = .5; sx, sy = punchcam(t, [(e, .9)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.02 + .06 * u; cam(c, z, 540, hy(z, G - 760, 470)); bg(c, "bhor", p_bhor, 40 * u)
    back = ss((t - D * .45) / (D * .5))
    for i, n in enumerate(DEV):
        hit = t > e + i * .15
        P_(c, n, ("strike" if back < .3 else "hit") if hit else "run", 150 + i * 120 - 140 * back + (60 * (1 - ss(t / e)) * -1), T + i * .3, .8 - .04 * (i % 2), 1, G - 40 * (i % 2), mood="angry" if back < .5 else "sad")
    for i, n in enumerate(RAK):
        P_(c, n, "strike" if t > e + i * .1 else "run", 900 - i * 100 - 140 * back + 60 * (1 - ss(t / e)), T + i * .4, .86, -1, G - 40 * (i % 2), mood="angry")
    if t > e: rig.burst(c, 560 - 140 * back, G - 380, (t - e) % .7, 150, (255, 230, 160))
    vig(c)
def s_sumali(c, t, D, tk, T):
    u = ss(t / D); z = 1.16 + .08 * u; cam(c, z, 620, hy(z, G - 820, 420)); bg(c, "bhor", p_bhor, -40 * u)
    k = ss((t - .3) / .5)
    volley(c, T, 7, 3740, -200, 560, G - 700, G - 420, d=-1)
    nagrath(c, 780, T, 1.0, -1, rider=lambda c: stand(c, "sumali", "strike" if (T * 1.2) % 1 > .5 else "wind", 790, T, .92, -1, G - 150, weapon=True, mood="angry", shadow=False))
    for i in range(2): P_(c, DEV[i + 2], "run", 60 - 140 * u + i * 120, T * 1.6 + i, .7, -1, G - 30 * i, mood="sad")
    vig(c)
def s_savitra(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.5, .7)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.55 + .1 * u; cam(c, z, 480, hy(z, G - 790, 420)); bg(c, "toofan", p_toofan, 30 * u)
    k = ss((t - .3) / .5)
    glow(c, 470, G - 440, 420, (255, 210, 120), .2 + .2 * k)
    P_(c, "savitra", "stand", 470, T, 1.04, 1, G, mood="angry", **B("stand", "guard", k, head=-6 + 2 * sin(T * 2)))
    sparks(c, T, 12, 470, G, .7); vig(c)
def s_rath(c, t, D, tk, T):
    e = D * .5; sx, sy = punchcam(t, [(e, 1.1)], amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.0 + .05 * u; cam(c, z, 560, hy(z, G - 800, 460)); bg(c, "toofan", p_toofan, -30 * u)
    P_(c, "savitra", "point", 170, T, 1.0, 1, G, mood="angry", a1u=84, a1f=88)
    if t < e + .1: baans(c, t, T, 260, 820, (G - 620, G - 380), 9, 3741)
    j = ss((t - e) / .5); land = min(1., max(0., (t - e) / .5))
    if t < e: nagrath(c, 900, T, .95, -1, rider=lambda c: stand(c, "sumali", "block", 910, T, .86, -1, G - 140, weapon=True, mood="angry", shadow=False))
    else:
        nagrath(c, 900, T, .95, -1, a=1 - ss((t - e) / .35))
        y = G - 140 * (1 - land) - 160 * sin(pi * land)
        P_(c, "sumali", "land" if land < 1 else "guard", 900, T, .92, -1, y, mood="angry", shadow=land >= 1)
    pieces(c, t, e, 900, G - 200)
    flash(c, t, e, .4); vig(c)
def s_gada(c, t, D, tk, T):
    e = D * .4; sx, sy = punchcam(t, [(e, 1.4)], amp=18); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .05 * u; cam(c, z, 560, hy(z, G - 820, 440)); bg(c, "toofan", p_toofan, 20 * u)
    hit = t >= e; gone = ss((t - e - .15) / .6); w = ss((t - .2) / (e - .3))
    if not hit: glow(c, 330 - 40 * w, G - 760, 120, (255, 160, 60), .7 * w)
    P_(c, "savitra", "strike" if hit else "stand", 300 + 40 * w, T, 1.04, 1, G, mood="angry", **({} if hit else B("stand", "wind", w)))
    if gone < 1: fade(c, 1 - gone, lambda: P_(c, "sumali", "hit" if hit else "guard", 780 + 30 * ss((t - e) / .2), T, 1.0, -1, G, mood="angry"))
    if hit: ash(c, t - e, 780, G - 100)
    gada_hit(c, 640, G - 520, max(0., 1 - abs(t - e - .1) / .5) if t > e - .1 else 0)
    flash(c, t, e, .55); vig(c)
def s_bhaage(c, t, D, tk, T):
    u = ss(t / D); z = 1.08 + .06 * u; cam(c, z, 480, hy(z, G - 800, 430)); bg(c, "bhor", p_bhor, -50 * u)
    for i, n in enumerate(RAK): P_(c, n, "run", 560 + i * 110 + 380 * ss((t - .4 - i * .15) / (D * .9)), T * 1.8 + i, .78, 1, G - 40 * (i % 2), mood="sad")
    P_(c, "savitra", "hero", 330, T, 1.04, 1, G, mood="happy", a1u=150 + 8 * sin(T * 2), a1f=170, head=-6)
    petals(c, T, 14, 3742); vig(c)
def s_end(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.6, .8)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.2 + .06 * u; cam(c, z, 540, hy(z, G - 820, 430)); bg(c, "toofan", p_toofan, -20 * u)
    k = ss((t - .3) / .6)
    P_(c, "indra", "guard", 230 + 40 * k, T, 1.0, 1, G, mood="angry", head=-4)
    P_(c, "ravan", "guard", 860 - 40 * k, T, .96, -1, G, mood="angry", head=-4)
    if k > .5: rig.burst(c, 545, G - 470, (t - .6) % .8, 140, (200, 230, 255))
    vig(c)

N, IN, VI = (S, "+2%", "+0Hz"), (M, "-2%", "-4Hz"), (M, "-6%", "+2Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "रावण की सेना स्वर्ग पर चढ़ आई, और देवराज इंद्र अपने सिंहासन पर काँप उठे!", "Ravan ki sena swarg par chadh aayi, aur devraj *Indra* apne singhasan par *kaanp* uthe!", pad=.2),
 L("sena", "N", N, "कैलाश पार करके रावण इंद्रलोक पहुँचा, और उसकी सेना का शोर सागर की तरह गूँज उठा।", "Kailash paar karke Ravan *Indralok* pahuncha, aur uski sena ka shor *saagar* ki tarah goonj utha.", pad=.2),
 L("aadesh", "IN", IN, "देवताओ, दुष्ट रावण से युद्ध के लिए तैयार हो जाओ!", "Devtao, dusht Ravan se *yuddh* ke liye taiyaar ho jaao!", pad=.2),
 L("sharan", "N", N, "पर मन ही मन इंद्र बहुत डरे हुए थे, और वे भगवान विष्णु की शरण में पहुँचे।", "Par man hi man Indra bahut *dare* hue the, aur ve Bhagwan *Vishnu* ki sharan mein pahunche.", pad=.2),
 L("vinti", "IN", IN, "प्रभु, ब्रह्मा जी के वरदान से रावण बहुत बलवान है। आपके सिवा कोई सहारा नहीं!", "Prabhu, Brahma ji ke *vardaan* se Ravan bahut balwaan hai. Aapke siva koi *sahara* nahi!", pad=.2),
 L("abhay", "VI", VI, "डरो मत! वरदान के कारण अभी देवता और असुर मिलकर भी उसे जीत नहीं सकते।", "Daro mat! Vardaan ke kaaran abhi devta aur asur milkar bhi use *jeet* nahi sakte.", pad=.2),
 L("vachan", "VI", VI, "मैं अभी उससे नहीं लड़ूँगा, पर वचन देता हूँ, उसकी मृत्यु का कारण मैं ही बनूँगा!", "Main abhi usse nahi ladunga, par *vachan* deta hoon, uski *mrityu* ka kaaran main hi banunga!", pad=.3),
 L("takkar", "N", N, "रात ढलते ही दोनों सेनाएँ टकराईं, और राक्षसों ने देवताओं को ऐसे खदेड़ा, जैसे शेर हिरणों को।", "Raat dhalte hi dono senaayein *takraayin,* aur rakshason ne devtaon ko aise khadeda, jaise *sher* hiranon ko.", pad=.2),
 L("sumali", "N", N, "रावण के नाना सुमाली ने भालों की ऐसी बौछार की, कि देव-सेना टिक न सकी।", "Ravan ke naana *Sumali* ne bhaalon ki aisi *bauchhaar* ki, ki dev-sena tik na saki.", pad=.2),
 L("savitra", "N", N, "तब आठवें वसु, सावित्र, डटकर खड़े हो गए, और सुमाली का रास्ता रोक लिया।", "Tab aathve Vasu, *Savitra,* datkar khade ho gaye, aur Sumali ka rasta *rok* liya.", pad=.2),
 L("rath", "N", N, "सावित्र के अनगिनत बाणों से सुमाली का साँपों वाला रथ टूटकर बिखर गया।", "Savitra ke anginat *baanon* se Sumali ka saanpon wala *rath* toot kar bikhar gaya.", pad=.2),
 L("gada", "N", N, "फिर सावित्र की जलती गदा बिजली की तरह गिरी, और सुमाली का अंत हो गया!", "Phir Savitra ki jalti *gada* bijli ki tarah giri, aur Sumali ka *ant* ho gaya!", pad=.3),
 L("bhaage", "N", N, "नाना को गिरते देख, सारे राक्षस घबराकर भाग खड़े हुए!", "Naana ko girte dekh, saare rakshas *ghabraakar* bhaag khade hue!", pad=.2),
 L("end", "N", N, "अगले भाग में: आमने-सामने होंगे इंद्र और रावण, और देवलोक में छिड़ेगा भयंकर युद्ध!", "Agle bhaag mein: aamne-saamne honge *Indra aur Ravan,* aur Devlok mein chhidega *bhayankar* yuddh!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, sena=2, aadesh=2, sharan=0, vinti=0, abhay=1, vachan=2, takkar=3, sumali=3, savitra=2, rath=3, gada=3, bhaage=1, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.4, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [220, 247, 262, 294, 330, 370, 392]; r = random.Random(37)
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
        if n == "hook": au.add(f, s + .15, boom(1.2), .55)
        if n == "sena": au.add(f, s + D * .55, boom(1.0), .4); [au.add(f, s + .3 + i * .5, thump(), .3) for i in range(int(D * 2) - 1)]
        if n == "aadesh": au.add(f, s + D * .45, thump(), .5)
        if n in ("sharan", "abhay"): chime(s + .4, .15)
        if n == "vachan": chime(s + .4, .22); au.add(f, s + D * .6, boom(.8), .3)
        if n == "takkar": au.add(f, s + .5, boom(1.0), .5); [wh(s + .7 + i * .7, .15, .3) for i in range(int(D / .7) - 1)]
        if n == "sumali": [wh(s + .3 + i * .8, .18, .3) for i in range(int(D / .8))]
        if n == "savitra": au.add(f, s + .5, boom(.9), .4)
        if n == "rath": [wh(s + .2 + i * .4, .12, .25) for i in range(int(D * .5 / .4))]; au.add(f, s + D * .5, boom(1.2), .55)
        if n == "gada": wh(s + D * .3, .25, .4); au.add(f, s + D * .4, boom(1.4), .65)
        if n == "bhaage": chime(s + .3, .18)
        if n == "end": au.add(f, s + .6, boom(1.0), .45); chime(s + 1.4, .2)
if __name__ == "__main__": run("bhaag037", LINES, SH, ("RAMAYAN  |  BHAAG 37", "DEV-RAKSHAS YUDDH"), mus, fx)
