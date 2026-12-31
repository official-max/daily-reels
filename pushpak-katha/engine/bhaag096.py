"""Ramayan bhaag 96 (Baal kaand, sarg 45): Ram and Lakshman praise the story of Sagara and Ganga; at dawn they cross
the river by a boat the sages sent and see the city of Vishala, like a city of Indra. Ram asks which royal house rules
there, and Vishvamitra tells the story he heard from Indra: in the Satya age the sons of Diti (daityas) and of Aditi
(devas) wished to be immortal and churned the ocean of milk, with Vasuki as the rope and Mandara as the churn. After
a thousand years Vasuki threw up a poison that began to burn the world; the gods cried to Shiva, Shiva and Hari
appeared, Vishnu said the first gift of the churning was Shiva's, and Shiva drank the poison as if it were nectar.
The mountain began to sink; Vishnu as a tortoise held it on his back. Then came Dhanvantari, the apsaras, Varuni,
the horse Uccaihshravas, the jewel Kaustubha and at last the nectar. Devas and asuras fought for it; Vishnu as Mohini
took the nectar away, those who opposed him were destroyed, and Indra became king of the devas.
Left out (length): the boat, the apsaras' name, Varuni and the names sura/asura, Dhanvantari's staff.
Script: scripts/096.md. Ram, Vishvamitra, Indra, Vishnu, Shiva from the cast (unchanged); Diti (new, comes back in
bhaag 97) added to the cast. Mohini (Vishnu's form, only here), devas and asuras are made here (not in the cast).
    python engine/bhaag096.py preview   -> out/preview_bhaag096.jpg
    python engine/bhaag096.py           -> out/sample_bhaag096.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front
from bhaag006 import cloudbank, wgrad
from bhaag034 import hy
from bhaag072 import kalash
from bhaag025 import clash
from bhaag008 import ghoda
from bhaag049 import sparks
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ram", "Lakshman", "Vishvamitra", "Indra", "Vishnu", "Shiva", "Diti", "Kashyap"):
    rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["mohini"] = fa.make({"name": "Mohini", "kind": "human", "sex": "f", "age": "young", "skin": [250, 220, 190], "hair": "long", "hair_rgb": [20, 14, 30],
    "crown": "tall", "tilak": "dot", "eyes": "calm", "top": "blouse", "lower": "saree", "cloth": [214, 70, 150], "edge": [252, 214, 40], "jewel": [40, 90, 200],
    "weapon": "none", "pose": "stand", "size": .96})
sp = fa.auto("sainik", 9601, CASTF, "Dev 1"); sp.update(weapon="none", top="uttariya", crown="tall", cloth=[240, 200, 70], skin=[246, 214, 176]); rig.CAST["dev"] = fa.make(sp)
for i, col_ in enumerate(((120, 30, 40), (40, 60, 50))):
    sp = fa.auto("rakshas", 9610 + i, CASTF, f"Asur {i + 1}"); sp.update(weapon="none", cloth=list(col_)); rig.CAST[f"asur{i}"] = fa.make(sp)

# ---------------- places
G = GY + 40
SEA = 1180       # horizon of the ocean of milk
def p_kshir(c):
    """The ocean of milk: a pale gold-violet sky, white-cream sea to the horizon, a strip of shore in front."""
    r = random.Random(9601); wgrad(c, [(0, (70, 90, 170)), (.35, (170, 160, 220)), (.55, (255, 226, 200)), (1, (250, 240, 230))], -320, H + 320)
    glow(c, 820, 900, 420, (255, 246, 220), .5)
    cloudbank(c, r, 7, 300, 760, (255, 255, 255), .5, .8, 1.3)
    c.drawRect(R(-320, SEA, W + 320, H + 320), fill((246, 242, 228)))
    for i in range(26):
        y = SEA + 10 + i * 14; x = r.uniform(-250, 1250); c.drawLine(x, y, x + r.uniform(60, 220), y, line((214, 214, 226), 4, .6))
    c.drawPath(smooth([(-320, H + 320), (-320, 1500), (300, 1470), (700, 1490), (W + 320, 1460), (W + 320, H + 320)]), fill((226, 206, 166)))
    for i in range(24): x, y = r.uniform(-300, 1380), r.uniform(1540, 2200); c.drawOval(R(x - 30, y - 6, x + 30, y + 6), fill((206, 184, 140)))
def p_vishala(c):
    """Morning on the north bank of Ganga: the city of Vishala with white and gold towers, gardens, the river in front."""
    r = random.Random(9602); wgrad(c, [(0, (80, 140, 210)), (.45, (190, 220, 245)), (.6, (255, 236, 200)), (1, (240, 230, 210))], -320, H + 320)
    glow(c, 200, 820, 380, (255, 244, 210), .55)
    cloudbank(c, r, 5, 300, 640, (255, 255, 255), .55, .8, 1.2)
    for i in range(13):
        x = -200 + i * 115 + r.uniform(-20, 20); h = r.uniform(220, 440) * (1.2 if 4 < i < 9 else .9)
        c.drawRect(R(x, 1180 - h, x + 90, 1180), fill((246, 238, 226))); c.drawRect(R(x, 1180 - h, x + 90, 1180), line((200, 170, 130), 4))
        c.drawPath(poly([(x - 10, 1180 - h), (x + 45, 1180 - h - 100), (x + 100, 1180 - h)]), fill((236, 180, 70)))
        for k in range(3): c.drawRect(R(x + 30, 1180 - h + 60 + k * 70, x + 60, 1180 - h + 100 + k * 70), fill((150, 100, 80)))
    for i in range(18): x = r.uniform(-300, 1380); c.drawCircle(x, 1190, r.uniform(40, 80), fill((80, 140, 90)))
    c.drawRect(R(-320, 1200, W + 320, 1300), fill((110, 160, 100)))
    c.drawPath(smooth([(-320, H + 320), (-320, 1300), (400, 1290), (W + 320, 1310), (W + 320, H + 320)]), fill((200, 180, 140)))
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(1340, 2200); c.drawLine(x, y, x + 40, y, line((176, 150, 110), 4))
def p_tal(c):
    """Deep under the ocean: blue-green water, light rays from the surface far above, a sandy floor."""
    r = random.Random(9603); wgrad(c, [(0, (150, 210, 230)), (.4, (50, 130, 170)), (1, (10, 40, 70))], -320, H + 320)
    for i in range(7):
        x = r.uniform(-100, 1180); c.drawPath(poly([(x - 30, -320), (x + 30, -320), (x + 260, 1900), (x + 80, 1900)]), fill((220, 250, 255), .08))
    c.drawPath(smooth([(-320, H + 320), (-320, 1640), (300, 1600), (800, 1630), (W + 320, 1590), (W + 320, H + 320)]), fill((40, 70, 80)))
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(-200, 1600); c.drawCircle(x, y, r.uniform(4, 12), line((220, 250, 255), 3, .35))
def p_ran(c):
    """The shore of the ocean at dusk: red-gold sky, the sea darker, sand in front (the battle for the nectar)."""
    r = random.Random(9604); wgrad(c, [(0, (60, 30, 70)), (.4, (200, 80, 60)), (.58, (255, 170, 90)), (1, (120, 70, 60))], -320, H + 320)
    glow(c, 540, 1100, 460, (255, 190, 110), .55)
    cloudbank(c, r, 6, 300, 800, (120, 60, 80), .5, .8, 1.4)
    c.drawRect(R(-320, SEA, W + 320, H + 320), fill((190, 140, 130)))
    for i in range(20): y = SEA + 10 + i * 16; x = r.uniform(-250, 1250); c.drawLine(x, y, x + r.uniform(60, 220), y, line((255, 200, 150), 4, .5))
    c.drawPath(smooth([(-320, H + 320), (-320, 1480), (400, 1460), (W + 320, 1480), (W + 320, H + 320)]), fill((150, 100, 80)))
def p_divya(c):
    """A soft divine light over the ocean (for Mohini and for Indra): pink-gold clouds."""
    r = random.Random(9605); wgrad(c, [(0, (110, 70, 150)), (.5, (250, 190, 200)), (1, (250, 230, 210))], -320, H + 320)
    glow(c, 540, 900, 600, (255, 240, 220), .6)
    cloudbank(c, r, 10, 1350, 1700, (255, 240, 240), .7, 1.0, 1.8)
    cloudbank(c, r, 6, 300, 700, (255, 230, 240), .4, .8, 1.3)
def p_van(c):
    """Teaser: a forest hermitage at dusk (Diti's austerities)."""
    r = random.Random(9606); wgrad(c, [(0, (50, 40, 90)), (.5, (220, 120, 90)), (1, (60, 60, 50))], -320, H + 320)
    for i in range(14):
        x = -300 + i * 120 + r.uniform(-30, 30); h = r.uniform(500, 800)
        c.drawRect(R(x - 16, 1400 - h, x + 16, 1400), fill((50, 34, 30)))
        for k in range(4): c.drawCircle(x + r.uniform(-90, 90), 1400 - h + r.uniform(-40, 120), r.uniform(80, 130), fill((40, 70, 50)))
    c.drawRect(R(-320, 1380, W + 320, H + 320), fill((80, 70, 50)))

# ---------------- things
def top_y(y0, s): return y0 - 700 * s
def snake(c, pts, w, T, rgb=(60, 120, 150)):
    """Vasuki's long body along a path: dark outline, scales, a pale belly line."""
    p = smooth(pts, False); c.drawPath(p, line(INK, w + 10)); c.drawPath(p, line(rgb, w))
    c.drawPath(p, line(mix(rgb, (255, 255, 255), .35), w * .25))
    pe = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w * .7, Color=col(mix(rgb, INK, .4), .5),
                    PathEffect=skia.DashPathEffect.Make([10, 34], -T * 140))
    c.drawPath(p, pe)
def mandar(c, x, base, k, T, sink=0.):
    """Mount Mandara standing in the ocean as the churning staff; Vasuki's coils move round it as it turns."""
    c.save(); c.translate(x, base + sink); c.scale(k, k)
    shape(c, smooth([(-170, 40), (-150, -300), (-120, -620), (-70, -860), (0, -940), (70, -860), (120, -620), (150, -300), (170, 40)]), (110, 120, 110), 8)
    c.drawPath(smooth([(30, -930), (110, -620), (150, -300), (170, 40), (40, 40)]), fill((40, 60, 50), .3))
    r = random.Random(96)
    for _ in range(14): a, b = r.uniform(-110, 110), r.uniform(-820, -60); c.drawCircle(a * (1 + b / 1400), b, r.uniform(16, 30), fill((70, 130, 80)))
    ph = (T * .5) % 1
    for i in range(5):           # coils: front halves, sliding up and down as the staff turns
        yy = -760 + (i + ph) * 150; w = 120 + (yy + 760) * .06
        snake(c, [(-w - 20, yy + 40), (0, yy + 70), (w + 20, yy + 10)], 46, T)
    c.restore()
def kurma(c, x, y, k, T, a=1.):
    """Vishnu as the great tortoise: a huge shell of green-gold plates with a gold rim, a calm head, strong flippers;
    (x, y) = bottom middle of the shell."""
    c.save(); c.translate(x, y); c.scale(k, k)
    if a < 1: c.saveLayerAlpha(None, int(255 * a))
    sw = 14 * sin(T * 1.6)
    for fx_, ph in ((-330, 0), (300, 1.3)):
        shape(c, smooth([(fx_ - 40, -40), (fx_ - 150 + (sw if fx_ > 0 else -sw), 40), (fx_ - 120, 90), (fx_ + 20, 40), (fx_ + 60, -30)]), (80, 120, 100), 6)
    shape(c, smooth([(400, -150), (500, -190), (600, -170), (640, -120), (600, -80), (500, -70), (420, -60)]), (90, 130, 105), 6)
    c.drawCircle(560, -150, 14, fill((255, 240, 200))); c.drawCircle(564, -150, 7, fill(INK))
    c.drawPath(smooth([(580, -110), (610, -108), (628, -118)], False), line(INK, 5))
    sh = smooth([(-460, 0), (-430, -200), (-280, -340), (0, -390), (280, -340), (430, -200), (460, 0)])
    shape(c, sh, (70, 120, 90), 8)
    c.save(); c.clipPath(sh, True)
    for i in range(-3, 4):
        for j in range(3):
            cx, cy = i * 140 + (70 if j % 2 else 0), -80 - j * 110
            c.drawPath(poly([(cx - 60, cy), (cx - 30, cy - 50), (cx + 30, cy - 50), (cx + 60, cy), (cx + 30, cy + 50), (cx - 30, cy + 50)]), line((200, 170, 70), 7))
    c.restore()
    c.drawPath(smooth([(-470, 0), (0, 30), (470, 0)], False), line(INK, 34)); c.drawPath(smooth([(-470, 0), (0, 30), (470, 0)], False), line(fa.GOLD, 22))
    if a < 1: c.restore()
    c.restore()
def venom(c, x, y, T, u, a=1.):
    """The poison of Vasuki: a dark green smoke that rolls out and spreads (u 0..1 = how far it has spread)."""
    r = random.Random(9612)
    for i in range(26):
        q = r.random(); ang = r.uniform(-2.9, .3); d = 80 + 900 * u * q
        px, py = x + cos(ang) * d + 30 * sin(T * 1.3 + i), y + sin(ang) * d * .7 + 20 * sin(T + i)
        c.drawCircle(px, py, (60 + 130 * q) * (.4 + .6 * u), fill(mix((30, 80, 40), (90, 140, 60), q), .55 * a, 30))
def hood(c, x, y, k, T, d=1, open_=1., rgb=(60, 120, 150)):
    """Vasuki's raised head: wide hood, a long neck from below, a forked tongue; mouth opens with open_."""
    c.save(); c.translate(x, y); c.scale(k * d, k); b = 10 * sin(T * 1.8)
    snake(c, [(-160, 700), (-60, 420), (-20, 200), (0, 40 + b)], 110, T, rgb)
    shape(c, smooth([(-150, 40 + b), (-170, -120 + b), (-80, -230 + b), (0, -250 + b), (80, -230 + b), (170, -120 + b), (150, 40 + b), (0, 70 + b)]), rgb, 7)
    c.drawPath(smooth([(-90, 0 + b), (0, -170 + b), (90, 0 + b)]), fill(mix(rgb, (255, 255, 255), .4)))
    for sx in (-1, 1): c.drawPath(smooth([(sx * 40, -110 + b), (sx * 60, -140 + b), (sx * 80, -110 + b), (sx * 60, -90 + b)]), fill((230, 220, 160)))
    hx, hy_ = 0, -250 + b
    shape(c, smooth([(-70, hy_ + 30), (-80, hy_ - 50), (0, hy_ - 90), (80, hy_ - 50), (70, hy_ + 30), (0, hy_ + 50)]), mix(rgb, INK, .1), 6)
    for sx in (-1, 1): c.drawOval(R(sx * 40 - 14, hy_ - 40, sx * 40 + 14, hy_ - 14), fill((250, 220, 80))); c.drawOval(R(sx * 40 - 4, hy_ - 38, sx * 40 + 4, hy_ - 16), fill(INK))
    m = 30 * open_; c.drawPath(smooth([(-40, hy_ + 20), (0, hy_ + 20 + m), (40, hy_ + 20)]), fill((120, 20, 40)))
    if open_ > .3: c.drawPath(smooth([(0, hy_ + 30), (0, hy_ + 80 + m), (-14, hy_ + 100 + m)], False), line((200, 40, 60), 5)); c.drawPath(smooth([(0, hy_ + 80 + m), (14, hy_ + 100 + m)], False), line((200, 40, 60), 5))
    c.restore()
def puller(c, who, x, y, s, d, T, ph, mood="n"):
    """A deva or asura pulling Vasuki: leaning back with both arms forward; ph > 0 = this side tugs now."""
    k = max(0., ph); stand(c, who, "stand", x - d * 26 * k, T, s, d, y, weapon=False, mood=mood, lean=-6 - 16 * k, a1u=86, a1f=96, a2u=76, a2f=90, f1x=70, f2x=-80, head=-4)
def sea_band(c, T, y=SEA, rgb=(246, 242, 228)):
    """A strip of the ocean of milk over the foot of the mountain (it stands in the sea, not on it)."""
    c.drawRect(R(-320, y + 30, W + 320, y + 120), fill(rgb))
    for i in range(6): x = (i * 230 + T * 60) % 1500 - 300; c.drawLine(x, y + 50 + i * 11, x + 160, y + 50 + i * 11, line((214, 214, 226), 5, .7))
def sea_front(c, y, T, rgb=(246, 242, 228), a=1.):
    """Front waves of the ocean of milk that cover what rises out of it."""
    c.drawRect(R(-320, y + 20, W + 320, H + 400), fill(rgb, a))
    pts = [(-320, y + 60)] + [(-320 + i * 60, y + 18 * sin(T * 2.4 + i * .9)) for i in range(28)] + [(W + 320, y + 60)]
    c.drawPath(smooth(pts), fill(rgb, a)); c.drawPath(smooth(pts[1:-1], False), line((255, 255, 255), 6, .7 * a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: the golden pot of nectar rises shining out of the ocean of milk; a deva (Indra) at the left and an asura at
    the right both reach for it, big, faces below the hook card."""
    look.sun(.3, .1, .3); u = ss(t / D); z = 1.12 + .1 * u; y0 = G + 80; s = 1.0
    cam(c, z, 540, hy(z, top_y(y0, s), 700)); bg(c, "kshir", p_kshir, -20 * u, 0)
    rise = ss(t / 1.2); ky = y0 - 380 - 120 * rise
    look.light(c, 540, ky - 160, (255, 220, 140), 380, .3 * rise)
    kalash(c, 540, ky, .9, T)
    g = ss((t - .3) / .8)
    stand(c, "indra", "stand", 190 + 20 * g, T, s, 1, y0, weapon=False, mood="angry", lean=8 + 6 * g, a1u=60 + 50 * g, a1f=80 + 30 * g, head=-6 * g)
    stand(c, "asur0", "stand", 890 - 20 * g, T + .5, 1.04, -1, y0 + 6, weapon=False, mood="angry", lean=8 + 6 * g, a1u=60 + 50 * g, a1f=80 + 30 * g, head=-6 * g)
    vig(c)
def s_vishala(c, t, D, tk, T):
    """Morning on the north bank: Ram steps up beside Vishvamitra and asks him about the shining city of Vishala."""
    u = ss(t / D); z = 1.28 + .08 * u; y0 = G + 40; s = 1.0
    cam(c, z, 590, hy(z, top_y(y0, s), 640)); bg(c, "vishala", p_vishala, -30 * u, 0)
    stand(c, "vishvamitra", "stand", 880, T, 1.02, -1, y0 + 10, weapon=False, mood="happy", head=-4 + 4 * ss((t - 1.5) / .6), a1u=20, a1f=50)
    walk(c, "ram", 120, 300, t, 0, 1.0, s, 1, y0, weapon=True, mood="n", talk=tk.get("RAM", 0))
    vig(c)
def s_manthan(c, t, D, tk, T):
    """Vishvamitra, close, starts the story; then the churning: Mandara in the ocean of milk with Vasuki round it, the
    devas pulling at the left and the asuras at the right in turn."""
    cut = D * .3
    if t < cut:
        u = ss(t / cut); z = 1.6 + .08 * u; y0 = G + 40; s = 1.02
        cam(c, z, 600, hy(z, top_y(y0, s), 620)); bg(c, "vishala", p_vishala, 20 * u, 0)
        stand(c, "vishvamitra", "stand", 600, T, s, -1, y0, weapon=False, mood="happy", talk=tk.get("VM", 0), a1u=40, a1f=100)
        vig(c); return
    q = t - cut; u = ss(q / (D - cut)); z = .98 + .06 * u; y0 = G + 140; s = .9
    look.sun(.3, .1, .3); cam(c, z, 540, 1060); bg(c, "kshir", p_kshir, 20 * u, 0)
    mandar(c, 540, SEA + 70, .82, T)
    sea_band(c, T)
    ph = sin(T * 2.4); hr = y0 - 400 * s
    snake(c, [(60, hr + 10), (300, hr - 100), (440, SEA - 80)], 40, T)
    snake(c, [(1020, hr + 10), (780, hr - 100), (640, SEA - 80)], 40, T)
    puller(c, "indra", 190, y0, s, 1, T, ph, "n")
    puller(c, "asur0", 890, y0, 1.0 * s, -1, T, -ph, "angry")
    vig(c)
def s_vish(c, t, D, tk, T):
    """Vasuki rears up with an open mouth; dark green poison rolls out over the sea; then a deva and an asura shrink back
    in fear as it spreads towards them."""
    cut = D * .55
    if t < cut:
        look.sun(a=0); u = ss(t / cut); z = 1.05 + .1 * u
        cam(c, z, 560, 960); bg(c, "kshir", p_kshir, -20 * u, 0)
        mandar(c, 160, SEA + 70, .7, T)
        sea_band(c, T)
        hood(c, 640, 980, 1.1, T, -1, ss(t / .6))
        venom(c, 560, 760, T, ss((t - .3) / (cut - .3)))
        vig(c); return
    q = t - cut; u = ss(q / (D - cut)); z = 1.36 + .06 * u; y0 = G + 40; s = 1.0
    look.mood("raat"); look.sun(a=0); cam(c, z, 540, hy(z, top_y(y0, s), 640)); bg(c, "kshir", p_kshir, 10 * u, 0)
    venom(c, 1200, 700, T, .9 + .1 * u)
    b = ss(q / .6)
    stand(c, "dev", "block" if b > .5 else "stand", 320 - 40 * b, T, s, 1, y0, weapon=False, mood="shock", head=-14 * b)
    stand(c, "asur0", "block" if b > .5 else "stand", 760 - 30 * b, T + .4, 1.02, 1, y0 + 6, weapon=False, mood="shock", head=-14 * b)
    vig(c)
def s_shiv(c, t, D, tk, T):
    """Vishnu, close, facing us, speaks (the first gift is Mahadev's); then Shiva, big, raises his hand: the dark poison
    streams to his palm and is gone; the sky clears and a soft light stays around him."""
    cut = D * .42
    if t < cut:
        u = ss(t / cut); z = 1.5 + .08 * u; y0 = G + 40; s = 1.0
        look.sun(a=0); cam(c, z, 540, hy(z, top_y(y0, s) - 40, 620)); bg(c, "divya", p_divya, 10 * u, 0)
        look.light(c, 540, y0 - 480, (200, 220, 255), 520, .35)
        front(c, "vishnu", 540, y0, s, T, sit=0, arms=("rest", "talk", ss((t - .2) / .4)), mood="happy", shadow=False)
        vig(c); return
    q = t - cut; L = D - cut; u = ss(q / L); z = 1.36 + .1 * u; y0 = G + 40; s = 1.04
    look.sun(a=0); cam(c, z, 540, hy(z, top_y(y0, s) - 60, 640)); bg(c, "kshir", p_kshir, -10 * u, 0)
    gone = ss((q - L * .2) / (L * .55))
    hx, hyy = 540 - 160 * s, y0 - 480 * s
    venom(c, hx - 200 + 500 * gone, hyy - 200, T, max(0., .8 - .8 * gone), 1 - gone)
    for i in range(10):
        k = (q * 1.4 + i / 10) % 1
        if gone < .98: c.drawCircle(hx - 420 * (1 - k) + 40 * sin(i), hyy - 120 * (1 - k) * sin(i + 1), 26 * (1 - k) + 6, fill((50, 110, 50), .6 * (1 - gone)))
    look.light(c, 540, y0 - 420 * s, (180, 220, 255), 560, .5 * gone)
    front(c, "shiva", 540, y0, s, T, sit=0, arms=("rest", "abhay", ss(q / .4)), mood="happy" if gone > .6 else "n", shadow=False)
    vig(c)
def s_kurma(c, t, D, tk, T):
    """Under the sea: the great mountain sinks down through the water; then the tortoise rises under it and holds it on
    his back; the mountain stops and the coils turn again."""
    look.mood("raat"); look.sun(a=0); u = ss(t / D); z = .92 + .06 * u
    cam(c, z, 540, 980); bg(c, "tal", p_tal, 0, -20 * u)
    up = ss((t - D * .32) / (D * .3))
    sink = 260 * ss(t / (D * .4)) - 60 * up
    look.light(c, 540, 1500 - 40 * up, (150, 255, 200), 640, .45 * up)
    kurma(c, 430, 1980 - 360 * up, .9, T, .3 + .7 * up)
    mandar(c, 540, 1000 + sink, 1.05, T * (.2 + .8 * up))
    vig(c)
def s_ratna(c, t, D, tk, T):
    """Treasures rise from the ocean of milk: the white horse Uccaihshravas comes up out of the waves; then, at last,
    the golden pot of nectar rises in a soft golden light."""
    look.sun(a=0); u = ss(t / D); cut = D * .5
    if t < cut:
        z = 1.12 + .06 * u; cam(c, z, 540, 1040); bg(c, "kshir", p_kshir, -20 * u, 0)
        r_ = ss(t / (cut * .8))
        ghoda(c, 500, 1660 - 200 * r_, 1.5, T * .4, 1, (250, 248, 242))
        sea_front(c, 1340, T)
        vig(c); return
    q = t - cut; v = ss(q / (D - cut)); z = 1.25 + .08 * v
    cam(c, z, 540, 1040); bg(c, "kshir", p_kshir, 20 * v, 0)
    r_ = ss(q / 1.2); ky = 1420 - 360 * r_
    look.light(c, 540, ky - 160, (255, 220, 140), 420, .35 * r_)
    kalash(c, 540, ky, 1.1, T)
    sea_front(c, 1340, T)
    vig(c)
def s_yuddh(c, t, D, tk, T):
    """The battle for the nectar at dusk: Indra and an asura clash, weapons ring; behind them more devas and asuras
    fight; sparks and embers rise (no blood)."""
    look.mood("sandhya"); look.sun(a=0); u = ss(t / D); z = 1.2 + .1 * u; y0 = G + 60; s = 1.0
    sx = 10 * sin(T * 31) * (1 if (t % .9) < .15 else 0)
    cam(c, z, 540 + sx, hy(z, top_y(y0, s), 640)); bg(c, "ran", p_ran, -30 * u, 0)
    k = sin(T * 4)
    stand(c, "dev", "strike" if k < 0 else "guard", 300, T, .62, 1, y0 - 220, weapon=True, mood="angry", shadow=False)
    stand(c, "asur1", "block" if k < 0 else "guard", 760, T, .64, -1, y0 - 220, weapon=True, mood="angry", shadow=False)
    stand(c, "indra", "strike" if k > 0 else "guard", 330, T, s, 1, y0, weapon=True, mood="angry")
    stand(c, "asur0", "block" if k > 0 else "guard", 750, T + .3, 1.04, -1, y0 + 6, weapon=True, mood="angry")
    if k > .6: clash(c, T, 560, y0 - 520, 1.)
    look.particles(c, "ember", T, 30, (-200, 600, 1280, 1700), 961)
    vig(c)
def s_mohini(c, t, D, tk, T):
    """Payoff: in a soft light Mohini (Vishnu's maya form) stands holding the pot of nectar; then Indra, big, happy,
    raises his hand: the asuras are beaten and he is king of the devas."""
    cut = D * .55
    if t < cut:
        u = ss(t / cut); z = 1.42 + .1 * u; y0 = G + 40; s = 1.0
        look.sun(a=0); cam(c, z, 540, hy(z, top_y(y0, s) - 40, 640)); bg(c, "divya", p_divya, -10 * u, 0)
        a = ss(t / .7)
        look.light(c, 540, y0 - 420, (255, 210, 230), 560, .55 * a)
        front(c, "mohini", 540 + 6 * sin(T * 1.2), y0, s, T, sit=0, arms="namaste", mood="happy", shadow=False)
        kalash(c, 540 + 6 * sin(T * 1.2), y0 - 300 * s, .42, T)
        vig(c); return
    q = t - cut; u = ss(q / (D - cut)); z = 1.38 + .08 * u; y0 = G + 40; s = 1.02
    look.sun(.3, .1, .3); cam(c, z, 540, hy(z, top_y(y0, s) - 40, 640)); bg(c, "divya", p_divya, 10 * u, 0)
    stand(c, "dev", "namaste", 220, T, .9, 1, y0 - 10, weapon=False, mood="happy", head=-6 + 4 * sin(T * 1.7))
    front(c, "indra", 650, y0, s, T, sit=0, arms=("rest", "abhay", ss((q - .2) / .5)), mood="happy", shadow=True)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 46): at dusk in a forest, Diti, grieving and determined, joins her hands before the sage Kashyap."""
    look.mood("sandhya"); look.sun(a=0); u = ss(t / D); z = 1.22 + .06 * u; y0 = G + 40
    cam(c, z, 560, hy(z, top_y(y0, 1.0), 660)); bg(c, "van", p_van, -30 * u, 0)
    stand(c, "kashyap", "stand", 810, T, 1.0, -1, y0 + 6, weapon=True, mood="n", head=-4 + 3 * sin(T * 1.2))
    stand(c, "diti", "namaste", 300, T, 1.0, 1, y0, weapon=False, mood="sad", head=-4 + 4 * sin(T * 1.5))
    vig(c)

N = (S, "+2%", "+0Hz"); VMV = (M, "-2%", "-18Hz"); RAMV = (M, "+0%", "+4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+14%", "+8Hz"), "सोचो, देवता-असुर अमृत के लिए लड़े, पर अमृत ले कौन गया?", "Socho, devta-asur *amrit* ke liye lade, par amrit le *kaun* gaya?", pad=.1),
 L("vishala", "RAM", (M, "+2%", "+6Hz"), "गुरुदेव, गंगा पार यह सुंदर विशाला नगरी किसकी है?", "Gurudev, Ganga paar yeh sundar *Vishala* nagri kiski hai?", pad=.1),
 L("manthan", "VM", VMV, "सुनो राम! अमर होने के लिए देवता और असुरों ने वासुकि और मंदर पर्वत से क्षीरसागर मथा।", "Suno Ram! Amar hone ke liye devta aur asuron ne *Vasuki* aur *Mandar* parvat se *Kshirsagar* matha.", pad=.1),
 L("vish", "N", (S, "+10%", "-2Hz"), "हज़ार साल बाद वासुकि ने विष उगला, जो सारे संसार को जलाने लगा!", "Hazaar saal baad Vasuki ne *vish* ugla, jo saare sansaar ko *jalaane* laga!", pad=.1),
 L("shiv", "N", (S, "-4%", "+0Hz"), "विष्णु बोले, पहला भाग महादेव का। और शिव ने विष अमृत की तरह पी लिया!", "Vishnu bole, pehla bhaag *Mahadev* ka. Aur Shiv ne vish *amrit* ki tarah pee liya!", pad=.12, pre=.2),
 L("kurma", "N", (S, "+6%", "+0Hz"), "फिर मंदर डूबने लगा, तो विष्णु ने कछुआ बनकर उसे अपनी पीठ पर थाम लिया!", "Phir Mandar *doobne* laga, to Vishnu ne *kachhua* bankar use apni peeth par thaam liya!", pad=.1),
 L("ratna", "N", (S, "-2%", "+2Hz"), "फिर निकले उच्चैःश्रवा घोड़ा, कौस्तुभ मणि, और अंत में अमृत!", "Phir nikle *Ucchaihshrava* ghoda, Kaustubh mani, aur ant mein *amrit*!", pad=.1),
 L("yuddh", "N", (S, "+12%", "-4Hz"), "अमृत के लिए देवताओं और असुरों में भयंकर युद्ध छिड़ गया!", "Amrit ke liye devtaon aur asuron mein *bhayankar yuddh* chhid gaya!", pad=.1),
 L("mohini", "N", (S, "-6%", "+2Hz"), "तब विष्णु ने मोहिनी रूप धरकर अमृत ले लिया! असुर हारे, और इंद्र देवताओं के राजा बने।", "Tab Vishnu ne *Mohini* roop dharkar amrit le liya! Asur haare, aur *Indra* devtaon ke raja bane.", pad=.2, pre=.5),
 L("agle", "N", (S, "+6%", "+4Hz"), "अगले भाग में: दिति ने माँगा इंद्र को मारने वाला पुत्र!", "Agle bhaag mein: *Diti* ne maanga Indra ko maarne wala *putra*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, vishala=0, manthan=1, vish=2, shiv=1, kurma=1, ratna=1, yuddh=2, mohini=1, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 294, 330, 392, 440]; r = random.Random(96)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .26
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .36 if k % 8 == 0 else .24)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .08)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    flow = lambda t, d, g: au.add(f, t, au.band(au.noise(d), 200, 1800) * np.minimum(1, np.arange(int(d * SR)) / SR / .4), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.0), .18); au.add(f, s + .6, au.bell(523, 3.0), .1)
        if n == "manthan": flow(s + D * .3, D * .7, .1)
        if n == "vish": au.add(f, s + .1, boom(1.2), .22); flow(s, D, .12)
        if n == "shiv": au.add(f, s + D * .45, au.bell(392, 3.0), .14)
        if n == "kurma": au.add(f, s + D * .4, boom(1.0), .2); flow(s, D, .08)
        if n == "ratna": au.add(f, s + .3, au.bell(659, 3.0), .1); au.add(f, s + D * .55, au.bell(784, 3.0), .14)
        if n == "yuddh":
            for k in range(int(D / .5)): au.add(f, s + k * .5 + .1, au.band(au.noise(.08), 2000, 7000) * np.hanning(int(.08 * SR)), .2)
        if n == "mohini": au.add(f, s + .5, au.bell(523, 3.0), .14); au.add(f, s + D * .55, boom(.8), .12)
        if n == "agle": au.add(f, s + .2, au.bell(440, 3.0), .12)
if __name__ == "__main__": run("bhaag096", LINES, SH, ("RAMAYAN  |  BHAAG 96", "SAMUDRA MANTHAN"), mus, fx)
