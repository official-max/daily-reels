"""Ramayan bhaag 16 (Uttar kaand, sarg 14): Ravan and the Yakshas. Ravan sets out with six ministers (Mahodara,
Prahasta, Marica, Shuka, Sarana, Dhumraksha), crosses cities, rivers, hills and forests and reaches Mount Kailash. The
Yakshas, afraid, tell Dhanada (Kuber), who lets them fight. The armies clash as if the mountains split; each of Ravan's
companions fights a thousand Yakshas. Ravan, swinging his mace like Kala's sceptre, destroys their army as fire burns dry
grass. Dhanada sends the Yaksha Samyodhakantaka, who strikes Marica down like a star falling from Kailash; Marica
recovers, fights, and the Yaksha flees. At the outer gate a doorkeeper Yaksha seizes Ravan; Ravan breaks the door; the
doorkeeper strikes him with a door-post, but Ravan is unhurt by Svayambhu's boon, strikes back with the same post and
the Yaksha turns to dust and vanishes. The other Yakshas throw away their arms and hide in rivers and caves.
Script: scripts/016.md. New design: Marich (comes back in Aranya kaand) added to cast/ramayan.json. Samyodhakantaka, the
doorkeeper and the yaksha soldiers are one-time factory designs. 60 fps.
    python engine/bhaag016.py preview   -> out/preview_bhaag016.jpg
    python engine/bhaag016.py           -> out/sample_bhaag016.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, aura, vig, stars, thump, boom, clang, GY, tree
import factory as fa
from bhaag001 import petals
from bhaag003 import city, sparkle
from bhaag006 import wgrad, walker
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: Ravan, Prahasta, Marich, Kuber from the design file; yakshas one-time
CASTF = fa.load()
YAK = [fa.auto("sainik", k, CASTF, f"Yaksh {k}") for k in (61, 64, 67)]
KANTAK = fa.auto("sainik", 71, CASTF + YAK, "Sanyodhakantak")
DWARPAL = dict(fa.auto("sainik", 77, CASTF + YAK + [KANTAK], "Dwarpal"), build="strong", size=1.08)
for sp in CASTF + YAK + [KANTAK, DWARPAL]: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
Y3 = tuple(s["name"].lower().replace(" ", "") for s in YAK)

def stambh(c, a, b):
    """The door-post of the gate, a heavy wooden beam with gold bands."""
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; u, n = (dx / L, dy / L), (-dy / L, dx / L)
    pt = lambda q, w: (a[0] + u[0] * q + n[0] * w, a[1] + u[1] * q + n[1] * w)
    shape(c, poly([pt(-60, -26), pt(300, -32), pt(300, 32), pt(-60, 26)]), (150, 96, 60), 6)
    for q in (-30, 120, 270): shape(c, poly([pt(q, -36), pt(q + 22, -36), pt(q + 22, 36), pt(q, 36)]), (240, 190, 60), 4)
rig.CAST["ravang"] = dict(rig.CAST["ravan"], weapon=rig.gada)        # the chapter gives Ravan a mace in this battle
rig.CAST["ravans"] = dict(rig.CAST["ravan"], weapon=stambh)          # and then the door-post he wrests from the guard
rig.CAST["dwarpal"]["weapon"] = stambh

def fy(z, g=GY + 10): return g - 470 / z      # camera centre that keeps the feet just above the captions

# ---------------- places, painted once
def p_ran(c):
    """The battlefield below Kailash: smoky orange sky, the great white peak behind, grey rocks."""
    r = random.Random(1601); wgrad(c, [(0, (70, 40, 60)), (.5, (220, 130, 80)), (1, (240, 200, 150))], -320, H + 320)
    shape(c, poly([(-40, 1300), (300, 760), (470, 420), (540, 360), (610, 420), (820, 760), (1120, 1300)]), (200, 196, 214), 6)
    shape(c, poly([(380, 610), (470, 420), (540, 360), (610, 420), (700, 610), (620, 560), (560, 640), (500, 560), (440, 640)]), (255, 255, 255), 4)
    mountains(c, r, 1080, 160, (140, 110, 120), None)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1280, W + 320, H + 320), fill((120, 100, 100)))
    for _ in range(30): x, y = r.uniform(-260, W + 260), r.uniform(1300, 1900); shape(c, oval(x, y, r.uniform(16, 40), r.uniform(10, 20)), (150, 130, 128), 3)
def p_raah(c):
    """The road north: a green valley, a winding river, forests and blue hills, a far city behind."""
    r = random.Random(1611); wgrad(c, [(0, (90, 160, 230)), (.6, (210, 230, 240)), (1, (130, 180, 110))], -320, H + 320)
    mountains(c, r, 900, 260, (120, 150, 190), (245, 248, 255))
    city(c, r, 180, 860, 120)
    mountains(c, r, 1100, 120, (90, 140, 100), None)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1200, W + 320, H + 320), fill((110, 170, 90)))
    shape(c, smooth([(-320, 1260), (300, 1230), (900, 1250), (1400, 1230), (1400, 1290), (900, 1310), (300, 1290), (-320, 1320)]), (80, 150, 200), 4)
    for x in (-180, -40, 980, 1140, 1260): tree(c, x, 1250, r.uniform(500, 640), r, (50, 120, 70))
def p_kailash(c):
    """Mount Kailash at dawn, rose-gold sky, the peak in the middle, snowfields."""
    r = random.Random(1621); wgrad(c, [(0, (50, 60, 120)), (.55, (240, 170, 170)), (1, (250, 230, 220))], -320, H + 320)
    glow(c, 540, 700, 520, (255, 230, 200), .5)
    shape(c, poly([(-120, 1300), (260, 800), (460, 470), (560, 380), (660, 470), (860, 800), (1200, 1300)]), (180, 180, 210), 6)
    shape(c, poly([(370, 640), (460, 470), (560, 380), (660, 470), (760, 640), (680, 590), (610, 680), (540, 590), (470, 690)]), (255, 255, 255), 4)
    mountains(c, r, 1130, 160, (200, 205, 230), (255, 255, 255))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1290, W + 320, H + 320), fill((235, 238, 248)))
    for y in (1360, 1500, 1700): c.drawLine(-320, y, W + 320, y, line((200, 205, 225), 4, .6))
def p_kosh(c):
    """Kuber's hall in Alaka: white marble, green-gold arches, heaps of gold and jewels at the sides."""
    r = random.Random(1631); wgrad(c, [(0, (30, 70, 60)), (.6, (120, 180, 150)), (1, (230, 240, 220))], -320, H + 320)
    for x in range(-220, W + 320, 270):
        c.drawPath(smooth([(x, 1280), (x, 640), (x + 135, 470), (x + 270, 640), (x + 270, 1280)], False), line((250, 210, 80), 26))
    glow(c, 540, 800, 520, (255, 240, 180), .4)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1270, W + 320, H + 320), fill((235, 235, 225)))
    for x in (-120, 1200):
        for i in range(26): shape(c, oval(x + r.uniform(-150, 150), 1270 - r.uniform(0, 120) * (1 - abs(i - 13) / 13), 26, 14), r.choice([(250, 200, 50), (255, 220, 90), (60, 200, 130)]), 3)
    for y in (1330, 1460, 1650): c.drawLine(-320, y, W + 320, y, line((200, 200, 190), 3, .6))
def p_dwar(c):
    """The outer gate of Kuber's city at dusk: silver-white walls, a big carved doorway, green jewels."""
    r = random.Random(1641); wgrad(c, [(0, (40, 50, 100)), (.6, (150, 150, 200)), (1, (220, 210, 230))], -320, H + 320); stars(c, r, 40, 600)
    c.drawRect(skia.Rect.MakeLTRB(-320, 520, W + 320, 1290), fill((225, 225, 236)))
    for x in range(-300, W + 320, 120): c.drawRect(skia.Rect.MakeLTRB(x, 480, x + 70, 520), fill((225, 225, 236)))
    shape(c, poly([(300, 1290), (300, 640), (540, 500), (780, 640), (780, 1290)]), (150, 100, 70), 7)
    c.drawLine(540, 560, 540, 1290, line((90, 56, 40), 8))
    for y in (700, 900, 1100): c.drawLine(310, y, 770, y, line((240, 190, 60), 12))
    for x in (250, 830): shape(c, poly([(x - 40, 1290), (x - 40, 600), (x + 40, 600), (x + 40, 1290)]), (240, 240, 250), 5); c.drawCircle(x, 640, 18, fill((40, 200, 130)))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1290, W + 320, H + 320), fill((170, 160, 180)))
def p_gufa(c):
    """Rivers and caves in the hills at dusk, where the Yakshas hide."""
    r = random.Random(1651); wgrad(c, [(0, (40, 40, 90)), (.6, (170, 120, 140)), (1, (90, 80, 90))], -320, H + 320)
    shape(c, poly([(-320, 1290), (-320, 640), (0, 560), (300, 700), (420, 1290)]), (110, 96, 110), 6)
    shape(c, smooth([(-40, 1290), (-30, 1040), (80, 960), (200, 1040), (220, 1290)]), (30, 20, 34), 5)
    shape(c, poly([(640, 1290), (760, 760), (1000, 660), (1400, 760), (1400, 1290)]), (100, 88, 104), 6)
    shape(c, smooth([(860, 1290), (880, 1100), (980, 1040), (1080, 1100), (1100, 1290)]), (30, 20, 34), 5)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1280, W + 320, H + 320), fill((96, 84, 80)))
    shape(c, smooth([(-320, 1560), (300, 1500), (800, 1540), (1400, 1500), (1400, 1760), (800, 1800), (300, 1740), (-320, 1800)]), (70, 110, 160), 5)

# ---------------- things
def flash(c, t, at, a=.6, rgb=(255, 240, 220)): c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .12)))
def ash(c, T, n, seed, rgb=(255, 140, 50)):
    """Sparks and ash rising, like fire running through dry grass."""
    r = random.Random(seed)
    for i in range(n):
        x0, v, ph = r.uniform(-100, W + 100), r.uniform(120, 260), r.uniform(0, 9); y = 1500 - ((T + ph) * v) % 1300; x = x0 + 30 * sin(T * 2 + i)
        c.drawCircle(x, y, 6 + i % 3 * 3, fill(rgb, .8)); c.drawCircle(x, y, 18, fill(rgb, .18))
def star(c, t, x, y, a=1.):
    """A falling star streaking down onto x, y (t = 0..1)."""
    if not 0 <= t <= 1: return
    sx, sy = x + 520 * (1 - t), y - 900 * (1 - t)
    for i in range(10): q = i / 10; c.drawCircle(sx + 52 * q * 5, sy - 90 * q * 5, 22 * (1 - q), fill((255, 240, 170), a * (1 - q)))
    glow(c, sx, sy, 90, (255, 230, 150), .5 * a)
def weapons_on_ground(c):
    for x, a in ((360, 10), (520, -16), (700, 6)):
        c.save(); c.translate(x, 1420); c.rotate(a); shape(c, poly([(-110, -6), (110, -10), (130, 0), (110, 10), (-110, 6)]), (196, 206, 218), 4); c.restore()
def fade(c, a, draw):
    c.saveLayerAlpha(None, int(255 * max(0., min(1., a)))); draw(); c.restore()

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    hits = [D * .25, D * .55, D * .85]; sx, sy = punchcam(t, [(h, 1.1) for h in hits], amp=18); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.04 - .03 * u, 560, 980); bg(c, "ran", p_ran, -30 * u)
    ph = min([(t - h) for h in hits if t >= h - .3] or [9])
    n = "wind" if -.3 <= ph < 0 else "strike" if 0 <= ph < .35 else "guard"
    stand(c, Y3[0], "hit" if 0 <= ph < .5 else "guard", 860, T, .96, -1, GY + 20, weapon=True, mood="angry")
    stand(c, "ravang", n, 380, T, 1.0, 1, GY + 30, weapon=True, mood="angry")
    for h in hits: dust(c, 820, GY + 10, t - h, 10, 200)
    embers(c, T, 26, (255, 170, 80)); vig(c)
def s_kooch(c, t, D, tk, T):
    u = ss(t / D); z = .96; cam(c, z, 540, fy(z)); bg(c, "raah", p_raah, 120 - 240 * u)
    a = 10 * t
    walker(c, "marich", 70 + a, T + .3, .86, 1, GY - 10)
    walker(c, "prahasta", 290 + a, T + .6, .9, 1, GY)
    walker(c, "ravan", 700 + a, T, 1.0, 1, GY + 10, "angry")
    vig(c)
def s_kailash(c, t, D, tk, T):
    u = ss(t / D); z = 1.04 + .06 * u; cam(c, z, 540, fy(z)); bg(c, "kailash", p_kailash, -30 * u)
    k = ss((t - .5) / .6)
    stand(c, "ravan", "point", 430, T, 1.0, 1, GY + 10, weapon=False, mood="angry", a1u=82 + 60 * k, a1f=92 + 60 * k, head=-10 * k)
    q = ss((t - D * .35) / (D * .6))
    for i, w in enumerate(Y3[:2]):
        fade(c, 1 - ss((q - .7) / .3), lambda: walker(c, w, 820 + 120 * i + 500 * q, T + i * .2, .8, 1, GY - 20 + 20 * i, "sad", 11.))
    sparkle(c, T, 8, 1623, 300, 800, 380, 700); vig(c)
def s_khabar(c, t, D, tk, T):
    u = ss(t / D); z = 1.16 + .06 * u; cam(c, z, 560, fy(z)); bg(c, "kosh", p_kosh, 30 * u)
    sparkle(c, T, 10, 1633, 0, 1080, 900, 1300)
    k = ss((t - D * .55) / .4)
    stand(c, "kuber", "talk" if t < D * .55 else "point", 360, T, 1.0, 1, GY + 10, weapon=False, mood="n", a1u=55 + 35 * k + 8 * sin(T * 2), a1f=115 - 20 * k)
    stand(c, Y3[1], "kneel" if t < D * .55 else "namaste", 820, T, .92, -1, GY + 10, weapon=False, mood="sad", head=14)
    vig(c)
def s_takraav(c, t, D, tk, T):
    half = t >= D / 2; tt = t - D / 2 if half else t; hit = [.45, 1.25, 2.05, 2.85]
    sx, sy = punchcam(tt, [(h, .9) for h in hit], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.12; cam(c, z, 540, fy(z)); bg(c, "ran", p_ran, 80 - 160 * u)
    ph = min([(tt - h) for h in hit if tt >= h - .3] or [9]); n = "wind" if ph < 0 or ph > .6 else "strike"
    who, foe = ("prahasta", Y3[1]) if not half else ("marich", Y3[2])
    if half: stand(c, who, "hero" if ph > .2 or ph < 0 else "punch", 340, T, .98, 1, GY + 20, weapon=True, mood="angry", a1u=88, a1f=92)
    else: stand(c, who, n, 340, T, .98, 1, GY + 20, weapon=True, mood="angry")
    stand(c, foe, "hit" if 0 <= ph < .5 else "guard", 740, T, .92, -1, GY + 10, weapon=True, mood="angry")
    for h in hit: dust(c, 720, GY, tt - h, 8, 180)
    flash(c, t, D / 2, .5); vig(c)
def s_gada(c, t, D, tk, T):
    hits = [D * .2, D * .5, D * .8]; sx, sy = punchcam(t, [(h, 1.2) for h in hits], amp=20); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.1 + .04 * u, 560, 970); bg(c, "ran", p_ran, 20 * u)
    c.drawPaint(fill((120, 30, 0), .18))
    ph = min([(t - h) for h in hits if t >= h - .35] or [9])
    n = "wind" if ph < 0 or ph > .7 else "strike" if ph < .35 else "follow"
    k = sum(ss((t - h) / .5) for h in hits)
    fade(c, 1 - .3 * k, lambda: stand(c, Y3[0], "hit" if 0 <= ph < .6 else "stagger", 880 + 30 * k, T, .9, -1, GY + 20, weapon=False, mood="sad"))
    stand(c, "ravang", n, 450, T, 1.02, 1, GY + 30, weapon=True, mood="angry")
    ash(c, T, 30, 1661); vig(c)
def s_kantak(c, t, D, tk, T):
    hit = D * .55; sx, sy = punchcam(t, [(hit, 1.5)], amp=22); c.translate(sx, sy)
    u = ss(t / D); z = 1.12; cam(c, z, 540, fy(z)); bg(c, "kailash", p_kailash, 40 * u)
    q = ss((t - hit + .4) / .4)
    stand(c, "sanyodhakantak", "wind" if q < 1 else "follow", 780 - 60 * ss(t / hit), T, 1.0, -1, GY + 10, weapon=True, mood="angry")
    if t < hit: stand(c, "marich", "guard", 300, T, .98, 1, GY + 10, weapon=True, mood="angry")
    else:
        k = ss((t - hit) / .5)
        stand(c, "marich", "hit" if k < .5 else "down", 330 - 60 * k, T, .98, 1, GY + 10, weapon=False, mood="sad")
    star(c, (t - hit + .5) / .5, 330, 1200)
    vig(c)
def s_uth(c, t, D, tk, T):
    u = ss(t / D); z = 1.12; cam(c, z, 540, fy(z)); bg(c, "kailash", p_kailash, 40 - 40 * u)
    k = ss((t - .2) / .9); hit = D * .45; ph = t - hit
    if k < 1: stand(c, "marich", "down" if k < .3 else "kneel" if k < .7 else "stand", 300, T, .98, 1, GY + 10, weapon=False, mood="angry")
    else: stand(c, "marich", "wind" if ph < -.3 else "punch" if ph < .5 else "hero", 300 + 60 * ss(ph / .4), T, .98, 1, GY + 10, weapon=True, mood="angry", **({"a1u": 88, "a1f": 92} if ph > .5 else {}))
    if t < hit + .3: stand(c, "sanyodhakantak", "guard" if t < hit else "hit", 740, T, 1.0, -1, GY + 10, weapon=True, mood="angry")
    else:
        q = ss((t - hit - .3) / 1.2); fade(c, 1 - ss((q - .6) / .4), lambda: walker(c, "sanyodhakantak", 740 + 520 * q, T, 1.0, 1, GY + 10, "sad", 11.))
    dust(c, 700, GY, t - hit, 10, 200); vig(c)
def s_dwar(c, t, D, tk, T):
    hit = D * .62; sx, sy = punchcam(t, [(D * .3, .8), (hit, 1.5)], amp=20); c.translate(sx, sy)
    u = ss(t / D); z = .96 + .03 * u; cam(c, z, 540, fy(z)); bg(c, "dwar", p_dwar)
    if t > hit: cracks(c, 560, 900, t - hit, 260)
    grab = ss((t - D * .25) / .4)
    stand(c, "dwarpal", "block" if grab < 1 else "punch", 840 - 20 * grab, T, 1.0, -1, GY + 10, weapon=False, mood="angry")
    x = 330 + 70 * ss(t / (D * .25))
    if t < D * .25: walker(c, "ravan", x, T, 1.0, 1, GY + 20, "angry")
    else: stand(c, "ravan", "punchw" if t < hit - .2 else "punch" if t < hit + .4 else "roar", x, T, 1.0, 1, GY + 20, weapon=False, mood="angry")
    dust(c, 560, GY - 20, t - hit, 14, 260); flash(c, t, hit, .4); vig(c)
def s_prahaar(c, t, D, tk, T):
    hit = D * .3; sx, sy = punchcam(t, [(hit, 1.4)], amp=22); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.02 + .04 * u, 560, 1010); bg(c, "dwar", p_dwar, 60)
    k = ss((t - hit - .2) / .6)
    if k > 0: aura(c, 410, 980, T, 380 * (.6 + .4 * k), (255, 220, 120))
    q = ss((t - hit + .35) / .35)
    stand(c, "dwarpal", "wind" if q < 1 else "follow", 860, T, 1.0, -1, GY + 20, weapon=True, mood="angry")
    stand(c, "ravan", "hit" if 0 <= t - hit < .35 else "hero", 410, T, 1.0, 1, GY + 30, weapon=False, mood="angry")
    flash(c, t, hit, .55); vig(c)
def s_dhool(c, t, D, tk, T):
    hit = D * .4; sx, sy = punchcam(t, [(hit, 1.6)], amp=24); c.translate(sx, sy)
    u = ss(t / D); cam(c, 1.02 + .04 * u, 560, 1010); bg(c, "dwar", p_dwar, -60)
    q = ss((t - hit + .4) / .4)
    stand(c, "ravans", "wind" if q < 1 else "follow" if t < hit + .8 else "hero", 410, T, 1.0, 1, GY + 30, weapon=True, mood="angry")
    a = 1 - ss((t - hit) / .7)
    if a > 0: fade(c, a, lambda: stand(c, "dwarpal", "guard" if t < hit else "hit", 860, T, 1.0, -1, GY + 20, weapon=False, mood="angry"))
    for i in range(3): dust(c, 860, GY - 120 - 160 * i, (t - hit) * .7 - i * .08, 14, 260, (200, 190, 180), 5 + i)
    flash(c, t, hit, .5); vig(c)
def s_bhaag(c, t, D, tk, T):
    u = ss(t / D); z = 1.08; cam(c, z, 540, fy(z)); bg(c, "gufa", p_gufa, 40 - 80 * u)
    weapons_on_ground(c)
    for i, (w, x0, x1) in enumerate(((Y3[0], 620, 120), (Y3[1], 340, -60), (Y3[2], 560, 1000))):
        q = ss((t - .3 * i) / (D * .7)); d = 1 if x1 > x0 else -1
        fade(c, 1 - ss((q - .75) / .25), lambda: walker(c, w, x0 + (x1 - x0) * q, T + i * .3, .86 - .04 * i, d, GY - 10 + 20 * i, "sad", 11.))
    vig(c)
def s_end(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.8, .9), (2.0, .9)]); c.translate(sx, sy)
    u = ss(t / D); z = 1.0 + .04 * u; cam(c, z, 560, fy(z)); bg(c, "kailash", p_kailash, -40 * u)
    stand(c, "kuber", "hero", 940, T, 1.0, -1, GY + 10, weapon=True, mood="angry")
    k = sin(T * 3)
    stand(c, "ravang", "wind" if k > 0 else "guard", 360, T, 1.0, 1, GY + 20, weapon=True, mood="angry")
    petals(c, T, 14, 1661); vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "अपने ही बड़े भाई कुबेर के घर पर रावण का हमला! क्या यक्ष उसे रोक पाए?", "Apne hi bade bhai *Kuber* ke ghar par Ravan ka *hamla*! Kya yaksh use rok paaye?", pad=.3),
 L("kooch", "N", N, "दूत को मारकर रावण अपने छह मंत्रियों के साथ निकला: महोदर, प्रहस्त, मारीच, शुक, सारण और धूम्राक्ष।", "Doot ko maarkar Ravan apne *chhah mantriyon* ke saath nikla: Mahodar, *Prahast*, *Marich*, Shuk, Saran aur Dhoomraksh.", pad=.3),
 L("kailash", "N", N, "नगर, नदियाँ, पर्वत और वन पार करके वह कैलाश पर्वत पहुँच गया।", "Nagar, nadiyaan, parvat aur van paar karke wo *Kailash* parvat pahunch gaya.", pad=.3),
 L("khabar", "N", N, "डरे हुए यक्षों ने धनपति कुबेर को बताया, और कुबेर ने उन्हें युद्ध की आज्ञा दे दी।", "Dare hue yakshon ne *Dhanpati* Kuber ko bataaya, aur Kuber ne unhe *yuddh* ki aagya de di.", pad=.3),
 L("takraav", "N", N, "दोनों सेनाएँ टकराईं, मानो पर्वत फट गए हों! रावण के हर साथी ने हज़ार-हज़ार यक्षों से युद्ध किया।", "Dono senaayein takraayin, maano *parvat* phat gaye hon! Ravan ke har saathi ne *hazaar-hazaar* yakshon se yuddh kiya.", pad=.3),
 L("gada", "N", N, "रावण ने काल के दंड जैसी गदा घुमाई, और यक्ष सेना को ऐसे मिटाया जैसे आग सूखी घास को!", "Ravan ne *Kaal ke dand* jaisi gada ghumaayi, aur yaksh sena ko aise mitaaya jaise *aag* sookhi ghaas ko!", pad=.3),
 L("kantak", "N", N, "तब कुबेर ने भेजा यक्ष संयोधकंटक। उसके वार से मारीच ऐसे गिरा, जैसे कैलाश से टूटा तारा!", "Tab Kuber ne bheja yaksh *Sanyodhakantak*. Uske vaar se Marich aise gira, jaise Kailash se toota *taara*!", pad=.3),
 L("uth", "N", N, "पर मारीच संभला, फिर लड़ा, और यक्ष हारकर भाग गया।", "Par Marich *sambhla*, phir lada, aur yaksh *haarkar* bhaag gaya.", pad=.3),
 L("dwar", "N", N, "अब रावण नगर के बाहरी द्वार पर पहुँचा। द्वारपाल यक्ष ने उसे पकड़ लिया, तो रावण ने द्वार ही तोड़ डाला!", "Ab Ravan nagar ke bahari *dwaar* par pahuncha. Dwarpal yaksh ne use pakad liya, to Ravan ne dwaar hi *tod* daala!", pad=.3),
 L("prahaar", "N", N, "द्वारपाल ने द्वार के खंभे से रावण पर प्रहार किया, पर ब्रह्मा के वरदान से रावण को कुछ न हुआ।", "Dwarpal ne dwaar ke *khambhe* se Ravan par prahaar kiya, par *Brahma ke vardaan* se Ravan ko kuch na hua.", pad=.3),
 L("dhool", "N", N, "फिर रावण ने उसी खंभे से वार किया, और यक्ष धूल बनकर ओझल हो गया!", "Phir Ravan ne *usi khambhe* se vaar kiya, aur yaksh *dhool* bankar ojhal ho gaya!", pad=.3),
 L("bhaag", "N", N, "यह देख बाकी यक्ष हथियार फेंककर नदियों और गुफाओं में जा छिपे!", "Yeh dekh baaki yaksh *hathiyaar* phenkkar nadiyon aur *gufaon* mein ja chhipe!", pad=.4),
 L("end", "N", N, "अगले भाग में: रावण और कुबेर का युद्ध!", "Agle bhaag mein: Ravan aur *Kuber* ka *yuddh!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, kooch=1, kailash=1, khabar=0, takraav=3, gada=3, kantak=2, uth=2, dwar=2, prahaar=3, dhool=3, bhaag=1, end=3)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73, .3), (110, .2), (146, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .23 * q + f))
    sc = [294, 330, 349, 440, 466, 587]; r = random.Random(16)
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
        if n == "hook": [au.add(f, s + D * k, boom(.9), .6) for k in (.28, .62, .9)]
        if n == "kailash": au.add(f, s + .4, au.bell(880, 2.0), .15)
        if n == "khabar": au.add(f, s + .2, au.bell(660, 2.0), .2)
        if n == "takraav": [au.add(f, s + h + o, clang(), .25) for h in (.45, 1.25, 2.05, 2.85) for o in (0, D / 2) if h + o < D]
        if n == "gada": [au.add(f, s + D * k, boom(1.0), .6) for k in (.2, .5, .8)]
        if n == "kantak": wh(s + D * .55 - .5, .4, .5); au.add(f, s + D * .55, boom(1.2), .7)
        if n == "uth": au.add(f, s + D * .45, clang(), .3)
        if n == "dwar": au.add(f, s + D * .3, boom(.8), .4); au.add(f, s + D * .62, boom(1.4), .8)
        if n == "prahaar": au.add(f, s + D * .3, boom(1.2), .7); au.add(f, s + D * .3 + .3, au.bell(990, 1.8), .18)
        if n == "dhool": wh(s + D * .4 - .3, .5, .4); au.add(f, s + D * .4, boom(1.4), .8); wh(s + D * .4 + .2, .3, 1.0)
        if n == "end": au.add(f, s + .8, boom(1.0), .6); au.add(f, s + 2.0, boom(1.0), .6)
if __name__ == "__main__": run("bhaag016", LINES, SH, ("RAMAYAN  |  BHAAG 16", "YAKSHON SE YUDDH"), mus, fx)
