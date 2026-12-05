"""Ramayan bhaag 17 (Uttar kaand, sarg 15): Ravan and Kuber. Dhanada sends Manibhadra with four thousand Yakshas.
Prahasta and Mahodara strike down a thousand each, Marica two thousand in the twinkling of an eye. Dhumraksha's pike does
not move Manibhadra, whose blow fells Dhumraksha. Ravan, pierced by three of Manibhadra's darts, strikes his diadem so it
falls to one side: since then Manibhadra is called Parshvamauli; he flees. Kuber rebukes his brother (one reaps what one
sows; the wicked go to hell). The counsellors led by Marica flee; Ravan, struck on the head by Kuber's mace, does not
move. Long duel: Kuber's Agneya weapon, Ravan's Varuna weapon. Ravan by maya becomes a tiger, boar, cloud, mountain,
ocean, tree, Yaksha, Daitya. Ravan's great mace fells Kuber like an Ashoka tree cut at the root; Padma and other rishis
bear him through the sky to the Nandana wood. Ravan seizes the Pushpak (golden pillars, emerald doors, fast as thought,
built by Vishvakarma) as the sign of victory.
Script: scripts/017.md. Ravan, Kuber, Prahasta, Marich from cast/ramayan.json; Manibhadra, Dhoomraksh, the rishis and the
yaksha soldiers are one-time factory designs. 60 fps.
    python engine/bhaag017.py preview   -> out/preview_bhaag017.jpg
    python engine/bhaag017.py           -> out/sample_bhaag017.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, vig, stars, moon, clouds, thump, boom, clang, GY, tree
import factory as fa
from bhaag003 import pushpak, sparkle
from bhaag006 import wgrad, walker
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast
CASTF = fa.load()
YAK = [fa.auto("sainik", k, CASTF, f"Yaksh {k}") for k in (81, 84)]
MANI = dict(fa.auto("sainik", 91, CASTF + YAK, "Manibhadra"), crown="tall", weapon="bow", build="strong", size=1.06)
DHOOM = fa.auto("rakshas", 95, CASTF + YAK + [MANI], "Dhoomraksh"); DHOOM["weapon"] = "trishul"
RISHI = [fa.auto("rishi", k, CASTF, n) for k, n in ((171, "Padma"), (174, "Rishi 174"))]
for sp in CASTF + YAK + [MANI, DHOOM] + RISHI: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
rig.CAST["mani0"] = fa.make(dict(MANI, name="Mani0", crown="none"))          # after the blow: the diadem is gone
rig.CAST["ravang"] = dict(rig.CAST["ravan"], weapon=rig.gada)                # the chapter gives Ravan a mace
Y2 = tuple(s["name"].lower().replace(" ", "") for s in YAK)
R2 = tuple(s["name"].lower().replace(" ", "") for s in RISHI)

def fy(z, g=GY + 10): return g - 470 / z      # camera centre that keeps the feet just above the captions

# ---------------- places, painted once
def p_maidan(c):
    """The plain below Kailash at noon: clear blue sky, the white peak on the left, Alaka's gold towers far right."""
    r = random.Random(1701); wgrad(c, [(0, (60, 110, 200)), (.6, (170, 210, 240)), (1, (230, 220, 190))], -320, H + 320)
    shape(c, poly([(-320, 1250), (-100, 720), (80, 470), (160, 400), (250, 480), (460, 820), (700, 1250)]), (196, 200, 226), 6)
    shape(c, poly([(-10, 620), (80, 470), (160, 400), (250, 480), (330, 620), (250, 580), (190, 650), (120, 580), (60, 660)]), (255, 255, 255), 4)
    for i, (x, h) in enumerate(((820, 260), (880, 340), (950, 300), (1020, 380), (1090, 280))):
        shape(c, poly([(x - 28, 1150), (x - 28, 1150 - h), (x, 1150 - h - 50), (x + 28, 1150 - h), (x + 28, 1150)]), (250, 214, 110), 4)
    mountains(c, r, 1160, 110, (150, 170, 140), None)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1270, W + 320, H + 320), fill((176, 160, 120)))
    for _ in range(30): x, y = r.uniform(-260, W + 260), r.uniform(1300, 1900); shape(c, oval(x, y, r.uniform(16, 36), r.uniform(8, 16)), (150, 136, 104), 3)
def p_alaka(c):
    """Before Alaka: emerald-green evening sky, white and gold towers of Kuber's city, a jewelled terrace."""
    r = random.Random(1711); wgrad(c, [(0, (20, 60, 60)), (.6, (90, 170, 140)), (1, (230, 236, 210))], -320, H + 320)
    for i, (x, h) in enumerate(((-160, 520), (40, 700), (240, 600), (820, 640), (1020, 760), (1220, 540))):
        shape(c, poly([(x - 70, 1280), (x - 70, 1280 - h), (x, 1280 - h - 110), (x + 70, 1280 - h), (x + 70, 1280)]), (244, 244, 236), 5)
        c.drawCircle(x, 1280 - h - 120, 16, fill((250, 200, 60)))
        for y in range(1280 - h + 60, 1260, 120): shape(c, oval(x, y, 22, 34), (40, 170, 120), 3)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1270, W + 320, H + 320), fill((226, 222, 200)))
    for y in (1330, 1460, 1650): c.drawLine(-320, y, W + 320, y, line((200, 180, 120), 3, .6))
def p_toofan(c):
    """The duel: a dark storm sky over a rocky ridge, violet clouds."""
    r = random.Random(1721); wgrad(c, [(0, (24, 20, 50)), (.6, (90, 60, 120)), (1, (60, 50, 70))], -320, H + 320)
    for _ in range(9): x, y, k = r.uniform(-200, W + 200), r.uniform(200, 900), r.uniform(.8, 1.6); [c.drawCircle(x + q * 70 * k, y - abs(q) * 16 * k, 84 * k, fill((70, 50, 100), .7)) for q in range(-2, 3)]
    mountains(c, r, 1180, 200, (50, 44, 70), None)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1280, W + 320, H + 320), fill((80, 70, 86)))
    for _ in range(24): x, y = r.uniform(-260, W + 260), r.uniform(1300, 1900); shape(c, oval(x, y, r.uniform(16, 40), r.uniform(10, 20)), (100, 90, 110), 3)
def p_aakaash(c):
    """High sky above the clouds at sunset, on the way to the Nandana wood."""
    r = random.Random(1731); wgrad(c, [(0, (60, 90, 170)), (.55, (250, 190, 170)), (1, (255, 236, 210))], -320, H + 320)
    for _ in range(10): x, y, k = r.uniform(-200, W + 200), r.uniform(1400, 1900), r.uniform(1., 1.8); [c.drawCircle(x + q * 70 * k, y - abs(q) * 16 * k, 84 * k, fill((255, 250, 245), .9)) for q in range(-2, 3)]
def p_shikhar(c):
    """Kailash at golden dusk, seen close: snow, rocks, a wide sky for the Pushpak."""
    r = random.Random(1741); wgrad(c, [(0, (110, 60, 120)), (.55, (250, 170, 90)), (1, (250, 220, 180))], -320, H + 320)
    shape(c, poly([(500, 1300), (760, 760), (900, 600), (1040, 720), (1400, 1300)]), (190, 170, 190), 6)
    shape(c, poly([(800, 700), (900, 600), (1000, 690), (950, 670), (900, 720), (850, 680)]), (255, 250, 245), 4)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1280, W + 320, H + 320), fill((236, 226, 230)))
    for y in (1360, 1500, 1700): c.drawLine(-320, y, W + 320, y, line((210, 196, 206), 4, .6))
def p_raat(c):
    """Kailash at night under the moon (teaser for the next part)."""
    r = random.Random(1751); wgrad(c, [(0, (10, 14, 40)), (.6, (40, 50, 110)), (1, (90, 100, 150))], -320, H + 320); stars(c, r, 80, 700); moon(c, 880, 300, 70)
    shape(c, poly([(-200, 1300), (200, 760), (440, 470), (560, 380), (680, 470), (920, 760), (1300, 1300)]), (120, 130, 170), 6)
    shape(c, poly([(350, 600), (440, 470), (560, 380), (680, 470), (770, 600), (690, 560), (620, 640), (550, 560), (470, 650)]), (230, 236, 255), 4)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1280, W + 320, H + 320), fill((70, 76, 110)))

# ---------------- things
def flash(c, t, at, a=.6, rgb=(255, 240, 220)): c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .12)))
def fade(c, a, draw):
    c.saveLayerAlpha(None, int(255 * max(0., min(1., a)))); draw(); c.restore()
def arrow(c, x0, y0, x1, y1, u):
    """A dart flying from x0, y0 to x1, y1 (u = 0..1)."""
    if not 0 <= u <= 1: return
    x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; d = 1 if x1 > x0 else -1
    c.drawLine(x - d * 150, y, x, y, line((240, 230, 200), 7)); c.drawPath(poly([(x, y - 14), (x + d * 34, y), (x, y + 14)]), fill((220, 220, 230)))
    c.drawLine(x - d * 260, y, x - d * 150, y, line((255, 240, 200), 4, .4))
def mukut(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a)
    shape(c, poly([(-46, 30), (-52, -20), (-26, -6), (0, -50), (26, -6), (52, -20), (46, 30)]), (250, 200, 60), 5)
    c.drawCircle(0, 8, 10, fill((220, 40, 60))); c.restore()
def stream(c, x0, x1, y, T, rgb, n=16, seed=1, w=36):
    """A weapon's stream of fire or water from x0 to x1 (wavy blobs)."""
    r = random.Random(seed)
    for i in range(n):
        q = ((T * 1.6 + i / n) % 1); x = x0 + (x1 - x0) * q; yy = y + 30 * sin(T * 6 + i * 1.7)
        k = w * (1 - .4 * q) * r.uniform(.8, 1.2); c.drawCircle(x, yy, k, fill(rgb, .8)); c.drawCircle(x, yy, k * 1.8, fill(rgb, .2))
def bhaap(c, x, y, T, n=10):
    """Steam where the fire meets the water."""
    for i in range(n):
        q = (T * .8 + i / n) % 1; c.drawCircle(x + 50 * sin(i * 2.3 + T), y - 300 * q, 30 + 60 * q, fill((240, 240, 250), .5 * (1 - q)))
def roop(c, k, x, y, T, a):
    """Ravan's maya forms: 0 cloud, 1 mountain, 2 ocean wave, 3 tree; dark red tint so they read as Ravan."""
    def draw():
        if k == 0:
            for q in range(-2, 3): c.drawCircle(x + q * 110, y - 520 - abs(q) * -20 + 12 * sin(T * 2 + q), 150 - abs(q) * 18, fill((90, 50, 80)))
            for q in (-1, 1): c.drawPath(poly([(x + q * 70, y - 420), (x + q * 70 - 40, y - 280), (x + q * 70 + 10, y - 280), (x + q * 70 - 30, y - 120)]), line((255, 230, 120), 14))
        elif k == 1:
            shape(c, poly([(x - 330, y), (x - 120, y - 560), (x - 20, y - 660), (x + 80, y - 540), (x + 330, y)]), (110, 60, 70), 7)
            shape(c, poly([(x - 90, y - 520), (x - 20, y - 660), (x + 60, y - 540), (x + 10, y - 570)]), (240, 230, 236), 4)
        elif k == 2:
            for j in range(3):
                yy = y - 120 - 140 * j; w = 40 * sin(T * 3 + j)
                shape(c, smooth([(x - 340, yy + 80), (x - 200, yy - 60 + w), (x, yy + w), (x + 200, yy - 80 + w), (x + 340, yy + 80)]), (40 + 20 * j, 80 + 30 * j, 150 + 20 * j), 6)
            shape(c, smooth([(x - 340, y), (x - 340, y - 140), (x, y - 100), (x + 340, y - 140), (x + 340, y)]), (30, 60, 130), 6)
        else: tree(c, x, y, 760, random.Random(17), (110, 40, 60), (70, 40, 40))
    fade(c, a, draw)
def lying(c, who, x, y, s, T):
    v = live(pose("down", x=x, rot=-90, h=58, a1u=10, a1f=10, a2u=0, a2f=5, f1x=20, f2x=0, f1y=0, f2y=-10), T, .2)
    body(c, dict(rig.CAST[who], lid=1), dict(v, h=70), y, s, 1, T, weapon=False, mood="sad")

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    hits = [.25, D * .45, D * .75]; sx, sy = punchcam(t, [(h, 1.2) for h in hits], amp=20); c.translate(sx, sy)
    u = ss(t / D); z = 1.04 - .03 * u; cam(c, z, 600, fy(z)); bg(c, "maidan", p_maidan, -40 * u)
    past = [h for h in hits if t >= h - .3]; ph = t - past[-1] if past else 9; odd = len(past) % 2 == 0
    act = "wind" if ph < 0 else "strike" if ph < .35 else "follow" if ph < .7 else "guard"
    rest = "block" if 0 <= ph < .5 else "guard"
    stand(c, "kuber", act if odd else rest, 900, T, 1.0, -1, GY + 10, weapon=True, mood="angry")
    stand(c, "ravang", rest if odd else act, 430, T, 1.02, 1, GY + 20, weapon=True, mood="angry")
    for h in hits: dust(c, 660, GY - 40, t - h, 10, 200)
    flash(c, t, hits[0], .35); vig(c)
def s_mani(c, t, D, tk, T):
    u = ss(t / D); z = 1.06; cam(c, z, 540, fy(z)); bg(c, "maidan", p_maidan, 60 - 120 * u)
    a = -14 * t
    walker(c, Y2[0], 980 + a, T + .4, .8, -1, GY - 40, "angry")
    walker(c, Y2[1], 760 + a, T + .2, .84, -1, GY - 20, "angry")
    walker(c, "manibhadra", 470 + a, T, 1.04, -1, GY + 20, "angry")
    vig(c)
def s_teen(c, t, D, tk, T):
    half = t >= D / 2; tt = t - D / 2 if half else t; hit = [.35, 1.15, 1.95, 2.75]
    sx, sy = punchcam(tt, [(h, .9) for h in hit], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.14; cam(c, z, 540, fy(z)); bg(c, "maidan", p_maidan, -60 + 120 * u)
    ph = min([(tt - h) for h in hit if tt >= h - .3] or [9]); n = "wind" if ph < 0 or ph > .6 else "strike"
    who, foe = ("prahasta", Y2[0]) if not half else ("marich", Y2[1])
    if half: stand(c, who, "hero" if ph > .2 or ph < 0 else "punch", 330, T, .98, 1, GY + 20, weapon=True, mood="angry", a1u=88, a1f=92)
    else: stand(c, who, n, 330, T, .98, 1, GY + 20, weapon=True, mood="angry")
    stand(c, foe, "hit" if 0 <= ph < .5 else "guard", 760, T, .92, -1, GY + 10, weapon=True, mood="angry")
    for h in hit: dust(c, 740, GY, tt - h, 8, 180)
    flash(c, t, D / 2, .5); vig(c)
def s_dhoom(c, t, D, tk, T):
    h1, h2 = D * .28, D * .62; sx, sy = punchcam(t, [(h1, .8), (h2, 1.4)], amp=20); c.translate(sx, sy)
    u = ss(t / D); z = 1.14; cam(c, z, 540, fy(z)); bg(c, "maidan", p_maidan, 30 * u)
    q1 = t - h1; q2 = t - h2
    n1 = "wind" if q1 < -.3 else "strike" if q1 < .4 else "guard"
    if q2 < 0: stand(c, "dhoomraksh", n1, 340, T, 1.0, 1, GY + 20, weapon=True, mood="angry")
    else:
        k = ss(q2 / .6); stand(c, "dhoomraksh", "hit" if k < .5 else "down", 340 - 80 * k, T, 1.0, 1, GY + 20, weapon=False, mood="sad")
    n2 = "guard" if q2 < -.4 else "punchw" if q2 < 0 else "punch" if q2 < .5 else "hero"
    stand(c, "manibhadra", n2, 760, T, 1.04, -1, GY + 10, weapon=False, mood="angry")
    dust(c, 640, GY - 300, q1, 8, 160, (255, 230, 180)); dust(c, 420, GY, q2, 12, 240)
    flash(c, t, h2, .4); vig(c)
def s_mukut(c, t, D, tk, T):
    hit = D * .66; sx, sy = punchcam(t, [(hit, 1.6)], amp=24); c.translate(sx, sy)
    u = ss(t / D); z = 1.02 + .04 * u; cam(c, z, 640, fy(z)); bg(c, "maidan", p_maidan, -30 * u)
    shots = [D * .08, D * .2, D * .32]
    rv = min([(t - s) - .35 for s in shots if t >= s + .35] or [9])
    q = t - hit
    stand(c, "ravang", "hit" if 0 <= rv < .25 else ("wind" if q < -.35 else "strike" if q < .4 else "follow" if q < 1 else "hero") if t > shots[-1] + .7 else "guard", 440 + 40 * ss((t - shots[-1] - .4) / .8), T, 1.02, 1, GY + 20, weapon=True, mood="angry")
    if q < 0: stand(c, "manibhadra", "guard", 880, T, 1.04, -1, GY + 10, weapon=True, mood="angry")
    else:
        k = ss(q / .5); stand(c, "mani0", "hit" if k < .8 else "stagger", 880 + 40 * k, T, 1.04, -1, GY + 10, weapon=False, mood="sad")
        f = ss(q / .8); mukut(c, 860 + 120 * f, GY - 760 + 760 * f - 260 * sin(pi * f), 220 * f)
    for s in shots: arrow(c, 790, GY - 480, 560, GY - 470, (t - s) / .35)
    for s in shots: dust(c, 560, GY - 470, t - s - .35, 6, 120, (255, 230, 170))
    flash(c, t, hit, .45); vig(c)
def s_kuber(c, t, D, tk, T):
    u = ss(t / D); z = 1.36 + .06 * u; cam(c, z, 600, fy(z) - 120); bg(c, "alaka", p_alaka, 30 * u)
    k = ss((t - D * .45) / .4)
    stand(c, "kuber", "talk" if k < .5 else "point", 640, T, 1.0, -1, GY + 10, weapon=False, mood="angry", talk=tk.get("KU", 0), a1u=55 + 30 * k + 6 * sin(T * 2), a1f=115 - 20 * k)
    vig(c)
def s_mantri(c, t, D, tk, T):
    hit = D * .62; sx, sy = punchcam(t, [(hit, 1.6)], amp=22); c.translate(sx, sy)
    u = ss(t / D); z = 1.02; cam(c, z, 600, fy(z)); bg(c, "alaka", p_alaka, -40 * u)
    q = ss(t / (D * .4))
    for i, w in enumerate(("marich", "prahasta")):
        fade(c, 1 - ss((q - .7) / .3), lambda: walker(c, w, 260 - 140 * i - 800 * q, T + i * .2, .82, -1, GY - 40 + 20 * i, "sad", 11.))
    p = t - hit
    stand(c, "kuber", "guard" if p < -.45 else "wind" if p < 0 else "strike" if p < .4 else "follow", 880, T, 1.0, -1, GY + 20, weapon=True, mood="angry")
    stand(c, "ravan", "hero", 500 + 30 * ss(t / hit), T, 1.02, 1, GY + 20, weapon=False, mood="angry")
    flash(c, t, hit, .45); vig(c)
def s_astra(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .04 * u; cam(c, z, 600, fy(z)); bg(c, "toofan", p_toofan, 30 * u)
    k1 = ss((t - .2) / .4); k2 = ss((t - D * .45) / .4)
    stand(c, "kuber", "point", 900, T, 1.0, -1, GY + 10, weapon=False, mood="angry")
    stand(c, "ravan", "point" if k2 > 0 else "guard", 400, T, 1.02, 1, GY + 20, weapon=False, mood="angry")
    mid = 650 if k2 > 0 else 500
    if k1 > 0: stream(c, 760, 760 - (760 - mid) * k1 if k2 == 0 else mid, GY - 520, T, (255, 120, 40), seed=3)
    if k2 > 0: stream(c, 540, 540 + (mid - 540) * k2, GY - 520, T, (60, 140, 240), seed=5); bhaap(c, mid, GY - 520, T, int(10 * k2))
    vig(c)
def s_maaya(c, t, D, tk, T):
    u = ss(t / D); z = 1.0; cam(c, z, 580, fy(z)); bg(c, "toofan", p_toofan, -30 * u)
    stand(c, "kuber", "guard", 900, T, 1.0, -1, GY + 10, weapon=True, mood="angry")
    seg = (D - .5) / 4
    if t < .5: stand(c, "ravan", "roar", 420, T, 1.02, 1, GY + 20, weapon=False, mood="angry")
    else:
        i = min(3, int((t - .5) / seg)); f = (t - .5) - i * seg
        roop(c, i, 400, GY + 10, T, ss(f / .25) * (1 - ss((f - seg + .2) / .2)) if i < 3 else ss(f / .25))
    for k in range(4): dust(c, 400, GY - 300, t - .5 - k * seg, 14, 300, (200, 170, 210), 3 + k)
    vig(c)
def s_gira(c, t, D, tk, T):
    hit = D * .35; sx, sy = punchcam(t, [(hit, 1.8)], amp=26); c.translate(sx, sy)
    u = ss(t / D); z = 1.0; cam(c, z, 620, fy(z)); bg(c, "toofan", p_toofan, 60 - 40 * u)
    q = t - hit
    stand(c, "ravang", "wind" if q < -.35 else "strike" if q < .4 else "follow" if q < 1 else "hero", 430, T, 1.04, 1, GY + 20, weapon=True, mood="angry")
    k = ss(q / .9)
    if q < 0: stand(c, "kuber", "guard", 840, T, 1.0, -1, GY + 10, weapon=True, mood="angry")
    elif k < 1: stand(c, "kuber", "hit" if k < .35 else "stagger" if k < .7 else "down", 840 + 60 * k, T, 1.0, -1, GY + 10, weapon=False, mood="sad")
    else: lying(c, "kuber", 1020, GY - 50, 1.0, T)
    dust(c, 900, GY, q - .7, 14, 300); flash(c, t, hit, .5); vig(c)
def s_rishi(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.06, 540, 1000); bg(c, "aakaash", p_aakaash, 0, 200 * u)
    lift = -60 * u + 10 * sin(T * 1.5); c.save(); c.translate(0, lift)
    stand(c, R2[0], "namaste", 170, T, .96, 1, 1420, weapon=False, mood="sad", shadow=False)
    lying(c, "kuber", 790, 1310, .8, T)
    stand(c, R2[1], "namaste", 960, T, .94, -1, 1420, weapon=False, mood="sad", shadow=False)
    c.restore()
    clouds(c, T, 200, 5, 1733, (255, 255, 255), .7, 1500, 1800); vig(c)
def s_pushpak(c, t, D, tk, T):
    u = ss(t / D); z = 1.04 + .06 * u; cam(c, z, 560, fy(z)); bg(c, "shikhar", p_shikhar, -40 * u)
    v = ss(t / (D * .5)); pushpak(c, 820, 300 + 450 * v, .46, T, tilt=-6 * (1 - v))
    k = ss((t - D * .3) / .5)
    stand(c, "ravan", "point" if k > .5 else "stand", 420, T, 1.04, 1, GY + 20, weapon=False, mood="angry", a1u=60 + 60 * k, a1f=80 + 60 * k, head=-12 * k)
    sparkle(c, T, 10, 1743, 500, 1000, 400, 900); vig(c)
def s_end(c, t, D, tk, T):
    sh = 6 * sin(T * 40) * ss((t - .8) / .5)
    u = ss(t / D); z = 1.0 + .04 * u; cam(c, z, 540, fy(z)); bg(c, "raat", p_raat, sh, sh * .5)
    k = ss((t - .3) / .6)
    stand(c, "ravan", "hero", 600, T, 1.04, 1, GY + 20, weapon=False, mood="angry", a1u=52 + 120 * k, a1f=98 + 80 * k, a2u=-40 + 200 * k, a2f=60 + 120 * k, head=-20 * k)
    if t > .8: dust(c, 540, GY - 40, (t - .8) % 1.2, 10, 300, (170, 170, 200))
    vig(c)

N, KU = (S, "+2%", "+0Hz"), (M, "+2%", "+8Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "भाई के सामने भाई! कुबेर और रावण का युद्ध, कौन जीता?", "Bhai ke saamne *bhai!* Kuber aur Ravan ka *yuddh*, kaun jeeta?", pad=.3),
 L("mani", "N", N, "कुबेर ने यक्ष मणिभद्र को चार हज़ार यक्षों के साथ भेजा।", "Kuber ne yaksh *Manibhadra* ko *chaar hazaar* yakshon ke saath bheja.", pad=.3),
 L("teen", "N", N, "प्रहस्त ने हज़ार यक्ष गिराए, महोदर ने हज़ार, और मारीच ने पलक झपकते दो हज़ार!", "Prahast ne hazaar yaksh giraaye, Mahodar ne hazaar, aur *Marich* ne palak jhapakte *do hazaar!*", pad=.3),
 L("dhoom", "N", N, "धूम्राक्ष का शूल मणिभद्र को हिला न सका, और उसके वार से धूम्राक्ष बेहोश गिरा।", "Dhoomraksh ka *shool* Manibhadra ko hila na saka, aur uske vaar se Dhoomraksh *behosh* gira.", pad=.3),
 L("mukut", "N", N, "रावण ने तीन बाण सहकर ऐसा वार किया कि मणिभद्र का मुकुट एक ओर गिर गया! वह कहलाया पार्श्वमौलि।", "Ravan ne *teen baan* sahkar aisa vaar kiya ki Manibhadra ka *mukut* ek or gir gaya! Wo kehlaaya *Parshvamauli*.", pad=.3),
 L("kuber", "KU", KU, "रावण! जो जैसा बोता है, वैसा ही काटता है। पाप का रास्ता नरक तक जाता है!", "Ravan! Jo jaisa *bota* hai, waisa hi *kaatta* hai. Paap ka raasta narak tak jaata hai!", pad=.3),
 L("mantri", "N", N, "मारीच आदि मंत्री भाग गए। कुबेर की गदा सिर पर पड़ी, पर रावण हिला तक नहीं।", "*Marich* aadi mantri bhaag gaye. Kuber ki *gada* sir par padi, par Ravan hila tak nahi.", pad=.3),
 L("astra", "N", N, "कुबेर ने छोड़ा आग्नेय अस्त्र, तो रावण ने वरुण अस्त्र से उसे काट दिया।", "Kuber ne chhoda *Aagneya astra*, to Ravan ne *Varun astra* se use kaat diya.", pad=.3),
 L("maaya", "N", N, "फिर रावण ने माया से रूप बदले: कभी बादल, कभी पर्वत, कभी सागर, कभी पेड़!", "Phir Ravan ne *maaya* se roop badle: kabhi *baadal*, kabhi parvat, kabhi *saagar*, kabhi ped!", pad=.3),
 L("gira", "N", N, "आखिर रावण की गदा कुबेर के सिर पर पड़ी, और वे गिरे, जैसे जड़ से कटा अशोक का पेड़।", "Aakhir Ravan ki gada Kuber ke sir par padi, aur wo gire, jaise jad se kata *Ashok ka ped*.", pad=.3),
 L("rishi", "N", N, "पद्म आदि ऋषि बेहोश कुबेर को आकाश के रास्ते नंदन वन ले गए।", "Padma aadi rishi behosh Kuber ko aakaash ke raaste *Nandan van* le gaye.", pad=.3),
 L("pushpak", "N", N, "और जीत की निशानी, रावण ने छीन लिया कुबेर का पुष्पक विमान!", "Aur jeet ki nishaani, Ravan ne chheen liya Kuber ka *Pushpak vimaan!*", pad=.4),
 L("end", "N", N, "अगले भाग में: रावण ने कैलाश उठाना चाहा, और मिला नया नाम!", "Agle bhaag mein: Ravan ne *Kailash* uthaana chaaha, aur mila *naya naam!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, mani=1, teen=3, dhoom=2, mukut=3, kuber=0, mantri=2, astra=2, maaya=2, gira=3, rishi=0, pushpak=1, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65, .3), (98, .2), (131, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .21 * q + f))
    sc = [262, 294, 311, 392, 415, 523]; r = random.Random(17)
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
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": [au.add(f, s + h, clang(), .35) or au.add(f, s + h, boom(.8), .5) for h in (.25, D * .45, D * .75)]
        if n == "teen": [au.add(f, s + h + o, clang(), .25) for h in (.35, 1.15, 1.95, 2.75) for o in (0, D / 2) if h + o < D]
        if n == "dhoom": au.add(f, s + D * .28, clang(), .3); au.add(f, s + D * .62, boom(1.2), .7)
        if n == "mukut": [wh(s + D * k, .3, .35) for k in (.08, .2, .32)]; au.add(f, s + D * .66, boom(1.2), .7); au.add(f, s + D * .66 + .2, clang(), .3)
        if n == "mantri": au.add(f, s + D * .62, boom(1.3), .7)
        if n == "astra": wh(s + .2, .5, 1.5); wh(s + D * .45, .5, 1.5)
        if n == "maaya": [au.add(f, s + .5 + k * (D - .5) / 4, au.bell(440 + 110 * k, 1.5), .2) for k in range(4)]
        if n == "gira": au.add(f, s + D * .35, boom(1.5), .9); au.add(f, s + D * .35 + .7, boom(1.0), .5)
        if n == "rishi": au.add(f, s + .3, au.bell(660, 2.5), .2)
        if n == "pushpak": wh(s + .2, .4, 1.2); au.add(f, s + D * .5, au.bell(880, 2.0), .2)
        if n == "end": au.add(f, s + .8, boom(1.4), .6)
if __name__ == "__main__": run("bhaag017", LINES, SH, ("RAMAYAN  |  BHAAG 17", "RAVAN AUR KUBER"), mus, fx)
