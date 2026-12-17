"""Ramayan bhaag 42 (Uttar kaand, sarg 32, first half): near where Ravan makes his flower offering on the sandy bank of
the Narmada, Arjun (Kartavirya, Sahasrabahu), king of Mahishmati, sports in the river with his wives; to test the
strength of his thousand arms he stays the river, which flows back towards its source and bears away all of Ravan's
flower offerings. Ravan leaves the worship half done and, pointing with his finger, sends Shuka and Sarana; they fly
west and see a man like a huge Sala tree blocking the river with his myriad arms like a dyke. Ravan: "It is Arjun!"
and rushes to fight (a dust storm, muttering clouds). Arjun's ministers raise their weapons: "you have chosen a fine
moment! Wait till the night is over, then challenge Arjun; or overcome us first". A battle on the bank; Arjun's men
tell him, he comes out of the water like the fire of dissolution, seizes a mace and scatters the rakshasas.
Prahasta hurls his flaming copper-bound weapon, Arjun deflects it and with one blow fells Prahasta like a mountain.
(The duel and the capture of Ravan are the second half: bhaag 43.)
Script: scripts/042.md. Ravan, Prahasta from cast/ramayan.json; Sahasrabahu (Arjun), Shuk, Saran newly added there.
Arjun's ministers and soldiers are one-time people. 60 fps.
    python engine/bhaag042.py preview   -> out/preview_bhaag042.jpg
    python engine/bhaag042.py           -> out/sample_bhaag042.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, stars
import factory as fa
from front import front
from bhaag001 import petals
from bhaag005 import fire
from bhaag006 import wgrad, cloudbank
from bhaag015 import splash
from bhaag023 import flash
from bhaag034 import hy, sparks
from bhaag041 import shivling, heap, altar, water_over, in_water, floaters, current, drops
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast (approved designs, unchanged) + one-time people
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Prahasta", "Sahasrabahu", "Shuk", "Saran"): rig.CAST[n.lower()] = fa.make(BY[n])
for i in range(2):
    sp = fa.auto("sainik", 4201 + i, CASTF, f"mantri42_{i}"); sp.update(weapon="trishul" if i else "khadga", crown="turban", top="kavach", age="old" if i else "adult")
    rig.CAST[f"mantri42_{i}"] = fa.make(sp)
for i in range(3):
    sp = fa.auto("sainik", 4211 + i, CASTF, f"sainik42_{i}"); sp.update(weapon="khadga" if i % 2 else "trishul"); rig.CAST[f"sainik42_{i}"] = fa.make(sp)

# ---------------- places, painted once (all new)
def bank(c, r, sky, water, sand, hills=(120, 110, 140), wy=1090):
    wgrad(c, sky, -320, H + 320)
    c.drawPath(poly([(-320, wy - 30), (-60, wy - 160), (240, wy - 80), (520, wy - 190), (820, wy - 90), (1100, wy - 170), (1400, wy - 70), (1400, wy + 10), (-320, wy + 10)]), fill(hills))
    c.drawRect(R(-320, wy, W + 320, 1360), fill(water))
    for i in range(16): y = wy + 20 + i * 15; x = r.uniform(-300, 1200); c.drawLine(x, y, x + r.uniform(120, 300), y, line((255, 250, 230), 3, .45))
    c.drawPath(smooth([(-320, 1360), (300, 1330), (800, 1350), (1400, 1330), (1400, H + 320), (-320, H + 320)]), fill(sand))
    for y in (1440, 1580, 1740): c.drawLine(-320, y, W + 320, y, line(mix(sand, (90, 60, 50), .12), 4, .6))
def p_pooja(c):
    """Hook: the pooja on the bank, late golden light, the calm river behind."""
    r = random.Random(4201); bank(c, r, [(0, (70, 50, 110)), (.42, (230, 140, 120)), (.6, (255, 200, 130)), (1, (110, 80, 80))], (90, 120, 170), (240, 224, 196))
    glow(c, 860, 760, 300, (255, 230, 160), .5); c.drawCircle(860, 760, 80, fill((255, 240, 200)))
def p_ulti(c):
    """The river running backwards: a dark green-grey flood, a sky turning grey."""
    r = random.Random(4202); wgrad(c, [(0, (60, 70, 100)), (.45, (150, 150, 150)), (.62, (200, 170, 140)), (1, (60, 70, 70))], -320, H + 320)
    cloudbank(c, r, 10, 150, 560, (110, 110, 130), .6, 1.0, 1.8)
    c.drawPath(poly([(-320, 1000), (0, 880), (300, 960), (700, 860), (1000, 950), (1400, 880), (1400, 1060), (-320, 1060)]), fill((80, 90, 100)))
    c.drawRect(R(-320, 1050, W + 320, H + 320), fill((50, 110, 120)))
def p_aakash(c):
    """Seen from the sky: the river far below between green hills, blocked by a giant in the water."""
    r = random.Random(4203); wgrad(c, [(0, (110, 160, 220)), (.5, (200, 220, 236)), (1, (120, 160, 130))], -320, H + 320)
    mountains(c, r, 1000, 320, (110, 140, 130), (190, 210, 200), 9)
    c.drawRect(R(-320, 980, W + 320, H + 320), fill((100, 150, 110)))
    for i in range(40): x, y = r.uniform(-300, 1400), r.uniform(1000, 2200); c.drawCircle(x, y, r.uniform(30, 70), fill((70, 120, 80), .7))
def p_tat(c):
    """The bank in the evening where the spies report: rocks, reeds, violet light."""
    r = random.Random(4204); bank(c, r, [(0, (50, 40, 90)), (.45, (170, 110, 150)), (.62, (240, 170, 130)), (1, (80, 70, 80))], (80, 100, 150), (226, 210, 186), (90, 80, 110))
    for i in range(14): x = r.uniform(-300, 1380); [c.drawLine(x + k * 10, 1360, x + k * 16 + 20, 1360 - r.uniform(90, 170), line((80, 110, 60), 6)) for k in range(4)]
def p_aandhi(c):
    """Ravan sets out: a dust storm, brown-grey sky, muttering clouds."""
    r = random.Random(4205); wgrad(c, [(0, (60, 40, 40)), (.5, (160, 120, 90)), (1, (110, 80, 60))], -320, H + 320)
    cloudbank(c, r, 14, 100, 700, (80, 60, 60), .8, 1.0, 2.0)
    c.drawRect(R(-320, 1360, W + 320, H + 320), fill((180, 140, 100)))
def p_haihay(c):
    """Arjun's camp on the bank: blue-white tents, banners, the river behind."""
    r = random.Random(4206); bank(c, r, [(0, (80, 120, 190)), (.5, (220, 200, 170)), (1, (140, 120, 100))], (70, 130, 160), (230, 214, 184))
    for x in (-160, 200, 900, 1220):
        shape(c, poly([(x - 150, 1340), (x, 1100), (x + 150, 1340)]), (240, 240, 250), 5); c.drawLine(x, 1100, x, 980, line((120, 80, 50), 8))
        c.drawPath(poly([(x, 980), (x + 90, 1000), (x, 1030)]), fill((250, 120, 24)))
def p_yuddh(c):
    """The battle on the bank: a red-orange evening sky, dust."""
    r = random.Random(4207); bank(c, r, [(0, (60, 30, 50)), (.45, (200, 90, 60)), (.62, (250, 160, 90)), (1, (90, 50, 50))], (90, 80, 110), (214, 180, 150), (80, 50, 60))
def p_jal(c):
    """Arjun rises from the river: deep blue water, a fiery sky behind."""
    r = random.Random(4208); wgrad(c, [(0, (40, 20, 50)), (.4, (180, 60, 40)), (.6, (255, 150, 60)), (1, (40, 60, 90))], -320, H + 320)
    c.drawPath(poly([(-320, 1000), (0, 900), (300, 960), (700, 870), (1000, 950), (1400, 890), (1400, 1060), (-320, 1060)]), fill((70, 40, 60)))
    c.drawRect(R(-320, 1050, W + 320, H + 320), fill((40, 90, 130)))
    for i in range(24): y = 1070 + i * 30; x = r.uniform(-300, 1200); c.drawLine(x, y, x + r.uniform(120, 300), y, line((255, 180, 110), 4, .45))
def p_takkar(c):
    """Teaser: the Narmada bank at nightfall, deep violet, two fighters."""
    r = random.Random(4209); bank(c, r, [(0, (20, 16, 50)), (.5, (90, 50, 110)), (.65, (190, 90, 90)), (1, (40, 30, 50))], (50, 60, 110), (170, 150, 140), (40, 30, 60))
    stars(c, r, 40, 600)

# ---------------- things
G = GY + 40
def P_(c, who, n, x, T, s, d, y, **k): k.setdefault("weapon", False); return stand(c, who, n, x, T, s, d, y, **k)
def bhuja(c, cx, cy, s, T, n=11, a=1., spread=1., hold=0.):
    """Sahasrabahu's thousand arms as a fan of many arms behind him (centre = between the shoulders).
    hold > 0 pushes the arms down and outwards (holding back the river)."""
    if a <= 0: return
    sk = rig.CAST["sahasrabahu"]["skin"]; gold = (255, 206, 60)
    c.saveLayerAlpha(None, int(255 * min(1., a)))
    for ring, (L1, L2, w, dk) in enumerate(((150, 140, (30, 24, 18), .34), (124, 116, (28, 22, 17), .2))):
        for side in (-1, 1):
            for i in range(n):
                q = i / (n - 1); th = (28 + 132 * q) * spread + (8 if ring else 0) + 4 * sin(T * 2.2 + i * .9 + ring) - 50 * hold * (1 - q)
                th = rad(th); bx, by = cx + side * 50 * s, cy + 16 * s
                ex, ey = bx + side * sin(th) * L1 * s, by - cos(th) * L1 * s
                b2 = th + rad(26 + 10 * sin(T * 1.7 + i))
                hx, hy_ = ex + side * sin(b2) * L2 * s, ey - cos(b2) * L2 * s
                rgb = mix(sk, (60, 20, 50), dk)
                shape(c, limb2((bx, by), (ex, ey), (hx, hy_), tuple(z * s for z in w)), rgb, 4)
                c.drawLine(*P2(ex, ey, hx, hy_, .78), *P2(ex, ey, hx, hy_, .86), line(gold, 12 * s))
                shape(c, oval(hx, hy_, 17 * s), rgb, 4)
    c.restore()
def P2(x0, y0, x1, y1, u): return (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u)
def wave(c, T, x, y, h, d=-1, rgb=(60, 130, 160)):
    """A big curling wave front at x running in direction d (foam on top)."""
    p = smooth([(x - d * 900, y + 400), (x - d * 900, y), (x - d * 300, y - h * .55), (x, y - h), (x + d * 90, y - h * .8), (x + d * 40, y - h * .45), (x + d * 160, y), (x + d * 160, y + 400)])
    c.drawPath(p, fill(rgb, .95)); c.drawPath(smooth([(x - d * 500, y - h * .4), (x - d * 160, y - h * .85), (x, y - h), (x + d * 90, y - h * .8)], False), line((236, 248, 255), 16, .9))
    for i in range(10): u = (T * 1.7 + i * .1) % 1; c.drawCircle(x + d * (60 + 120 * u), y - h * (1 - u) + 40 * u * u * 10, 12 - 8 * u, fill((236, 248, 255), 1 - u))
def flamepike(c, x, y, ang, k=1.):
    """Prahasta's copper-bound weapon with a flame at its tip."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    c.drawLine(-200, 0, 150, 0, line(INK, 26)); c.drawLine(-200, 0, 150, 0, line((190, 110, 60), 16))
    for q in (-150, -60, 30): c.drawLine(q, -10, q, 10, line((230, 150, 80), 10))
    glow(c, 190, 0, 90, (255, 170, 60), .7); c.drawPath(smooth([(150, -22), (240, -8), (290, 0), (240, 8), (150, 22)]), fill((255, 200, 80)))
    c.restore()
def fighter(c, who, ks, t, y, T, mood="angry", weapon=True):
    f = lambda q: anim(ks, t - q); return body(c, who, f(0), y, ks.s, ks.d, T, past=f, mood=mood, weapon=weapon)
def dust_storm(c, T, a=1., n=26):
    r = random.Random(4250)
    for i in range(n):
        y = r.uniform(300, 1900); x = (r.uniform(0, 1900) + T * r.uniform(300, 600)) % 1900 - 400
        c.drawCircle(x, y, r.uniform(50, 120), fill((170, 130, 90), .22 * a))
    for i in range(18): y = r.uniform(200, 1900); x = (r.uniform(0, 1900) + T * 900) % 1900 - 400; c.drawLine(x, y, x + 160, y, line((220, 190, 150), 4, .5 * a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Ravan big at his altar (face below the hook question); the river rises behind and a wave washes the flowers."""
    u = ss(t / D); z = 1.16 + .06 * u; sx, sy = punchcam(t, [(1.6, .7)], amp=10); c.translate(sx, sy)
    cam(c, z, 560, hy(z, G - 1000, 600)); bg(c, "pooja", p_pooja, -30 * u)
    wv = ss((t - .5) / 1.3)
    VT = G - 250
    shape(c, poly([(120, G + 10), (110, VT + 20), (150, VT), (490, VT), (530, VT + 20), (520, G + 10)]), (214, 190, 156), 6)
    for yy in (VT + 80, VT + 160): c.drawLine(120, yy, 520, yy, line((180, 150, 120), 5, .7))
    altar(c, 320, VT, 190); heap(c, 320, VT - 40, 1.0 * (1 - .9 * ss((t - 1.1) / .7)), 4221); shivling(c, 320, VT - 50, .85, T)
    lk = ss((t - .9) / .35)
    P_(c, "ravan", "namaste" if lk < .5 else "hero", 800, T, 1.12, -1, G, mood="happy" if lk < .5 else "angry",
       head=10 - 22 * lk + 2 * sin(T * 1.4), lean=10 - 14 * lk, a1u=42 + 30 * lk if lk < .5 else 70, a1f=140 if lk < .5 else 110)
    if wv > 0:
        x = -300 + 1100 * wv; wave(c, T, x, G - 20, 300 * (1 - .4 * wv), 1)
        floaters(c, T, G - 40, G + 200, 400, int(30 * wv), 4222)
    petals(c, T, 8, 4201); vig(c)
def s_baadh(c, t, D, tk, T):
    u = ss(t / D); z = 1.08 + .08 * u; cam(c, z, 540, hy(z, G - 1000, 420)); bg(c, "ulti", p_ulti, 40 * u)
    yb = 1080
    for k in range(6):
        y = yb + 40 + k * 110; v = 520 * (1 + k * .15)
        c.drawPath(smooth([(-500 + ((T * v) % 400) + q * 400, y + (34 if q % 2 else -20)) for q in range(7)], False), line((190, 226, 230), 18, .6))
    current(c, T, yb + 20, 1900, 650, 30, 4231); floaters(c, T, yb + 30, 1600, 560, 36, 4232)
    c.drawPath(smooth([(560, G - 40), (800, G - 70), (1400, G - 60), (1400, H + 320), (520, H + 320)]), fill((226, 206, 176)))
    splash(c, 600, G - 50, t, .8)
    P_(c, "ravan", "guard", 860, T, 1.0, -1, G + 30, mood="angry", head=8 + 4 * sin(T * 2), weapon=True)
    vig(c)
def s_ishaara(c, t, D, tk, T):
    u = ss(t / D); z = 1.06 + .05 * u; cam(c, z, 600, hy(z, G - 1000, 500)); bg(c, "tat", p_tat, -30 * u)
    pt = ss((t - .2) / .4)
    P_(c, "ravan", "point" if pt > .5 else "stand", 190, T, 1.0, 1, G, mood="angry", a1u=20 + 70 * pt, a1f=50 + 42 * pt, head=-4 + 2 * sin(T * 1.5))
    for i, (who, x0, t0) in enumerate((("shuk", 840, 1.1), ("saran", 1010, 1.4))):
        k = ss((t - t0) / 1.4)
        if k <= 0: P_(c, who, "namaste", x0, T, .95, -1, G, mood="n", head=14 + 4 * sin(T * 3 + i))
        else:
            v = pose("leap", x=x0 + 500 * k * k, j=1300 * k * k, rot=-30 * k); f = lambda q, v=v: v
            body(c, who, v, G, .95, 1, T, past=f, mood="angry", weapon=False, shadow=k < .2)
            if k < .4: dust(c, x0, G, t - t0, 10, 180, (220, 200, 170), i + 3)
    vig(c)
def s_khoj(c, t, D, tk, T):
    """First the spies' view from the sky (the giant with many arms holds back the river), then Shuk reports."""
    if t < D * .42:
        u = ss(t / (D * .42)); z = 1.0 + .12 * u; cam(c, z, 540, 1100); bg(c, "aakash", p_aakash, 0, -30 * u)
        # river from the top: wide and piled up behind (top), thin below the giant
        c.drawPath(smooth([(-320, 1000), (300, 1010), (1400, 1000), (1400, 1330), (700, 1350), (380, 1340), (-320, 1330)]), fill((70, 130, 170)))
        c.drawPath(poly([(460, 1340), (620, 1340), (640, H + 320), (440, H + 320)]), fill((90, 150, 180)))
        for i in range(8): y = 1040 + i * 36; x = (i * 230 + T * 120) % 1700 - 300; c.drawLine(x, y, x + 220, y, line((220, 240, 250), 6, .6))
        X, Y, s = 540, 1450, .62
        bhuja(c, X, Y - 468 * s, s, T, 10, 1., 1.05, .8)
        c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Blend(col((40, 30, 60)), skia.BlendMode.kSrcATop))); front(c, "sahasrabahu", X, Y, s, T, sit=0, arms="rest", shadow=False); c.restore()
        c.drawRect(R(-320, Y - 170, W + 320, Y - 150), fill((236, 248, 255), .8)); c.drawRect(R(-320, Y - 150, W + 320, H + 320), fill((70, 130, 170), .9))
        for i in range(10): xx = 540 + (i - 5) * 120 + 20 * sin(T * 3 + i); c.drawCircle(xx, Y - 168, 18, fill((236, 248, 255), .9))
        # the two spies hovering in front, small and dark (seen from behind)
        for i, x in enumerate((180, 900)):
            v = pose("fly", x=x, rot=40, head=-20); body(c, "shuk" if i == 0 else "saran", v, 900 + 20 * sin(T * 2 + i), .55, 1 if i == 0 else -1, T, past=lambda q, v=v: v, weapon=False, shadow=False)
        vig(c)
    else:
        t2 = t - D * .42; u = ss(t2 / (D * .58)); z = 1.42 + .08 * u; cam(c, z, 670, hy(z, G - 700, 600)); bg(c, "tat", p_tat, 30 * u)
        P_(c, "saran", "namaste", 800, T, .95, -1, G, mood="sad", head=16 + 6 * sin(T * 2.4))
        P_(c, "shuk", "talk", 540, T, .97, -1, G, talk=tk.get("SK", 0), mood="sad", a1u=55, a1f=118, head=-6 + 3 * sin(T * 1.6))
        vig(c)
def s_naam(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.25, .8)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.5 + .1 * u; cam(c, z, 540, hy(z, G - 980, 470)); bg(c, "aandhi", p_aandhi, -60 * u)
    for k in range(3):
        b = (T * 1.3 + k * .37) % 1.6
        if b < .12: c.drawPaint(fill((255, 240, 220), .25 * (1 - b / .12)))
    P_(c, "ravan", "talk" if t < D * .6 else "guard", 520, T, 1.12, 1, G, talk=tk.get("RV", 0), mood="angry", a1u=60, a1f=118, head=-8 + 3 * sin(T * 1.2), weapon=True)
    dust_storm(c, T, .4 + .6 * u); vig(c)
def s_mantri(c, t, D, tk, T):
    u = ss(t / D); z = 1.24 + .06 * u; cam(c, z, 720, hy(z, G - 990, 520)); bg(c, "haihay", p_haihay, -30 * u)
    P_(c, "mantri42_1", "guard", 1070, T, .94, -1, G, mood="angry", head=4 + 3 * sin(T * 2), weapon=True)
    P_(c, "mantri42_0", "talk", 860, T, .98, -1, G, talk=tk.get("MN", 0), mood="angry", a1u=58, a1f=120, head=-4 + 2 * sin(T * 1.3), weapon=True)
    P_(c, "ravan", "stand", 330, T, 1.06, 1, G, mood="angry", head=-6 + 4 * sin(T * .9), a1u=30 + 8 * sin(T * 1.3), a1f=60)
    vig(c)
def s_yuddh(c, t, D, tk, T):
    hits = [(.6, .9), (1.6, .8), (2.6, .9)]; sx, sy = punchcam(t, hits, amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.04 + .08 * u; cam(c, z, 640, hy(z, G - 1000, 430)); bg(c, "yuddh", p_yuddh, 40 * u)
    for i, (x, t0) in enumerate(((800, .6), (960, 1.6), (1110, 2.6))):
        k = ss((t - t0) / .5)
        mood = "sad" if k > 0 else "angry"
        P_(c, f"sainik42_{i}", "hit" if k > 0 else "guard", x + 160 * k, T, .9, -1, G, mood=mood, head=10 * k, weapon=True)
        burst(c, x - 60, G - 380, t - t0, 140)
    ph = t % 1.0
    pr_x = 300 + 100 * min(1., t / 2.8)
    ks = Keys(1, 1.08, [(0, pose("wind", x=pr_x), "io"), (.5, pose("strike", x=pr_x + 60), "hit"), (.8, pose("follow", x=pr_x + 70), "out"), (1.0, pose("wind", x=pr_x), "io")])
    fighter(c, "prahasta", ks, ph, G, T)
    dust(c, 700, G, t % 1.0, 8, 200, (200, 160, 120), 5); sparks(c, T, 10, 700, G - 100, .6); vig(c)
def s_arjun(c, t, D, tk, T):
    """Payoff: Sahasrabahu rises from the river like fire, his arms open behind him like a fan."""
    u = ss(t / D); z = 1.18 + .1 * u; cam(c, z, 540, hy(z, G - 1000, 430)); bg(c, "jal", p_jal, 0, -30 * u)
    rise = ss((t - .3) / 2.2); s = 1.12; y = G + 420 * (1 - rise); wy = G - 300
    glow(c, 540, y - 560 * s, 520, (255, 150, 60), .55 + .1 * sin(T * 3))
    sp = ss((t - 1.2) / 1.6)
    in_water(c, lambda: (bhuja(c, 540, y - 468 * s, s, T, 11, sp, .3 + .7 * sp), front(c, "sahasrabahu", 540, y, s, T, sit=0, arms=("rest", "abhay", ss((t - 2.6) / .6)), mood="angry", shadow=False)), wy)
    water_over(c, T, wy, rgb=(40, 90, 130))
    drops(c, T, 540, wy - 600, 200, 18, 1 - rise * .7); splash(c, 540, wy, t, max(0., 1 - t / 1.4))
    vig(c)
def s_prahasta(c, t, D, tk, T):
    """Prahasta hurls his flaming weapon, Arjun deflects it with his mace and fells Prahasta with one blow."""
    hits = [(2.95, .7), (4.45, 1.0)]; sx, sy = punchcam(t, hits, amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .05 * u; cam(c, z, 560, hy(z, G - 1000, 360)); bg(c, "yuddh", p_yuddh, -30 * u)
    t = t - 1.4
    pk = Keys(1, 1.06, [(0, pose("guard", x=260), "io"), (.6, pose("wind", x=240), "io"), (1.0, pose("strike", x=300), "hit"), (1.5, pose("guard", x=300), "io"),
                        (2.95, pose("guard", x=300), "io"), (3.1, pose("hit", x=300), "out"), (3.7, pose("down", x=360), "io")])
    ak = Keys(-1, 1.12, [(0, pose("guard", x=920), "io"), (1.4, pose("guard", x=920), "io"), (1.55, pose("block", x=910), "out"), (2.1, pose("guard", x=900), "io"),
                         (2.6, pose("wind", x=880), "io"), (3.0, pose("strike", x=680), "hit"), (3.4, pose("follow", x=660), "out"), (4.4, pose("guard", x=880), "io")])
    va = anim(ak, t); J = solve(va, rig.CAST["sahasrabahu"]["bulk"]); sh = world(J["sh"], va, G, ak.s, ak.d)
    bhuja(c, sh[0], sh[1], ak.s * .72, T, 9, .95, .95)
    fighter(c, "prahasta", pk, t, G, T, mood="angry" if t < 3.0 else "sad")
    fighter(c, "sahasrabahu", ak, t, G, T, mood="angry")
    if 1.0 <= t < 1.55: k = (t - 1.0) / .55; flamepike(c, 420 + 170 * k, G - 520 - 240 * k - 60 * sin(pi * k), -20)
    elif 1.55 <= t < 2.4: k = (t - 1.55) / .85; flamepike(c, 600 - 300 * k, G - 760 - 600 * k + 500 * k * k, -200 * k - 30, 1)
    burst(c, 610, G - 780, t - 1.55, 130); burst(c, 380, G - 420, t - 3.05, 220, (255, 200, 120))
    if t > 3.6: dust(c, 300, G, t - 3.6, 14, 300, (200, 160, 120), 7)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: Ravan and Arjun face each other, maces ready."""
    sx, sy = punchcam(t, [(.6, .8), (2.0, .6)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = .94 + .05 * u; cam(c, z, 540, hy(z, G - 1000, 440)); bg(c, "takkar", p_takkar, -30 * u)
    ap = ss(t / 1.2)
    va = pose("guard", x=990 - 50 * ap); J = solve(va, rig.CAST["sahasrabahu"]["bulk"]); sh = world(J["sh"], va, G, 1.1, -1)
    bhuja(c, sh[0], sh[1], 1.0, T, 9, .9, .95)
    P_(c, "ravan", "guard", 90 + 50 * ap, T, 1.12, 1, G, mood="angry", head=-4 + 3 * sin(T * 2), weapon=True)
    P_(c, "sahasrabahu", "guard", 990 - 50 * ap, T, 1.1, -1, G, mood="angry", head=-4 + 3 * sin(T * 2 + 1), weapon=True)
    for k, at in enumerate((.6, 2.0)): burst(c, 560, G - 620, t - at, 140)
    sparks(c, T, 12, 540, G - 200, .7); vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+10%", "+6Hz"), "सोचो, रावण की पूजा के फूल अचानक किसने बहा दिए?", "Socho, Ravan ki *pooja* ke phool achanak *kisne* baha diye?", pad=.15),
 L("baadh", "N", (S, "+12%", "+0Hz"), "नर्मदा अचानक उल्टी बहने लगी! बाढ़ आई, और पूजा अधूरी रह गई।", "Narmada achanak *ulti* behne lagi! Baadh aayi, aur pooja *adhoori* reh gayi.", pad=.15),
 L("ishaara", "N", (S, "+8%", "+0Hz"), "रावण ने उंगली से इशारा किया, और शुक-सारण पता लगाने उड़ चले।", "Ravan ne ungli se *ishaara* kiya, aur *Shuk-Saran* pata lagaane ud chale.", pad=.15),
 L("khoj", "SK", (M, "+6%", "-20Hz"), "महाराज! एक अनजान विशाल पुरुष, हज़ारों भुजाओं से नदी रोक रहा है!", "Maharaj! Ek anjaan *vishaal* purush, *hazaaron bhujaon* se nadi rok raha hai!", pad=.2),
 L("naam", "RV", (M, "+10%", "-26Hz"), "वो अर्जुन है! चलो, अभी युद्ध होगा!", "Woh *Arjun* hai! Chalo, abhi *yuddh* hoga!", pad=.2),
 L("mantri", "MN", (M, "-4%", "-14Hz"), "राजा अभी रानियों के साथ हैं। रात बीतने दो, सुबह लड़ना!", "Raja abhi raniyon ke saath hain. *Raat* beetne do, *subah* ladna!", pad=.2),
 L("yuddh", "N", (S, "+14%", "+2Hz"), "पर रावण नहीं माना। नर्मदा किनारे घोर युद्ध छिड़ गया!", "Par Ravan nahin maana. Narmada kinare *ghor yuddh* chhid gaya!", pad=.15),
 L("arjun", "N", (S, "-8%", "-2Hz"), "तब पानी से निकले वो, जिनकी हज़ार भुजाओं ने नर्मदा रोकी थी: राजा सहस्रबाहु अर्जुन!", "Tab paani se nikle woh, jinki *hazaar bhujaon* ne Narmada roki thi: raja *Sahasrabahu Arjun!*", pad=.25, pre=.5),
 L("prahasta", "N", (S, "+10%", "+0Hz"), "प्रहस्त ने जलता हथियार फेंका, अर्जुन ने उसे मोड़ दिया, और एक ही वार में प्रहस्त पहाड़ की तरह गिर पड़ा!", "*Prahasta* ne jalta hathiyaar phenka, Arjun ne use mod diya, aur *ek hi vaar* mein Prahasta pahaad ki tarah gir pada!", pad=.3),
 L("end", "N", (S, "+8%", "+2Hz"), "अगले भाग में: रावण और हज़ार भुजाओं वाले अर्जुन की टक्कर! कौन जीता?", "Agle bhaag mein: *Ravan* aur hazaar bhujaon wale *Arjun* ki takkar! Kaun jeeta?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, baadh=3, ishaara=1, khoj=1, naam=3, mantri=1, yuddh=3, arjun=2, prahasta=3, end=3)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .2), (98, .14), (130.8, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [262, 294, 311, 392, 415, 523]; r = random.Random(42)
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
    water = lambda t, g=.3, d=.8: au.add(f, t, au.band(au.noise(d), 300, 3000) * np.exp(-au.tarr(d) * 4), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .1, au.bell(660, 2.0), .25); water(s + 1.0, .6, 1.4); au.add(f, s + 1.6, boom(.8), .35)
        if n == "baadh": water(s + .1, .5, 2.0)
        if n == "ishaara": wh(s + 1.1, .35, .6); wh(s + 1.4, .3, .6)
        if n == "khoj": water(s + .2, .3, 1.5)
        if n == "naam": au.add(f, s + .2, boom(1.0), .5); wh(s + .8, .3, 1.5)
        if n == "yuddh": [au.add(f, s + a, boom(.5), .45) for a in (.6, 1.6, 2.6)]
        if n == "arjun": water(s + .3, .5, 2.0); au.add(f, s + 1.4, boom(1.2), .4)
        if n == "prahasta": wh(s + 1.0, .4, .5); au.add(f, s + 1.55, boom(.6), .5); au.add(f, s + 3.05, boom(1.2), .7)
        if n == "end": au.add(f, s + .6, boom(.8), .5); au.add(f, s + 2.0, boom(.8), .4)
if __name__ == "__main__": run("bhaag042", LINES, SH, ("RAMAYAN  |  BHAAG 42", "ARJUN KI HAZAAR BHUJAYEIN"), mus, fx)
