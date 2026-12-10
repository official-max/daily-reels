"""Ramayan bhaag 26 (Uttar kaand, sarg 23b, first half): Ravan and King Bali. Ravana's followers roam the city of Ashma
and he sees a great palace: emerald archways hung with pearl nets, golden pillars and altars, golden stairs set with
diamonds and little bells, like Mahendra's palace. He sends his minister Prahasta to learn whose it is. Prahasta passes
seven rooms and sees a man seated in a fire, laughing aloud, bright as the sun, with a golden chain; his hair stands on
end and he hurries back. Ravana goes in himself, but a huge dark being with a mace bars the door; Ravana's hair stands
on end, his heart throbs, his body trembles. The guardian: what art thou thinking, Night-ranger? Dost thou wish to fight
Bali? Enter and fight. Inside, Bali, blazing like fire, laughs, takes Ravana by the hand (and seats him on his lap):
what desire of thine shall I gratify? Ravana: I have heard Vishnu bound thee; I can free thee. Bali laughs: the dark
being at the door subdued the Danavas and bound me too; Vritra, Kalanemi and other mighty Danavas were under him like
beasts bound with ropes. (Second half - the disc, who the guardian is - is bhaag 27.)
Script: scripts/026.md. Ravan, Prahasta, Vishnu (only as the dark backlit shape at the door) and Bali (added in this
part) from cast/ramayan.json; the man in the fire and the Danavas made here. 60 fps.
    python engine/bhaag026.py preview   -> out/preview_bhaag026.jpg
    python engine/bhaag026.py           -> out/sample_bhaag026.mp4
"""
import lab, rig
from math import radians, degrees
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, vig, embers, thump, boom, clang, GY
import factory as fa
from bhaag001 import petals, pillar, arch, lamp, throne, shadow_of, sit_ground
from front import front, turn
from bhaag003 import pushpak, sparkle
from bhaag006 import wgrad, cloudbank
import bhaag024                       # registers the whole cast file (via bhaag023) and ravanbow
from bhaag023 import deck, flash, ghost
from bhaag024 import fade, fy
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast: main ones from the design file (Bali added there in this part); one-time ones made here
CASTF = fa.load()
for sp in CASTF: rig.CAST.setdefault(sp["name"].lower().replace(" ", ""), fa.make(sp))
sp = fa.auto("sainik", 2601, CASTF, "agnipurush"); sp.update(top="bare", crown="none", weapon="none", jewel=[255, 210, 60]); rig.CAST["agnipurush"] = fa.make(sp)
DANAV = []
for i, (cr, sk) in enumerate((("rakshas", [96, 70, 120]), ("tall", [120, 80, 70]), ("helmet", [70, 100, 110]))):
    k = f"danav{i}"; sp = fa.auto("rakshas", 2610 + i, CASTF, k); sp.update(crown=cr, skin=sk, top="kavach", weapon="none"); rig.CAST[k] = fa.make(sp); DANAV.append(k)

# ---------------- places, painted once
EMER, GOLDC, PEARL = (30, 160, 110), (246, 196, 70), (250, 248, 240)
def pearls(c, x0, x1, y, sag, n=3):
    """Swags of pearl netting between x0 and x1."""
    for j in range(n):
        for i in range(15):
            q = i / 14; c.drawCircle(x0 + (x1 - x0) * q, y + j * 26 + sag * sin(q * pi), 7, fill(PEARL))
def stairs(c, x, y, w, n=4):
    """Golden stairs studded with diamonds and little bells."""
    for k in range(n):
        yy = y + k * 26; ww = w + k * 50
        shape(c, poly([(x - ww, yy + 26), (x - ww, yy), (x + ww, yy), (x + ww, yy + 26)]), GOLDC, 4)
        for i in range(-int(ww / 60), int(ww / 60) + 1):
            px = x + i * 60; c.drawPath(poly([(px, yy + 4), (px + 8, yy + 13), (px, yy + 22), (px - 8, yy + 13)]), fill((230, 250, 255)))
def p_mahal(c):
    """Outside the palace at Ashma: emerald arches with pearl nets, golden pillars, diamond stairs, under a grey-green sky."""
    r = random.Random(2601); wgrad(c, [(0, (24, 34, 50)), (.45, (110, 140, 140)), (1, (40, 50, 50))], -320, H + 320)
    cloudbank(c, r, 7, 0, 500, (170, 190, 190), .4)
    glow(c, 540, 700, 700, (255, 230, 160), .35)
    shape(c, smooth([(160, 520), (300, 330), (540, 170), (780, 330), (920, 520)]), (236, 200, 90), 6)
    c.drawCircle(540, 150, 26, fill(EMER)); c.drawLine(540, 60, 540, 130, line((150, 100, 40), 6))
    shape(c, poly([(60, 1260), (60, 520), (1020, 520), (1020, 1260)]), (236, 226, 200), 6)
    for x in (130, 950): shape(c, poly([(x - 70, 1260), (x - 70, 380), (x + 70, 380), (x + 70, 1260)]), (226, 214, 186), 5); shape(c, smooth([(x - 80, 380), (x, 250), (x + 80, 380)]), (236, 200, 90), 5)
    for x in (230, 400, 680, 850): pillar(c, x, 560, 1250, 28, GOLDC, (255, 230, 130))
    c.drawPath(smooth([(440, 1250), (440, 760), (540, 640), (640, 760), (640, 1250)]), fill((255, 214, 140)))
    glow(c, 540, 1000, 260, (255, 250, 220), .6)
    for x, w, h in ((315, 70, 520), (540, 110, 640), (765, 70, 520)): arch(c, x, 1250, w, h, EMER); pearls(c, x - w, x + w, 1250 - h * .92, 40, 2)
    pearls(c, 70, 1010, 540, 30, 2)
    for x in range(110, 1000, 90): c.drawCircle(x, 600, 10, fill(GOLDC)); c.drawLine(x, 560, x, 590, line(GOLDC, 3))
    stairs(c, 540, 1250, 260)
    c.drawRect(R(-320, 1354, W + 320, H + 320), fill((70, 80, 78)))
    for i in range(16): x = r.uniform(-300, W + 300); y = r.uniform(1380, 1800); shape(c, oval(x, y, r.uniform(30, 60), r.uniform(12, 22)), (60, 68, 66), 3)
DX0, DW, DTOP = 700, 250, 360     # the doorway of the close door view: centre, half width, top
def p_dwaar(c):
    """Close at the palace door: a tall emerald arch full of warm light, golden pillars, pearl nets, golden floor."""
    wgrad(c, [(0, (40, 46, 44)), (.6, (90, 96, 86)), (1, (50, 50, 46))], -320, H + 320)
    shape(c, poly([(-320, 1440), (-320, 120), (W + 320, 120), (W + 320, 1440)]), (220, 208, 180), 6)
    door = smooth([(DX0 - DW, 1440), (DX0 - DW, DTOP + 260), (DX0 - DW * .5, DTOP + 40), (DX0, DTOP), (DX0 + DW * .5, DTOP + 40), (DX0 + DW, DTOP + 260), (DX0 + DW, 1440)])
    c.drawPath(door, fill((255, 210, 130))); c.save(); c.clipPath(door, True); glow(c, DX0, 900, 520, (255, 252, 230), .9); c.restore()
    c.drawPath(door, line(EMER, 46)); c.drawPath(door, line((20, 90, 60), 8))
    pearls(c, DX0 - DW + 30, DX0 + DW - 30, DTOP + 70, 60, 3)
    for x in (DX0 - DW - 110, DX0 + DW + 110, 120): pillar(c, x, 160, 1430, 40, GOLDC, (255, 230, 130))
    pearls(c, -200, 70, 220, 50, 2)
    for x in range(-200, W + 300, 120): c.drawCircle(x, 150, 12, fill(GOLDC))
    c.drawRect(R(-320, 1430, W + 320, H + 320), fill((200, 160, 60)))
    for k in range(4): c.drawLine(-320, 1470 + k * 70, W + 320, 1470 + k * 70, line((170, 130, 40), 4))
def p_kaksh(c):
    """Inside: a long row of seven doors along a dark red and gold hall, lamps between them."""
    wgrad(c, [(0, (40, 12, 20)), (.6, (110, 40, 40)), (1, (40, 16, 18))], -320, H + 320)
    for i in range(7):
        x = -180 + i * 240; d = smooth([(x - 80, 1300), (x - 80, 700), (x - 40, 620), (x, 600), (x + 40, 620), (x + 80, 700), (x + 80, 1300)])
        c.drawPath(d, fill((30, 10, 14))); c.drawPath(d, line(GOLDC, 14))
        c.drawCircle(x, 560, 26, fill(EMER)); lamp(c, x + 120, 820)
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((90, 40, 30)))
    for k in range(10): x = -320 + k * 180; c.drawLine(x, 1300, x - 200, H + 320, line((60, 24, 20), 4))
def p_agni(c):
    """The seventh room: a dark chamber lit only by the fire."""
    wgrad(c, [(0, (20, 6, 8)), (.6, (90, 30, 16)), (1, (30, 10, 8))], -320, H + 320)
    for x in (120, 960): pillar(c, x, 200, 1300, 40, (90, 40, 30), (170, 110, 50))
    glow(c, 540, 1000, 700, (255, 120, 40), .45)
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((60, 24, 16)))
def p_sabha(c):
    """Bali's hall: gold and crimson, rows of pillars, a fire-coloured glow, the throne."""
    wgrad(c, [(0, (60, 14, 20)), (.5, (150, 60, 40)), (1, (60, 20, 16))], -320, H + 320)
    glow(c, 540, 700, 700, (255, 170, 80), .4)
    for x in (-160, 60, 1020, 1240): pillar(c, x, 150, 1250, 46, (200, 60, 50), GOLDC)
    for x in (260, 820): pillar(c, x, 300, 1200, 30, (180, 50, 44), GOLDC)
    for x, w, h in ((540, 300, 820), (540, 380, 980)): arch(c, x, 1200, w, h, GOLDC)
    pearls(c, 160, 920, 300, 40, 2)
    throne(c, 540)
    c.drawRect(R(-320, 1250, W + 320, H + 320), fill((120, 40, 34)))
    for k in range(5): c.drawLine(-320, 1290 + k * 80, W + 320, 1290 + k * 80, line((90, 26, 24), 4))
    c.drawPath(poly([(400, 1250), (680, 1250), (900, H + 320), (180, H + 320)]), fill((180, 30, 40), .7))
def p_smriti(c):
    """Memory of the fallen Danavas: a deep violet dusk, faint old ruins."""
    r = random.Random(2606); wgrad(c, [(0, (14, 8, 30)), (.55, (70, 40, 90)), (1, (24, 14, 30))], -320, H + 320)
    for i in range(7): x = -200 + i * 230; h = r.uniform(300, 600); shape(c, poly([(x - 50, 1250), (x - 50, 1250 - h), (x + 50, 1250 - h + 40), (x + 50, 1250)]), (50, 34, 66), 4)
    c.drawRect(R(-320, 1250, W + 320, H + 320), fill((40, 26, 46)))

# ---------------- things
def guard(c, x, y, s, T, rim=(255, 220, 130), n="guard"):
    """The being at the door: only a huge dark shape with a mace, lit from behind (who he is comes in bhaag 27)."""
    shadow_of(c, lambda: stand(c, "vishnu", n, x, T, s, -1, y, weapon=True, shadow=False), rgb=(16, 20, 44), a=.96, rim=rim)
def flames(c, T, x, y, w, h, a=1.):
    """A bed of tall flames from x-w to x+w standing on y."""
    for i in range(int(2 * w / 34)):
        px = x - w + i * 34; hh = h * (.55 + .45 * abs(sin(T * 7 + i * 1.7))) * (1 - .5 * abs(px - x) / w)
        c.drawPath(smooth([(px - 36, y), (px + 10 * sin(T * 9 + i), y - hh), (px + 36, y)]), fill(mix((255, 70, 20), (255, 220, 90), (i % 3) / 2), .9 * a))
def chakra(c, x, y, r, T):
    """The jewelled divine disc (teaser for bhaag 27), standing on its edge."""
    glow(c, x, y, r * 2.2, (255, 220, 140), .5)
    shape(c, oval(x, y, r), GOLDC, 7); shape(c, oval(x, y, r * .72), (230, 160, 40), 5); shape(c, oval(x, y, r * .25), (255, 230, 120), 4)
    for i in range(12):
        q = i / 12 * 2 * pi + T * .3; c.drawCircle(x + cos(q) * r * .86, y + sin(q) * r * .86, 13, fill(((220, 30, 60), (40, 200, 140), (80, 160, 255))[i % 3]))
        c.drawLine(x + cos(q) * r * .26, y + sin(q) * r * .26, x + cos(q) * r * .7, y + sin(q) * r * .7, line((180, 110, 30), 6))
def rope(c, T, x0, x1, y, a=1.):
    """One golden rope running through the row of bound Danavas."""
    c.drawPath(smooth([(x0 + (x1 - x0) * i / 10, y + 16 * sin(i * 1.3 + T * 2)) for i in range(11)], False), line((120, 80, 20), 18, a))
    c.drawPath(smooth([(x0 + (x1 - x0) * i / 10, y + 16 * sin(i * 1.3 + T * 2)) for i in range(11)], False), line((255, 210, 90), 9, a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.25, 1.3), (1.3, .7)], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.06 + .05 * u; cam(c, z, 560, fy(z) - 130); bg(c, "dwaar", p_dwaar, -20 * u)
    guard(c, DX0 + 180, GY + 30, 1.3 + .08 * ss(t / 1.2), T)
    back = 40 * ss(t / .6); jit = 5 * sin(T * 47)
    stand(c, "ravan", "block", 230 - back + jit, T, 1.0, 1, GY + 30, weapon=True, mood="sad", head=8)
    flash(c, t, .25, .35); vig(c)
def s_aagman(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .06 * u; cam(c, z, 540, 960); bg(c, "mahal", p_mahal, -40 * u)
    dn = ss(t / (D * .8))
    deck(c, 860, 520 + 640 * dn, .7, T, "point", 0, -1, mood="n", tilt=4 - 4 * dn, head=-8)
    sparkle(c, T, 10, 2601, 100, 980, 300, 1200); vig(c)
def s_mahal(c, t, D, tk, T):
    u = ss(t / D); z = 1.08 + .1 * u; cam(c, z, 520 + 40 * u, fy(z) - 140 + 40 * u); bg(c, "mahal", p_mahal, 30 - 50 * u, -60 + 40 * u)
    sparkle(c, T, 16, 2602, 60, 1000, 300, 1250)
    stand(c, "ravan", "hero", 880, T, 1.06, -1, GY + 30, weapon=False, mood="happy", head=-16 + 8 * sin(T * .9))
    vig(c)
def s_aadesh(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .05 * u; cam(c, z, 540, fy(z) - 140); bg(c, "mahal", p_mahal, 60 - 20 * u)
    go = ss((t - D * .62) / (D * .38))
    stand(c, "ravan", "point" if t > .4 else "talk", 860, T, 1.04, -1, GY + 30, weapon=False, mood="angry", talk=tk.get("RV", 0), head=-4)
    if go <= 0: stand(c, "prahasta", "namaste", 190, T, 1.0, 1, GY + 30, weapon=False, mood="n")
    else: fade(c, 1 - ss((go - .6) / .4), lambda: stand(c, "prahasta", "run", 190 - 420 * go, T * 1.6, 1.0, -1, GY + 30, weapon=False, mood="n"))
    vig(c)
def s_kamre(c, t, D, tk, T):
    h = D * .48
    if t < h:
        q = t / h; z = 1.18; cam(c, z, 540, fy(z) - 120); bg(c, "kaksh", p_kaksh, 220 - 440 * q)
        stand(c, "prahasta", "run" if int(T * 3) % 2 else "stand", 520 + 40 * q, T * 1.3, 1.04, 1, GY + 30, weapon=False, mood="n", head=4)
        n = min(7, 1 + int(q * 7)); [c.drawCircle(370 + i * 50, 1520, 14, fill(GOLDC if i < n else (90, 50, 40))) for i in range(7)]
    else:
        q = ss((t - h) / (D - h)); z = 1.15 + .12 * q; cam(c, z, 540, fy(z) - 160); bg(c, "agni", p_agni, -20 * q)
        lau = abs(sin(T * 9)) * 10
        shadow_of(c, lambda: front(c, "agnipurush", 540, GY - 60 - lau, 1.18, T, sit=1, arms="knees", talk=.7, mood="happy", shadow=False), rgb=(255, 214, 120), a=.92, rim=(255, 110, 30))
        flames(c, T, 540, GY + 10, 360, 330)
        embers(c, T, 26, (255, 180, 80))
    vig(c)
def s_bhaag(c, t, D, tk, T):
    u = ss(t / D); z = 1.22; cam(c, z, 540, fy(z) - 120); bg(c, "kaksh", p_kaksh, -100 + 160 * u)
    glow(c, 1000, 1000, 500, (255, 120, 40), .3 + .15 * sin(T * 8))
    stand(c, "prahasta", "run", 760 - 380 * u, T * 1.8, 1.06, -1, GY + 30, weapon=False, mood="sad", head=-14 * ss((t - .3) / .4) + 18 * ss((t - D * .5) / .4))
    vig(c)
def s_dwar(c, t, D, tk, T):
    e = 1.4; sx, sy = punchcam(t, [(e, 1.2)], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.04 + .08 * u; cam(c, z, 560, fy(z) - 110); bg(c, "dwaar", p_dwaar)
    inn = ss((t - .6) / .8); guard(c, DX0 + 180 + 380 * (1 - inn), GY + 30, 1.3, T)
    walk = ss(t / e); shake = 6 * sin(T * 45) * ss((t - e) / .3)
    stand(c, "ravan", "run" if walk < 1 else "block", 40 + 210 * walk - 40 * ss((t - e) / .5) + shake, T * (1.5 if walk < 1 else 1), 1.04, 1, GY + 30, weapon=True, mood="angry" if t < e else "sad", head=6 * ss((t - e) / .4))
    vig(c)
def s_dwarpal(c, t, D, tk, T):
    u = ss(t / D); z = 1.42 + .08 * u; cam(c, z, 660, 780); bg(c, "dwaar", p_dwaar, -20 * u)
    k = tk.get("VI", 0); guard(c, DX0 + 30, GY + 30, 1.36, T, rim=mix((255, 200, 110), (255, 250, 220), k))
    sparkle(c, T, 8, 2605, DX0 - 320, DX0 + 320, 360, 700)
    vig(c)
def s_bali(c, t, D, tk, T):
    u = ss(t / D); z = 1.04; cam(c, z, 560, fy(z) - 140); bg(c, "sabha", p_sabha, -20 * u)
    up = ss((t - 1.0) / .8); walk = ss((t - 1.7) / 1.3); g0 = sit_ground(.94)
    bx, by, bs = 540 - 290 * walk, g0 + (GY + 30 - g0) * walk, .94 + .1 * walk
    lau = abs(sin(T * 8)) * 6 * (1 - up)
    glow(c, bx, by - 520 * bs, 380, (255, 150, 60), .35)
    ff = lambda: front(c, "bali", bx, by - lau, bs, T, sit=1 - up, arms=("knees", "rest", up), talk=.6 * (1 - up), mood="happy", step=(t - 1.7) * 7 if 0 < walk < 1 else 0, shadow=walk > .3)
    sd = lambda: stand(c, "bali", "point", bx, T, bs, 1, by, weapon=False, mood="happy", a1u=78, a1f=86)
    turn(c, bx, (t - 3.1) / .3, ff, sd)
    rin = ss((t - 1.5) / 1.7); rp = "run" if rin < 1 else ("point" if t > 3.4 else "namaste")
    hand = dict(a1u=78, a1f=86) if t > 3.4 else {}
    stand(c, "ravan", rp, 1420 - 530 * rin, T * (1.4 if rin < 1 else 1), 1.02, -1, GY + 30, weapon=False, mood="happy" if t > 3.4 else "n", **hand)
    petals(c, T, 12, 2603); vig(c)
def s_baliq(c, t, D, tk, T):
    u = ss(t / D); z = 1.42 + .08 * u; cam(c, z, 500, 820); bg(c, "sabha", p_sabha, 40 - 30 * u)
    glow(c, 420, 860, 460, (255, 150, 60), .35)
    stand(c, "bali", "talk", 420, T, 1.04, 1, GY + 30, weapon=False, mood="happy", talk=tk.get("BL", 0), a1u=60 + 30 * sin(T * 1.8), a1f=110, head=4 * sin(T * 1.3))
    petals(c, T, 10, 2607)
    vig(c)
def s_ravan(c, t, D, tk, T):
    u = ss(t / D); z = 1.45 + .08 * u; cam(c, z, 620, 820); bg(c, "sabha", p_sabha, -60 + 30 * u)
    k = ss((t - D * .5) / .4)
    stand(c, "ravan", "hero" if k > .5 else "talk", 640, T, 1.04, -1, GY + 30, weapon=False, mood="angry" if k > .5 else "n", talk=tk.get("RV", 0), a1u=(50 + 40 * sin(T * 2)) * (1 - k) + 150 * k, a1f=120 * (1 - k) + 160 * k, head=-6 * k)
    embers(c, T, 14, (255, 200, 120))
    vig(c)
def s_raaz(c, t, D, tk, T):
    h = D * .5
    if t < h:
        q = ss(t / h); z = 1.4 + .06 * q; cam(c, z, 480, 820); bg(c, "sabha", p_sabha, 40 - 20 * q)
        glow(c, 440, 860, 460, (255, 150, 60), .35)
        lau = abs(sin(T * 9)) * 8 * (1 - ss((t - .9) / .3))
        stand(c, "bali", "point" if t > 1.1 else "talk", 440, T, 1.04, -1 if t > 1.1 else 1, GY + 30 - lau, weapon=False, mood="happy" if t < 1.1 else "n", talk=tk.get("BL", 0), head=-4)
    else:
        q = ss((t - h) / (D - h)); z = 1.0 + .3 * q; cam(c, z, DX0 - 60, fy(z) - 120); bg(c, "dwaar", p_dwaar, 0)
        guard(c, DX0 + 30, GY + 30, 1.32, T, n="hero")
        sparkle(c, T, 8, 2604, DX0 - 300, DX0 + 300, 300, 600)
    vig(c)
def s_danav(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 540, fy(z) - 120); bg(c, "smriti", p_smriti, -30 * u)
    for i, (m, x) in enumerate(zip(DANAV, (200, 540, 880))):
        a = ss((t - .2 - .5 * i) / .5)
        if a > 0: fade(c, a, lambda m=m, x=x, i=i: stand(c, m, "kneel", x, T + i, .9, 1, GY + 30, weapon=False, mood="sad", head=26))
    rope(c, T, -100, 1180, GY - 200, ss((t - 1.6) / .6))
    vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 560, fy(z) - 120); bg(c, "sabha", p_sabha, 30 * u)
    chakra(c, 310, GY - 170, 180, T)
    pull = abs(sin(T * 6)) * 8
    stand(c, "ravan", "crouch", 830 + 4 * sin(T * 40), T, 1.04, -1, GY + 30 + pull * .3, weapon=False, mood="angry", a1u=-80, a1f=-60, a2u=-70, a2f=-50)
    vig(c)

N, RV, VI, BL = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "-6%", "-18Hz"), (M, "-10%", "-12Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "रावण का दिल काँप उठा! द्वार पर गदा लिए यह विशाल पुरुष कौन था?", "Ravan ka *dil kaanp* utha! Dwaar par gada liye ye *vishaal purush* kaun tha?", pad=.2),
 L("aagman", "N", N, "वरुण-लोक के बाद, अश्म नगर में रावण को एक अद्भुत महल दिखा।", "Varun-lok ke baad, *Ashma* nagar mein Ravan ko ek *adbhut mahal* dikha.", pad=.2),
 L("mahal", "N", N, "पन्ने के तोरण, मोतियों की जाली, सोने के खंभे, हीरे जड़ी सीढ़ियाँ!", "*Panne* ke toran, motiyon ki jaali, *sone* ke khambhe, heere jadi seedhiyaan!", pad=.2),
 L("aadesh", "RV", RV, "प्रहस्त, पता करो, यह महल किसका है!", "*Prahast*, pata karo, ye mahal *kiska* hai!", pad=.2),
 L("kamre", "N", N, "प्रहस्त सात कमरों से गुज़रा। वहाँ आग के बीच बैठा एक पुरुष ज़ोर से हँस रहा था!", "Prahast *saat kamron* se guzra. Wahaan *aag* ke beech baitha ek purush zor se *hans* raha tha!", pad=.2),
 L("bhaag", "N", N, "उस हँसी से प्रहस्त के रोंगटे खड़े हो गए, और वह तुरंत लौट आया।", "Us hansi se Prahast ke *rongte* khade ho gaye, aur wah turant *laut* aaya.", pad=.2),
 L("dwar", "N", N, "तब रावण खुद गया, पर एक विशाल श्याम पुरुष ने रास्ता रोक लिया। रावण काँपने लगा!", "Tab Ravan khud gaya, par ek *vishaal shyam purush* ne raasta rok liya. Ravan *kaanpne* laga!", pad=.2),
 L("dwarpal", "VI", VI, "क्या सोच रहे हो, निशाचर? बलि से युद्ध करना है, तो भीतर जाओ!", "Kya soch rahe ho, *nishachar*? *Bali* se yuddh karna hai, to bheetar jao!", pad=.2),
 L("bali", "N", N, "भीतर दानवों के राजा बलि, आग जैसे तेजस्वी, हँसे, और रावण का हाथ थाम लिया।", "Bheetar Danavon ke raja *Bali*, aag jaise *tejasvi*, hanse, aur Ravan ka haath thaam liya.", pad=.2),
 L("baliq", "BL", BL, "बोलो, तुम्हारी क्या इच्छा पूरी करूँ?", "Bolo, tumhari kya *ichha* poori karoon?", pad=.2),
 L("ravan", "RV", RV, "सुना है विष्णु ने आपको बाँधा है। मैं आपको मुक्त करा सकता हूँ!", "Suna hai *Vishnu* ne aapko baandha hai. Main aapko *mukt* kara sakta hoon!", pad=.2),
 L("raaz", "BL", BL, "द्वार पर खड़ा वह श्याम पुरुष ही दानवों को जीतने वाला है। उसी ने मुझे भी बाँधा!", "Dwaar par khada wo *shyam purush* hi Danavon ko jeetne wala hai. Usi ne *mujhe bhi* baandha!", pad=.2),
 L("danav", "N", N, "वृत्र और कालनेमि जैसे महाबली दानव भी उसके आगे रस्सी में बँधे पशु जैसे थे!", "*Vritra* aur *Kalanemi* jaise mahaabali Danav bhi uske aage rassi mein bandhe pashu jaise the!", pad=.3),
 L("end", "N", N, "अगले भाग में: बलि की चुनौती, और द्वार के पुरुष का रहस्य!", "Agle bhaag mein: *Bali ki chunauti*, aur dwaar ke purush ka *rahasya!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, aagman=1, mahal=0, aadesh=1, kamre=2, bhaag=2, dwar=3, dwarpal=2, bali=1, baliq=0, ravan=1, raaz=2, danav=2, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((46, .24), (69, .15), (92, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .11 * q + f))
    sc = [185, 208, 233, 277, 311, 370]; r = random.Random(26)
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
    fire = lambda t, d, g=.2: au.add(f, t, au.band(au.noise(d), 200, 2500) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .25, boom(1.2), .6); [au.add(f, s + .3 + i * .5, thump(50, .4, 8), .35) for i in range(4)]
        if n == "aagman": wh(s + .2, .35, 1.6)
        if n == "mahal": chime(s + .3, .2); [au.add(f, s + 1 + i * .5, au.bell(1568, .8), .08) for i in range(4)]
        if n == "kamre": [au.add(f, s + .2 + i * .35, thump(90, .2, 20), .25) for i in range(int(D * .48 / .35))]; fire(s + D * .48, D * .52, .25)
        if n == "bhaag": [au.add(f, s + .1 + i * .25, thump(90, .2, 20), .3) for i in range(int(D / .25) - 1)]
        if n == "dwar": au.add(f, s + 1.4, boom(1.2), .6); [au.add(f, s + 1.6 + i * .45, thump(50, .4, 8), .3) for i in range(4)]
        if n == "dwarpal": au.add(f, s + .1, boom(1.5), .3)
        if n == "bali": chime(s + .3, .2)
        if n == "raaz": au.add(f, s + D * .5, boom(1.4), .5)
        if n == "danav": [au.add(f, s + .2 + .5 * i, boom(.8), .25) for i in range(3)]; au.add(f, s + 1.6, clang(), .2)
        if n == "end": wh(s + .2, .3, 1.5); chime(s + 1.2, .25)
if __name__ == "__main__": run("bhaag026", LINES, SH, ("RAMAYAN  |  BHAAG 26", "RAVAN AUR RAJA BALI"), mus, fx)
