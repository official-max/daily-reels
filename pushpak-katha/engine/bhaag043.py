"""Ramayan bhaag 43 (Uttar kaand, sarg 32, second half): Prahasta falls, Marich, Shuka, Sarana, Mahodara and Dhumraksha
flee. Ravan throws himself on Arjun; a duel with maces between the king of a myriad arms and the ten-headed Ravan, like
two mountains, two oceans; neither wearies. At last Arjun strikes Ravan's huge chest with all his strength; protected
by the armour Brahma gave him as a boon, the mace is rendered impotent and falls cloven on the earth, yet Ravan falls
back a bow's length and sinks down groaning. Arjun rushes on him, seizes him as Garuda a serpent, and binds him with
his myriad arms. Siddhas, Charanas and Devatas cry "Well done!" and shower flowers on Arjun. Prahasta recovers, the
rakshasas attack crying "Release him!", Arjun seizes their missiles and scatters them, and enters his city with Ravan
bound while the people scatter flowers and rice. (Next, sarg 33: Pulastya comes through the path of the wind.)
Script: scripts/043.md. Ravan, Prahasta, Sahasrabahu, Shuk, Saran, Marich, Pulastya from cast/ramayan.json (unchanged;
Ravan only carries a mace here, as the chapter says). Soldiers and citizens are one-time people. 60 fps.
    python engine/bhaag043.py preview   -> out/preview_bhaag043.jpg
    python engine/bhaag043.py           -> out/sample_bhaag043.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, stars, clang
import factory as fa
from front import front
from bhaag001 import petals, bolt
from bhaag006 import wgrad, cloudbank
from bhaag023 import spear
from bhaag034 import hy, sparks
from bhaag042 import bank, bhuja, fighter, P_
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast (approved designs, unchanged) + one-time people
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Prahasta", "Sahasrabahu", "Shuk", "Saran", "Marich", "Pulastya"): rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["ravan_g"] = fa.make(dict(BY["Ravan"], weapon="gada"))          # same Ravan, fighting with a mace (sarg 32)
for i in range(3):
    sp = fa.auto("rakshas", 4301 + i, CASTF, f"rakshas43_{i}"); sp.update(weapon="trishul" if i % 2 else "khadga"); rig.CAST[f"rakshas43_{i}"] = fa.make(sp)
for i in range(4):
    sp = fa.auto("sainik", 4311 + i, CASTF, f"nagarik43_{i}"); sp.update(weapon="none", crown="turban", top="uttariya"); rig.CAST[f"nagarik43_{i}"] = fa.make(sp)

# ---------------- places, painted once (all new)
def p_ran(c):
    """The battle bank after Prahasta's fall: crimson dusk, a pale moon rising."""
    r = random.Random(4301); bank(c, r, [(0, (40, 20, 60)), (.45, (170, 60, 70)), (.62, (240, 130, 80)), (1, (70, 40, 50))], (80, 70, 110), (206, 170, 140), (70, 40, 70))
    c.drawCircle(860, 520, 70, fill((255, 236, 210), .85))
def p_megh(c):
    """The duel: dark storm clouds lit from inside, like two muttering clouds."""
    r = random.Random(4302); wgrad(c, [(0, (30, 26, 60)), (.5, (110, 70, 110)), (.66, (220, 120, 90)), (1, (60, 40, 50))], -320, H + 320)
    cloudbank(c, r, 14, 80, 820, (70, 60, 100), .85, 1.0, 2.0)
    c.drawPath(poly([(-320, 1300), (-40, 1180), (260, 1260), (600, 1150), (900, 1250), (1400, 1170), (1400, 1380), (-320, 1380)]), fill((60, 40, 60)))
    c.drawRect(R(-320, 1370, W + 320, H + 320), fill((150, 110, 100)))
    for y in (1500, 1640, 1800): c.drawLine(-320, y, W + 320, y, line((120, 86, 80), 4, .6))
def p_kavach(c):
    """Close fight: a golden-orange haze, nothing to distract from the two fighters."""
    r = random.Random(4303); wgrad(c, [(0, (60, 24, 40)), (.45, (200, 100, 60)), (.62, (250, 180, 100)), (1, (100, 60, 50))], -320, H + 320)
    for i in range(10): c.drawCircle(r.uniform(-300, 1380), r.uniform(300, 1200), r.uniform(80, 200), fill((255, 220, 160), .12))
    c.drawRect(R(-320, 1380, W + 320, H + 320), fill((176, 130, 100)))
def p_jakad(c):
    """The capture: deep violet sky with a golden rim behind the king."""
    r = random.Random(4304); wgrad(c, [(0, (20, 14, 50)), (.5, (80, 50, 120)), (.68, (230, 150, 90)), (1, (50, 34, 50))], -320, H + 320)
    stars(c, r, 30, 700)
    c.drawPath(poly([(-320, 1250), (100, 1170), (500, 1230), (900, 1160), (1400, 1240), (1400, 1400), (-320, 1400)]), fill((50, 30, 60)))
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((140, 110, 110)))
def p_devlok(c):
    """The gods praise Arjun: a bright golden sky with soft clouds."""
    r = random.Random(4305); wgrad(c, [(0, (250, 200, 120)), (.5, (255, 236, 190)), (.7, (240, 180, 130)), (1, (150, 110, 90))], -320, H + 320)
    cloudbank(c, r, 12, -100, 600, (255, 250, 240), .8, 1.0, 1.8)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((214, 180, 140)))
def p_nagar(c):
    """Mahishmati: white walls, a tall gate, blue-orange Haihay banners, a festive crowd street."""
    r = random.Random(4306); wgrad(c, [(0, (90, 140, 210)), (.55, (236, 220, 200)), (1, (200, 170, 140))], -320, H + 320)
    for x, h in ((-200, 520), (40, 640), (1040, 620), (1280, 500)):
        shape(c, poly([(x - 130, 1380), (x - 130, 1380 - h), (x - 60, 1380 - h - 80), (x, 1380 - h - 150), (x + 60, 1380 - h - 80), (x + 130, 1380 - h), (x + 130, 1380)]), (246, 240, 228), 6)
        for k in range(3): c.drawRect(R(x - 30, 1380 - h + 70 + k * 130, x + 30, 1380 - h + 130 + k * 130), fill((90, 70, 80)))
    shape(c, poly([(220, 1380), (220, 640), (860, 640), (860, 1380)]), (250, 236, 210), 7)
    shape(c, smooth([(320, 1380), (320, 900), (400, 790), (540, 740), (680, 790), (760, 900), (760, 1380)]), (120, 80, 70), 6)
    for i in range(12): x = 230 + i * 55; c.drawPath(smooth([(x, 650), (x + 27, 690), (x + 55, 650)], False), line((70, 150, 60), 14))
    for x in (260, 820): c.drawLine(x, 640, x, 440, line((120, 80, 40), 8)); c.drawPath(poly([(x, 440), (x + 120, 470), (x, 500)]), fill((250, 120, 24))); c.drawPath(poly([(x, 470), (x + 90, 485), (x, 500)]), fill((30, 50, 130)))
    c.drawRect(R(-320, 1380, W + 320, H + 320), fill((226, 204, 170)))
    for i in range(30): c.drawCircle(r.uniform(-300, 1380), r.uniform(1400, 2200), r.uniform(8, 14), fill(r.choice([(250, 120, 40), (250, 220, 70), (240, 70, 90)]), .8))
def p_pavan(c):
    """Teaser: the path of the wind, high above Mahishmati, morning light."""
    r = random.Random(4307); wgrad(c, [(0, (60, 100, 180)), (.5, (170, 200, 236)), (1, (240, 220, 200))], -320, H + 320)
    cloudbank(c, r, 10, 200, 900, (250, 250, 255), .7, 1.0, 1.6)
    for x in range(-200, 1300, 140): h = r.uniform(80, 200); c.drawRect(R(x, 1700 - h, x + 100, 1700), fill((220, 210, 200), .8))
    cloudbank(c, r, 10, 1500, 2100, (255, 255, 255), .85, 1.0, 2.0)

# ---------------- things
G = GY + 40
def fan_at(c, who, v, s, d, T, n=9, a=.95, sp=.95):
    """Sahasrabahu's arms behind his shoulders (side view)."""
    J = solve(v, rig.CAST[who]["bulk"]); sh = world(J["sh"], v, G, s, d); bhuja(c, sh[0], sh[1], s * .72, T, n, a, sp)
def torso_pt(v, s, d, q, who="ravan_g"):
    """A point on the torso of a side-view person (q = 0 hip .. 1 shoulder)."""
    J = solve(v, rig.CAST[who]["bulk"]); a, b = world(J["hip"], v, G, s, d), world(J["sh"], v, G, s, d)
    return (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)
def gada_half(c, x, y, ang, side):
    """One half of the cloven mace head."""
    c.save(); c.translate(x, y); c.rotate(ang)
    p = skia.Path(); p.addArc(R(-46, -46, 46, 46), 90 if side > 0 else 270, 180); p.close(); shape(c, p, (246, 186, 60), 5)
    c.drawLine(0, -40, 0, 40, line((200, 130, 30), 6)); c.restore()
def bands(c, x, y, s, B, T, k, src, rgb, struggle=0.):
    """Arjun's arms wound around a front-view person standing at (x, y): k = how many are already closed (0..4).
    src = Arjun's shoulder the arms come from (to the right of the person)."""
    gold = (255, 206, 60); INKW = 10
    for i in range(4):
        u = max(0., min(1., k - i))
        if u <= 0: continue
        yy = y + (-300 - i * 46) * s + 6 * sin(T * 9 + i) * struggle; hw = (96 + 6 * (i % 2)) * B * s
        far = (x - hw, yy - 10 * s)
        # the arm reaches from Arjun's fan, wraps across the chest and ends in a hand on the far side
        pts = [src, ((src[0] + x + hw) / 2, min(src[1], yy) - 40 * s), (x + hw + 10 * s, yy - 6 * s), (x, yy + 22 * s), far]
        n = max(2, int(len(pts) * u + .99)); q = pts[:n]
        if n < len(pts):   # last part still sliding in
            a, b = pts[n - 1], pts[n] if n < len(pts) else pts[-1]; f = len(pts) * u - (n - 1); q = pts[:n] + [(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)]
        path = smooth(q, False); c.drawPath(path, line(INK, 34 * s + INKW)); c.drawPath(path, line(rgb, 34 * s))
        e = q[-1]; shape(c, oval(e[0], e[1], 22 * s), rgb, 4)
        m = q[min(2, len(q) - 1)]; c.drawCircle(m[0], m[1], 12 * s, fill(gold))
def bound_ravan(c, x, y, s, T, k, src, mood="angry", struggle=1., step=0.):
    front(c, "ravan", x + 5 * sin(T * 11) * struggle * .6, y, s, T, sit=0, arms="rest", mood=mood, step=step)
    bands(c, x, y, s, rig.CAST["ravan"]["bulk"], T, k, src, rig.CAST["sahasrabahu"]["skin"], struggle)
def arjun_front(c, x, y, s, T, arms="rest", spread=1., mood="angry", step=0.):
    bhuja(c, x, y - 468 * s, s, T, 11, 1., spread); front(c, "sahasrabahu", x, y, s, T, sit=0, arms=arms, mood=mood, step=step)
def rice(c, T, x, y, n=26, seed=4330):
    r = random.Random(seed)
    for i in range(n):
        q = (T * .8 + r.uniform(0, 1)) % 1; ang = r.uniform(-2.4, -.7); v = r.uniform(300, 520)
        c.drawCircle(x + cos(ang) * v * q, y + sin(ang) * v * q + 700 * q * q, 6, fill((255, 252, 236), 1 - q))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Ravan with his ten heads and the king with the thousand arms, face to face, maces up; they clash."""
    hit = 1.7; sx, sy = punchcam(t, [(hit, 1.0)], amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 545, hy(z, G - 1000, 640)); bg(c, "megh", p_megh, -40 * u)
    rk = Keys(1, 1.06, [(0, pose("guard", x=180), "io"), (1.0, pose("wind", x=210), "io"), (hit, pose("strike", x=260), "hit"), (2.1, pose("guard", x=230), "io"), (9, pose("guard", x=230), "io")])
    ak = Keys(-1, 1.12, [(0, pose("guard", x=920), "io"), (1.0, pose("wind", x=890), "io"), (hit, pose("strike", x=840), "hit"), (2.1, pose("guard", x=870), "io"), (9, pose("guard", x=870), "io")])
    va = anim(ak, t); fan_at(c, "sahasrabahu", va, 1.12, -1, T, 10, 1., .7 + .3 * ss(t / 1.2))
    fighter(c, "ravan_g", rk, t, G, T); fighter(c, "sahasrabahu", ak, t, G, T)
    burst(c, 560, G - 930, t - hit, 150); sparks(c, T, 10, 540, G - 300, .6); vig(c)
def s_bhaage(c, t, D, tk, T):
    """Prahasta lies on the sand; Marich, Shuk and Saran run away behind; Ravan strides forward, angry."""
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 560, hy(z, G - 1000, 470)); bg(c, "ran", p_ran, 30 * u)
    for i, (who, t0) in enumerate((("marich", .0), ("shuk", .5), ("saran", .9))):
        walk(c, who, 1250 + i * 60, -420, t, t0, t0 + 2.6, .82, -1, G - 120, A=95, mood="sad")
    body(c, "prahasta", pose("down", x=760), G + 40, .95, -1, T, mood="sad", weapon=False)
    walk(c, "ravan_g", 120, 430, t, 2.3, 3.9, 1.1, 1, G + 60, n="guard", mood="angry", weapon=True, head=-4)
    vig(c)
def s_takkar(c, t, D, tk, T):
    """The duel: maces crash again and again like two mountains; lightning in the clouds."""
    hits = [.8, 2.0, 3.2, 4.4]; sx, sy = punchcam(t, [(h, .9) for h in hits], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.06 + .1 * u; cam(c, z, 545, hy(z, G - 1000, 420)); bg(c, "megh", p_megh, 40 * u)
    for k, h in enumerate(hits):
        if -.05 < t - h < .12: bolt(c, t, 4300 + k, 200 + 600 * (k % 2), 0, 700, 1 - (t - h) / .17)
    rks, aks = [(0, pose("guard", x=250), "io")], [(0, pose("guard", x=850), "io")]
    for k, h in enumerate(hits):
        a = k % 2 == 0          # Ravan attacks on even hits, Arjun on odd ones
        rks += [(h - .45, pose("wind" if a else "guard", x=260), "io"), (h, pose("strike" if a else "block", x=330 if a else 270), "hit"), (h + .4, pose("guard", x=260), "io")]
        aks += [(h - .45, pose("wind" if not a else "guard", x=840), "io"), (h, pose("strike" if not a else "block", x=770 if not a else 830), "hit"), (h + .4, pose("guard", x=840), "io")]
    rk, ak = Keys(1, 1.04, rks), Keys(-1, 1.1, aks)
    va = anim(ak, t); fan_at(c, "sahasrabahu", va, 1.1, -1, T)
    fighter(c, "ravan_g", rk, t, G, T); fighter(c, "sahasrabahu", ak, t, G, T)
    for h in hits: burst(c, 550, G - 900, t - h, 150)
    dust(c, 550, G, t % 1.2, 8, 220, (200, 160, 130), 4); vig(c)
def s_vaar(c, t, D, tk, T):
    """Close on Arjun: all his arms rise with the mace; one huge blow towards Ravan."""
    hit = D - .55; sx, sy = punchcam(t, [(hit, 1.3)], amp=20); c.translate(sx, sy)
    u = ss(t / D); z = 1.42 + .14 * u; cam(c, z, 640, hy(z, G - 1040, 560)); bg(c, "kavach", p_kavach, -30 * u)
    ak = Keys(-1, 1.14, [(0, pose("guard", x=820), "io"), (hit - 1.0, pose("wind", x=850), "io"), (hit - .2, pose("wind", x=860, h=230), "io"), (hit, pose("strike", x=720), "hit"), (hit + 1, pose("follow", x=700), "out")])
    va = anim(ak, t); fan_at(c, "sahasrabahu", va, 1.14, -1, T, 11, 1., .8 + .3 * ss((t - .2) / (hit - .2)))
    rk = Keys(1, 1.04, [(0, pose("guard", x=300), "io"), (hit, pose("guard", x=300), "io"), (hit + .2, pose("hit", x=280), "out"), (9, pose("hit", x=280), "io")])
    fighter(c, "ravan_g", rk, t, G, T, mood="angry" if t < hit else "sad")
    fighter(c, "sahasrabahu", ak, t, G, T, mood="angry")
    burst(c, 470, G - 560, t - hit, 200, (255, 210, 120)); vig(c)
def s_kavach(c, t, D, tk, T):
    """Brahma's armour: the mace breaks in two on Ravan's chest; still Ravan is thrown back a bow's length and sinks down."""
    hit = .35; sx, sy = punchcam(t, [(hit, 1.4), (2.6, .7)], amp=20); c.translate(sx, sy)
    u = ss(t / D); camx = 520 - 160 * ss((t - 1.6) / 1.4); z = 1.3 - .08 * u; cam(c, z, camx, hy(z, G - 1000, 470)); bg(c, "kavach", p_kavach, 40 * u)
    rk = Keys(1, 1.06, [(0, pose("guard", x=430), "io"), (hit, pose("guard", x=430), "io"), (hit + .15, pose("hit", x=410), "out"), (1.6, pose("hit", x=400), "io"),
                        (2.4, pose("hit", x=170, j=60), "out"), (2.6, pose("stagger", x=130), "hit"), (3.3, pose("kneel", x=120, head=26), "io"), (9, pose("kneel", x=120, head=26), "io")])
    ak = Keys(-1, 1.12, [(0, pose("wind", x=870), "io"), (hit, pose("strike", x=820), "hit"), (1.0, pose("follow", x=810), "out"), (2.0, pose("stand", x=830, head=10), "io"), (9, pose("guard", x=780), "io")])
    va = anim(ak, t); fan_at(c, "sahasrabahu", va, 1.12, -1, T)
    vr = anim(rk, t)
    if hit - .05 < t < 1.8: glow(c, *torso_pt(vr, 1.06, 1, .6), 260, (255, 220, 120), .6 * (1 - ss((t - 1.0) / .8)))   # the armour shines (around the chest only)
    fighter(c, "ravan_g", rk, t, G, T, mood="angry" if t < hit else "sad", weapon=t < 2.2)
    J = fighter(c, "sahasrabahu", ak, t, G, T, mood="angry" if t < 1.4 else "n", weapon=t < hit)
    if t >= hit:   # the stub of the handle stays in his hand; the two halves of the head fly and fall
        hd = world(J["a1"][2], va, G, 1.12, -1); tp = world(J["tip"], va, G, 1.12, -1)
        c.drawLine(hd[0], hd[1], hd[0] + (tp[0] - hd[0]) * .35, hd[1] + (tp[1] - hd[1]) * .35, line(INK, 22)); c.drawLine(hd[0], hd[1], hd[0] + (tp[0] - hd[0]) * .35, hd[1] + (tp[1] - hd[1]) * .35, line((200, 130, 40), 12))
        k = min(1., (t - hit) / .9); px, py = torso_pt(anim(rk, hit), 1.06, 1, .7)
        for sd in (-1, 1):
            gx = px + 40 + sd * 260 * k; gy = py - 300 * k + 900 * k * k
            gada_half(c, gx, min(G - 30, gy), sd * 400 * k, sd)
    burst(c, *torso_pt(anim(rk, hit), 1.06, 1, .7), t - hit, 220, (255, 230, 140))
    if t > 2.55: dust(c, 140, G, t - 2.55, 14, 300, (200, 160, 120), 9)
    vig(c)
def s_baandh(c, t, D, tk, T):
    """Arjun pounces like Garud and binds Ravan in his thousand arms."""
    land = 1.0; sx, sy = punchcam(t, [(land, 1.0)], amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.2 + .1 * u; cam(c, z, 540, hy(z, G - 1000, 520)); bg(c, "jakad", p_jakad, -40 * u)
    if t < land:
        k = t / land; v = pose("leap", x=950 - 450 * k, j=900 * sin(pi * k) * .5, rot=-14)
        body(c, "ravan", pose("kneel", x=330, head=26), G, 1.04, 1, T, mood="sad", weapon=False)
        fan_at(c, "sahasrabahu", v, 1.1, -1, T, 9, 1., 1.1)
        body(c, "sahasrabahu", v, G, 1.1, -1, T, past=lambda q: dict(v, x=v["x"] + 450 * q), mood="angry", weapon=False)
    else:
        t2 = t - land; s1 = 1.12; ax = 800
        src = (ax - 60 * s1, G - 450 * s1)
        arjun_front(c, ax, G + 20, s1, T, arms="rest", spread=1.05)
        bound_ravan(c, 270, G + 40, .9, T, 4.2 * ss(t2 / 1.8), src, mood="angry", struggle=1. if t2 < 3 else .5)
        dust(c, 600, G, t2, 14, 360, (170, 140, 140), 3)
    vig(c)
def s_phool(c, t, D, tk, T):
    """The gods cry "Sadhu!" and shower flowers on Arjun, who roars like a cloud; Ravan stands bound."""
    u = ss(t / D); z = 1.16 + .1 * u; cam(c, z, 600, hy(z, G - 1040, 560)); bg(c, "devlok", p_devlok, 0, -40 * u)
    s1 = 1.12; ax = 760
    glow(c, ax, G - 560, 520, (255, 250, 210), .45 + .1 * sin(T * 2))
    arjun_front(c, ax, G + 20, s1, T, arms=("rest", "abhay", ss((t - .6) / .6)), spread=1.05 + .05 * sin(T * 2), mood="happy")
    bound_ravan(c, 250, G + 40, .88, T, 4.2, (ax - 60 * s1, G - 450 * s1), mood="sad", struggle=.4)
    petals(c, T, 60, 4340); vig(c)
def s_chhodo(c, t, D, tk, T):
    """Prahasta is up again and charges with the rakshasas: "Release our king!"."""
    sx, sy = punchcam(t, [(.2, .6)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.36 + .08 * u; cam(c, z, 480, hy(z, G - 980, 560)); bg(c, "ran", p_ran, -40 * u)
    for i, x in enumerate((760, 980)):
        P_(c, f"rakshas43_{i}", "guard", x - 40 * u, T, .9, 1, G - 60, mood="angry", head=4 * sin(T * 3 + i), weapon=True)
    P_(c, "prahasta", "talk", 380 + 30 * u, T, 1.08, 1, G, talk=tk.get("PR", 0), mood="angry", a1u=60, a1f=118, head=-6 + 2 * sin(T * 1.6), weapon=True)
    vig(c)
def s_nagar(c, t, D, tk, T):
    """Arjun catches the weapons in the air, the rakshasas flee; then he enters Mahishmati with Ravan bound, flowers and rice."""
    cut = D * .42
    if t < cut:
        hits = [.5, 1.0, 1.5]; sx, sy = punchcam(t, [(h, .6) for h in hits], amp=10); c.translate(sx, sy)
        u = ss(t / cut); z = 1.14 + .06 * u; cam(c, z, 560, hy(z, G - 1000, 470)); bg(c, "ran", p_ran, 30 * u)
        for i, x in enumerate((240, 60)):
            if t < 1.5: P_(c, f"rakshas43_{i}", "guard", x, T, .92, 1, G - 40, mood="angry", weapon=True)
            else: walk(c, f"rakshas43_{i}", x, x - 700, t, 1.5, 2.8, .92, -1, G - 40, A=95, mood="sad")
        va = pose("block", x=820, a1u=150, a1f=170); fan_at(c, "sahasrabahu", va, 1.12, -1, T, 11, 1., 1.05)
        P_(c, "sahasrabahu", "block", 820, T, 1.12, -1, G, mood="angry", a1u=150, a1f=170)
        for k, h in enumerate(hits):   # spears fly in and stop in his many hands
            q = (t - (h - .45)) / .45
            if 0 <= q < 1: spear(c, 200 + 450 * q, G - 500 - 200 * q - k * 60, -14, 240)
            elif q >= 1 and t < 1.6: spear(c, 650, G - 700 - k * 60, -14, 240)
            burst(c, 650, G - 700 - k * 60, t - h, 90)
    else:
        t2 = t - cut; D2 = D - cut; u = ss(t2 / D2); z = 1.0 + .14 * u; cam(c, z, 540, hy(z, G - 1000, 520)); bg(c, "nagar", p_nagar, 0, -30 * u)
        for i, (x, d) in enumerate(((60, 1), (160, 1), (930, -1), (1030, -1))):
            P_(c, f"nagarik43_{i}", "namaste" if i % 2 else "point", x, T, .8, d, G - 60, mood="happy", head=6 * sin(T * 2 + i), a1u=120 + 40 * sin(T * 3 + i), a1f=150)
        sc = .92 + .12 * u; st = T * 5.5
        ax = 720; arjun_front(c, ax, G + 40 + 60 * u, sc * 1.06, T, arms="rest", spread=1.0, mood="happy", step=st)
        bound_ravan(c, 320, G + 50 + 60 * u, sc * .86, T, 4.2, (ax - 60 * sc * 1.06, G + 40 + 60 * u - 450 * sc * 1.06), mood="sad", struggle=.2, step=st + 1.6)
        petals(c, T, 40, 4350); rice(c, T, 120, G - 520); rice(c, T + .5, 980, G - 520, seed=4331)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: Ravan's grandfather, the sage Pulastya, comes flying along the path of the wind towards Mahishmati."""
    u = ss(t / D); z = 1.16 + .1 * u; cam(c, z, 540, hy(z, G - 900, 560)); bg(c, "pavan", p_pavan, -90 * u, 40 * u)
    k = ss(t / 1.8); x = 1000 - 460 * k; y = G + 30 + 14 * sin(T * 1.4) - 160 * (1 - k)
    for i in range(12):   # wind streaks rushing past him
        q = (T * 1.3 + i * .083) % 1; yy = 420 + i * 110; xx = 1400 - 2100 * q
        c.drawLine(xx, yy, xx + 320, yy, line((120, 160, 220), 10, .45 * sin(pi * q)))
    glow(c, x, y - 420, 440, (255, 240, 190), .5)
    c.save(); c.rotate(-6 * (1 - k), x, y)
    front(c, "pulastya", x, y, 1.12, T, sit=0, arms=("rest", "abhay", ss((t - 1.6) / .7)), mood="n", shadow=False); c.restore()
    r = random.Random(4360)
    for i in range(6):   # near clouds drifting in front of his feet
        cx = (r.uniform(0, 1800) - T * 160) % 1800 - 360; cy = G + 40 + r.uniform(0, 160)
        for q in range(-2, 3): c.drawCircle(cx + q * 70, cy - (2 - abs(q)) * 22, 80, fill((255, 255, 255), .85))
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+6Hz"), "रावण बनाम हज़ार भुजाओं वाला राजा! कौन जीता?", "*Ravan* vs *hazaar bhujaon* wala raja! Kaun jeeta?", pad=.1),
 L("bhaage", "N", (S, "+14%", "+0Hz"), "प्रहस्त गिरा, मंत्री भागे, तो रावण ख़ुद सहस्रबाहु अर्जुन पर टूट पड़ा!", "*Prahasta* gira, mantri bhaage, to Ravan khud *Sahasrabahu Arjun* par toot pada!", pad=.1),
 L("takkar", "N", (S, "+12%", "-2Hz"), "दोनों की गदाएँ पहाड़ों की तरह टकराईं, पर न अर्जुन थका, न रावण!", "Dono ki *gadaayein* pahaadon ki tarah takraayin, par na Arjun thaka, na Ravan!", pad=.1),
 L("vaar", "N", (S, "+6%", "-4Hz"), "तब अर्जुन ने पूरी ताक़त से रावण की छाती पर गदा मारी!", "Tab Arjun ne *poori taakat* se Ravan ki *chhaati* par gada maari!", pad=.1, pre=.4),
 L("kavach", "N", (S, "-4%", "+0Hz"), "ब्रह्मा के कवच से गदा टूट गई! पर रावण पीछे जा गिरा, और कराहने लगा।", "*Brahma* ke kavach se gada *toot* gayi! Par Ravan peeche ja *gira*, aur karaahne laga.", pad=.15, pre=.3),
 L("baandh", "N", (S, "+14%", "+2Hz"), "अर्जुन झपटा, और हज़ार भुजाओं में रावण को ऐसे जकड़ लिया, जैसे गरुड़ साँप को!", "Arjun jhapta, aur *hazaar bhujaon* mein Ravan ko aise *jakad* liya, jaise Garud saanp ko!", pad=.15),
 L("phool", "N", (S, "-4%", "+2Hz"), "देवताओं ने अर्जुन पर फूल बरसाए!", "*Devtaon* ne Arjun par *phool* barsaaye!", pad=.15),
 L("chhodo", "PR", (M, "+12%", "-24Hz"), "छोड़ो! हमारे राजा को छोड़ो!", "*Chhodo!* Hamare raja ko chhodo!", pad=.1),
 L("nagar", "N", (S, "+10%", "+0Hz"), "अर्जुन ने हथियार पकड़कर सबको भगाया, और बंदी रावण को ले चला अपनी नगरी!", "Arjun ne *hathiyaar* pakadkar sabko bhagaya, aur *bandi Ravan* ko le chala apni nagri!", pad=.2),
 L("end", "N", (S, "+8%", "+2Hz"), "अगले भाग में: रावण को छुड़ाने आए, उसके दादा, ऋषि पुलस्त्य!", "Agle bhaag mein: Ravan ko chhudaane aaye, uske dada, rishi *Pulastya*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, bhaage=2, takkar=3, vaar=2, kavach=3, baandh=3, phool=1, chhodo=2, nagar=2, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .2), (98, .14), (130.8, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(43)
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
        if n == "hook": au.add(f, s + 1.7, boom(.9), .6); au.add(f, s + 1.7, clang(), .3)
        if n == "bhaage": wh(s + .3, .2, 1.2); au.add(f, s + 3.0, thump(), .5)
        if n == "takkar": [(au.add(f, s + a, boom(.6), .5), au.add(f, s + a, clang(), .25)) for a in (.8, 2.0, 3.2, 4.4)]
        if n == "vaar": wh(s + D - 1.2, .35, .7); au.add(f, s + D - .55, boom(1.0), .7)
        if n == "kavach": au.add(f, s + .35, clang(1.2), .45); au.add(f, s + .35, boom(1.0), .6); au.add(f, s + 2.6, boom(.8), .45)
        if n == "baandh": wh(s + .1, .4, .8); au.add(f, s + 1.0, boom(.9), .6)
        if n == "phool": au.add(f, s + .2, au.bell(660, 2.0), .3); au.add(f, s + 1.2, au.bell(880, 2.0), .22)
        if n == "chhodo": au.add(f, s + .2, thump(), .6)
        if n == "nagar": [wh(s + a - .4, .25, .4) for a in (.5, 1.0, 1.5)]; au.add(f, s + D * .42, au.bell(523, 2.4), .25)
        if n == "end": wh(s + .1, .3, 1.6); au.add(f, s + .6, au.bell(784, 2.4), .25)
if __name__ == "__main__": run("bhaag043", LINES, SH, ("RAMAYAN  |  BHAAG 43", "RAVAN VS SAHASRABAHU"), mus, fx)
