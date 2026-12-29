"""Ramayan bhaag 89 (Baal kaand, sarg 38): Vishvamitra tells Ram: in ancient times Sagara ruled in Ayodhya, brave,
virtuous, loving his subjects, but without issue. His chief queen was Keshini (daughter of the king of Vidarbha), the
second Sumati (daughter of Arishtanemi, sister of Garuda). The king went to the Himalayas and practised austerity for a
hundred years in the forest of Bhriguprasravana; Maharishi Bhrigu, pleased, gave a boon: "you shall beget many sons;
from one queen one son, from the other sixty thousand." The queens asked which of them would have which; Bhrigu: "that
depends on your desires." Keshini chose the one son (founder of the dynasty), Sumati the sixty thousand. Keshini bore
Asamanjasa; Sumati brought forth a gourd, from which, when opened, sixty thousand infants came; nurses placed them in
jars full of butter (ghee) and they grew to manhood. Asamanjasa used to throw children into the Sarayu; the citizens
exiled him. His son Amshuman was esteemed by everyone. After a long time Sagara resolved to perform a sacrifice.
Family-safe telling: Asamanjas "satata tha" only, nothing shown.
Script: scripts/089.md. Sagar from the cast (unchanged); Bhrigu, Keshini, Sumati, Asamanjas, Amshuman new in the cast.
Nurses, princes and citizens are nameless (defined here).
    python engine/bhaag089.py preview   -> out/preview_bhaag089.jpg
    python engine/bhaag089.py           -> out/sample_bhaag089.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front, turn
from bhaag001 import seated, p_sabha, p_dwar, arch
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag073 import flash
from bhaag085 import faded
from bhaag059 import ashva
from bhaag057 import kund
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Sagar", "Bhrigu", "Keshini", "Sumati", "Asamanjas", "Amshuman"):
    rig.CAST[n.lower()] = fa.make(BY[n])
for i, k in enumerate([(240, 236, 226), (150, 200, 120)]):
    rig.CAST[f"dai{i}"] = fa.make(dict(name=f"Dai {i + 1}", kind="human", sex="f", age="adult", skin=[210, 160, 120], hair="braid", hair_rgb=[40, 30, 30],
                                       crown="none", tilak="bindi", eyes="kind", top="blouse", lower="saree", cloth=list(k), edge=[200, 60, 60],
                                       jewel=[250, 220, 120], weapon="none", pose="namaste", size=.9))
YC = [(220, 60, 50), (60, 110, 190), (240, 170, 40), (80, 150, 90), (170, 60, 150), (40, 150, 160), (236, 110, 40), (120, 90, 200)]
YS = [(236, 196, 156), (210, 160, 120), (190, 136, 96), (226, 180, 140)]
for i in range(8):
    rig.CAST[f"yuva{i}"] = fa.make(dict(name=f"Rajkumar {i + 1}", kind="human", age="young", build="strong" if i % 2 else "normal", skin=list(YS[i % 4]),
                                        hair="crown" if i % 3 else "long", hair_rgb=[30, 22, 22], beard="none", crown="low", tilak="u", eyes="calm",
                                        top="uttariya", lower="dhoti", cloth=list(YC[i]), edge=[250, 210, 80], jewel=[250, 240, 220], weapon="none", pose="stand", size=1.0))
for i, k in enumerate([(200, 120, 60), (90, 120, 150), (150, 70, 60)]):
    rig.CAST[f"praja{i}"] = fa.make(dict(name=f"Nagarvasi {i + 1}", kind="human", age="adult" if i else "old", build="normal", skin=list(YS[(i + 1) % 4]),
                                         hair="short", hair_rgb=[60, 50, 50] if i else [220, 220, 220], beard="short" if i != 1 else "moustache", crown="turban",
                                         tilak="dot", eyes="fierce", top="uttariya", lower="dhoti", cloth=list(k), edge=[240, 230, 210], jewel=[200, 160, 80],
                                         weapon="none", pose="stand", size=.96))

# ---------------- places, painted once
G = GY + 40
def p_kaksh(c):
    """Sumati's chamber in the Ayodhya palace: warm red-gold walls with arches, hanging garlands, a low red dais in the
    middle, a polished floor."""
    r = random.Random(8901); vgrad(c, [(0, (90, 30, 40)), (.45, (190, 90, 60)), (.75, (240, 170, 100)), (1, (200, 120, 80))], -320, H + 320)
    for x in range(-260, W + 300, 260): arch(c, x + 130, 1180, 100, 560, (250, 200, 120))
    glow(c, 540, 860, 640, (255, 230, 180), .5)
    for i in range(16): x = -280 + i * 105; c.drawPath(smooth([(x, 330), (x + 52, 400), (x + 105, 330)], False), line((255, 150, 40), 16)); c.drawCircle(x + 52, 410, 9, fill((220, 40, 70)))
    c.drawRect(R(-320, 1180, W + 320, H + 320), fill((150, 70, 50)))
    for y in (1230, 1310, 1420, 1570, 1760): c.drawLine(-320, y, W + 320, y, line((110, 46, 40), 3, .5))
    shape(c, poly([(330, 1330), (330, 1280), (750, 1280), (750, 1330)]), (200, 40, 50), 5); shape(c, poly([(300, 1360), (300, 1330), (780, 1330), (780, 1360)]), (240, 190, 70), 5)
def pine(c, x, y, h, rgb):
    for k in range(4):
        w = h * (.34 - k * .06); yy = y - h * .22 * k
        c.drawPath(poly([(x - w, yy), (x, yy - h * .42), (x + w, yy)]), fill(mix(rgb, (20, 30, 40), .1 * k)))
    c.drawRect(R(x - h * .03, y, x + h * .03, y + h * .1), fill((70, 50, 40)))
def p_bhrigu(c):
    """Bhriguprasravana: a Himalayan forest at a waterfall; snow peaks, dark pines, a white fall into a pool on the
    right, a mossy ledge and a flat rock in the middle."""
    r = random.Random(8902); wgrad(c, [(0, (120, 160, 220)), (.45, (220, 230, 240)), (.62, (250, 236, 210)), (1, (90, 110, 90))], -320, H + 320)
    mountains(c, r, 880, 480, (130, 140, 180), (255, 255, 255), 5)
    mountains(c, r, 1080, 220, (70, 100, 110), (230, 240, 250), 8)
    for i in range(18): x = r.uniform(-300, 1380); pine(c, x, r.uniform(1150, 1250), r.uniform(220, 360), (40, 90, 70))
    c.drawPath(poly([(840, 1300), (860, 700), (990, 680), (1010, 1300)]), fill((110, 110, 120)))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((80, 120, 70)))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1310, 2200); c.drawOval(R(x - 26, y - 8, x + 26, y + 8), fill((100, 150, 80)))
    shape(c, smooth([(380, 1460), (390, 1320), (430, 1298), (650, 1298), (690, 1320), (700, 1460)]), (130, 124, 130), 6)
    c.drawLine(410, 1310, 670, 1310, line((170, 166, 170), 8))
def fall(c, T, a=1.):
    """The waterfall (prasravana): white streaks running down the rock face, spray at the bottom."""
    c.drawRect(R(880, 700, 970, 1300), fill((220, 236, 250), .85 * a))
    for i in range(9):
        x = 888 + i * 9; y = 700 + ((T * 520 + i * 137) % 600)
        c.drawLine(x, y, x, y + 90, line((255, 255, 255), 4, .8 * a))
    for i in range(6): c.drawCircle(925 + 50 * sin(T * 3 + i), 1290 - 10 * abs(sin(T * 4 + i)), 30 + 8 * i, fill((255, 255, 255), .18 * a, 12))
def p_yagya(c):
    """The yagya ground of Ayodhya at dusk: a mandap of red pillars with a gold roof, flags, open sandy ground."""
    r = random.Random(8903); wgrad(c, [(0, (60, 40, 90)), (.4, (220, 110, 80)), (.6, (255, 190, 110)), (1, (170, 110, 70))], -320, H + 320)
    glow(c, 540, 880, 500, (255, 210, 140), .45)
    for x in (120, 380, 700, 960): c.drawRect(R(x - 22, 760, x + 22, 1260), fill((180, 50, 50))); c.drawRect(R(x - 30, 1240, x + 30, 1270), fill((240, 190, 70)))
    shape(c, poly([(40, 780), (540, 560), (1040, 780)]), (240, 180, 60), 6); c.drawRect(R(40, 770, 1040, 800), fill((200, 140, 50)))
    for x in (60, 1020): c.drawLine(x, 780, x, 470, line((120, 80, 40), 7)); c.drawPath(poly([(x, 470), (x + 110, 500), (x, 530)]), fill((255, 130, 30)))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((210, 170, 120)))
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(1280, 2200); c.drawOval(R(x - 30, y - 6, x + 30, y + 6), fill((190, 150, 100)))

# ---------------- things
def _ghada():
    def build(q):
        p = smooth([(40, 30), (14, 70), (8, 120), (30, 160), (90, 160), (112, 120), (106, 70), (80, 30)])
        q.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(8, 0), skia.Point(112, 0)],
                   [col((180, 120, 30)), col((255, 230, 140)), col((230, 170, 50)), col((140, 80, 20))], [0, .3, .6, 1])))
        q.drawPath(p, line((90, 50, 20), 3))
        q.drawRect(R(34, 18, 86, 32), fill((210, 150, 40))); q.drawOval(R(36, 12, 84, 26), fill((255, 244, 200)))
        q.drawLine(14, 96, 106, 96, line((200, 40, 50), 6))
    return look.model("ghada", 120, 162, build)
def ghade(c, xs, y, s0, s1, dy):
    look.row(c, _ghada(), xs, y, s0, s1, (230, 170, 120), dy)
def tumba(c, x, y, k, T, op=0., shake=0.):
    """The gourd of Sumati: a big green-gold bottle gourd on the dais; op 0..1 splits it open from the top."""
    jx = shake * 6 * sin(T * 40)
    def half(d):
        c.save(); c.translate(x + jx + d * 60 * k * op, y); c.rotate(d * 28 * op); c.translate(-x, -y)
        c.clipRect(R(x - 400 if d < 0 else x, y - 700 * k, x if d < 0 else x + 400, y + 10))
        p = smooth([(x, y - 520 * k), (x - 46 * k, y - 470 * k), (x - 60 * k, y - 360 * k), (x - 150 * k, y - 220 * k), (x - 160 * k, y - 80 * k),
                    (x - 90 * k, y), (x + 90 * k, y), (x + 160 * k, y - 80 * k), (x + 150 * k, y - 220 * k), (x + 60 * k, y - 360 * k), (x + 46 * k, y - 470 * k)])
        c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(x - 160 * k, 0), skia.Point(x + 160 * k, 0)],
                   [col((90, 140, 50)), col((200, 220, 110)), col((150, 180, 60)), col((70, 100, 40))], [0, .32, .6, 1])))
        c.drawPath(p, line((40, 60, 20), 5))
        for j in (-1, 1): c.drawPath(smooth([(x + j * 30 * k, y - 470 * k), (x + j * 100 * k, y - 200 * k), (x + j * 70 * k, y - 10 * k)], False), line((240, 220, 120), 4, .6))
        c.restore()
    half(-1); half(1)
    c.drawPath(smooth([(x + jx, y - 520 * k), (x + jx - 10, y - 580 * k), (x + jx + 20, y - 610 * k)], False), line((90, 70, 30), 9))
def sparkle(c, x, y, T, n, rr, a=1., seed=1):
    """Golden sparkles rising and drifting out of a spot (no thin rings)."""
    r = random.Random(seed)
    for i in range(n):
        ph = r.random(); sp = r.uniform(.6, 1.2); q = (T * .5 * sp + ph) % 1; ang = r.uniform(-pi * .9, -pi * .1)
        px, py = x + cos(ang) * rr * q * 1.4, y + sin(ang) * rr * q * 1.6; sz = 5 + 7 * r.random()
        c.drawCircle(px, py, sz * (1 - q * .5), fill((255, 236, 160), a * (1 - q) * .95))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Queen Sumati, big, facing us in her chamber; behind her two long rows of golden ghee-jars run back into the
    palace (sixty thousand sons - how?)."""
    look.sun(a=0); u = ss(t / D); z = 1.0 + .07 * u; y0 = G - 140; cam(c, z, 540, y0 - 470 / z); bg(c, "kaksh", p_kaksh, -16 * u, -60)
    ghade(c, [-20, 60, 130, 190, 240, 285], 1430, 1.15, .45, 250); ghade(c, [1100, 1020, 950, 890, 840, 795], 1430, 1.15, .45, 250)
    glow(c, 540, y0 - 420, 380 + 60 * u + 20 * sin(T * 3), (255, 210, 120), .45)
    front(c, "sumati", 540, y0, 1.14, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .6)), mood="happy" if t > D * .5 else "n", shadow=False)
    flash(c, t, .05, .3, (255, 230, 180)); vig(c)
def s_raja(c, t, D, tk, T):
    """Ayodhya court: King Sagar, Ram's ancestor, sits on the throne facing us, sad (no children); his two queens stand
    beside the throne, looking at him."""
    u = ss(t / D); z = 1.05 + .16 * u; cam(c, z, 540, 960 - 10 * u); bg(c, "sabha", p_sabha)
    seated(c, "sagar", T, 540, .96, arms="knees", mood="sad")
    stand(c, "keshini", "namaste", 175, T, .8, 1, 1300, weapon=False, mood="sad", head=6 * sin(T * 1.1) - 6)
    stand(c, "sumati", "namaste", 905, T + .7, .78, -1, 1300, weapon=False, mood="sad", head=6 * sin(T * 1.3 + 1) - 6)
    vig(c)
def s_tap(c, t, D, tk, T):
    """Bhriguprasravana: Sagar sits on the flat rock facing us, palms joined in tapasya, beside the waterfall; the sun
    swings across the sky (a hundred years pass)."""
    look.sun(a=0); u = ss(t / D); z = 1.05 + .2 * u; cam(c, z, 560, hy(z, 1300 - 700, 520 + 60 * u)); bg(c, "bhrigu", p_bhrigu, 30 * u, 0)
    sx = -100 + ((t / D) * 1.6 % 1) * 1300; glow(c, sx, 470 + 120 * abs(sin(t / D * 1.6 * pi + pi / 2)), 120, (255, 246, 210), .8)
    fall(c, T)
    s = 1.0; front(c, "sagar", 540, 1300 + 150 * s, s, T, sit=1, arms="namaste", mood="n", shadow=False)
    look.particles(c, "petal", T, 10, (-100, 300, 1180, 1500), 891, .6); vig(c)
def s_var(c, t, D, tk, T):
    """Bhrigu walks out of the forest to the king; Sagar bows with joined palms; cut: close on Bhrigu, his hand raised in
    blessing, as he gives the boon."""
    cut = D * .36
    if t < cut:
        u = ss(t / cut); z = 1.08 + .05 * u; y0 = 1470; cam(c, z, 540, hy(z, y0 - 740, 560)); bg(c, "bhrigu", p_bhrigu, -10 * u, 0); fall(c, T)
        b = ss((t - .7) / .6)
        stand(c, "sagar", "namaste", 300, T, 1.0, 1, y0, weapon=False, mood="happy", lean=4 + 10 * b, head=6 + 12 * b)
        walk(c, "bhrigu", 1160, 790, t, 0., 1.3, 1.0, -1, y0 + 10, n="stand", mood="happy", weapon=True)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.38 + .1 * u; y0 = 1460; cam(c, z, 540 + 20 * sin(u * pi), hy(z, y0 - 760, 620)); bg(c, "bhrigu", p_bhrigu, -40 * u, 30); fall(c, T)
        look.sun(a=0); flash(c, q, .03, .3, (255, 250, 230))
        glow(c, 540, y0 - 460, 380 + 20 * sin(T * 2), (255, 240, 200), .4)
        front(c, "bhrigu", 540, y0, 1.04, T, sit=0, arms=("rest", "abhay", ss((q - .2) / .5)), talk=tk.get("BH", 0), mood="happy", shadow=False)
    vig(c)
def s_prashna(c, t, D, tk, T):
    """At the waterfall the two queens come to Bhrigu: Keshini asks, Sumati joins her palms; Bhrigu listens and nods."""
    u = ss(t / D); z = 1.1 + .06 * u; y0 = 1480; cam(c, z, 500 + 30 * u, hy(z, y0 - 720, 580)); bg(c, "bhrigu", p_bhrigu, 20 * u, 0); fall(c, T)
    walk(c, "sumati", -300, 110, t, 0., 1.2, .92, 1, y0 - 10, n="namaste", mood="n")
    walk(c, "keshini", -80, 430, t, .1, 1.3, .96, 1, y0, n="talk", talk=tk.get("KE", 0), mood="n")
    stand(c, "bhrigu", "stand", 830, T, 1.0, -1, y0 + 10, weapon=True, mood="n", head=5 + 7 * sin(T * 2.2) * ss((t - 1.4) / .4))
    vig(c)
def s_chuno(c, t, D, tk, T):
    """Close on Bhrigu ('you choose'); cut: close on Keshini, calm, choosing one son; cut: close on Sumati, glad,
    choosing sixty thousand - a warm light grows behind her."""
    look.sun(a=0); c1, c2 = D * .26, D * .58
    if t < c1:
        u = ss(t / c1); z = 1.36 + .06 * u; y0 = 1460; cam(c, z, 540, hy(z, y0 - 760, 620)); bg(c, "bhrigu", p_bhrigu, 20, 30); fall(c, T)
        front(c, "bhrigu", 540, y0, 1.04, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=.25 * abs(sin(T * 7)), mood="n", shadow=False)
    elif t < c2:
        q = t - c1; u = ss(q / (c2 - c1)); z = 1.34 + .08 * u; y0 = 1460; cam(c, z, 540, hy(z, y0 - 720, 640)); bg(c, "bhrigu", p_bhrigu, -30, 30)
        front(c, "keshini", 540, y0, 1.06, T, sit=0, arms=("rest", "namaste", ss((q - .2) / .4)), mood="n", shadow=False)
        flash(c, q, .02, .2, (255, 250, 240))
    else:
        q = t - c2; u = ss(q / (D - c2)); z = 1.3 + .1 * u; y0 = 1460; cam(c, z, 540, hy(z, y0 - 720, 640)); bg(c, "bhrigu", p_bhrigu, 40, 30)
        glow(c, 540, y0 - 430, 300 + 160 * u + 20 * sin(T * 3), (255, 200, 110), .3 + .25 * u)
        front(c, "sumati", 540, y0, 1.06, T, sit=0, arms=("rest", "abhay", ss((q - .3) / .4)), mood="happy", shadow=False)
        flash(c, q, .02, .2, (255, 250, 240))
    vig(c)
def s_tumba(c, t, D, tk, T):
    """Payoff: in the chamber a great green-gold gourd lies on the dais; it trembles and splits open in a burst of golden
    light, sparkles pour out; Sumati, beside it, joins her palms in wonder."""
    look.sun(a=0); u = ss(t / D); z = 1.0 + .1 * u; cam(c, z, 560, 1000 - 40 * u); bg(c, "kaksh", p_kaksh, 10 * u, 0)
    op = ss((t - D * .5) / .7); sh = ss((t - D * .2) / .5) * (1 - op)
    glow(c, 640, 1060, 260 + 260 * op + 20 * sin(T * 4), (255, 220, 120), .3 + .45 * op)
    tumba(c, 640, 1290, .9, T, op, sh)
    if op > 0: sparkle(c, 640, 1100, T, 30, 520, op, 89)
    b = ss((t - D * .55) / .5)
    stand(c, "sumati", "namaste", 230, T, .96, 1, 1420, weapon=False, mood="happy" if b > .5 else "n", lean=-4 * b, head=-10 * b + 4 * sin(T * 1.4))
    flash(c, t, D * .5, .4, (255, 240, 190)); vig(c)
def s_ghade(c, t, D, tk, T):
    """Two nurses walk along the long rows of golden ghee-jars, lamps glowing; cut: the Ayodhya court, Sagar glad on the
    throne, the grown princes standing in rows on both sides."""
    cut = D * .45
    if t < cut:
        u = ss(t / cut); z = 1.0 + .08 * u; cam(c, z, 540, 1000); bg(c, "kaksh", p_kaksh, -20 * u, 0)
        ghade(c, [140, 220, 290, 350, 400, 440, 475], 1480, 1.4, .5, 270); ghade(c, [940, 860, 790, 730, 680, 640, 605], 1480, 1.4, .5, 270)
        for i, (x, y) in enumerate(((330, 1360), (750, 1360))): look.diya(c, x, y, 1.2, T, i)
        walk(c, "dai0", 760, 660, t, 0., 3., .86, -1, 1330, n="namaste", mood="happy")
        walk(c, "dai1", 340, 420, t, .2, 3., .82, 1, 1310, n="namaste", mood="happy")
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.12 - .1 * u; cam(c, z, 540, 1040); bg(c, "sabha", p_sabha)
        seated(c, "sagar", T, 540, .96, arms=("knees", "abhay", ss((q - .5) / .5)), mood="happy")
        rows = [((-60, 80, 210), 1290, .64), ((870, 1000, 1140), 1290, .64), ((10, 170), 1420, .76), ((910, 1070), 1420, .76)]
        k = 0
        for xs, y, s in rows:
            for x in xs:
                front(c, f"yuva{k % 8}", x, y, s, T + k * .37, sit=0, arms="namaste" if k % 3 else "rest", mood="happy", shadow=False); k += 1
        flash(c, q, .02, .25, (255, 250, 230))
    vig(c)
def s_nikala(c, t, D, tk, T):
    """Ayodhya gate: Prince Asamanjas walks out of the city with his head down while the citizens point him away; cut:
    his son Amshuman, big, facing us, gentle, with joined palms - loved by all."""
    cut = D * .68
    if t < cut:
        u = ss(t / cut); z = 1.08 + .05 * u; y0 = GY + 20; cam(c, z, 520 - 40 * u, hy(z, y0 - 720, 560)); bg(c, "dwar", p_dwar, 20 * u)
        for i, (x, s) in enumerate(((780, .9), (930, .94), (1070, .9))):
            b = ss((t - .3 - i * .2) / .4)
            stand(c, f"praja{i}", "point" if b > .5 else "stand", x, T + i * .4, s, -1, y0 + 10 + i * 8, weapon=False, mood="angry", head=4 * sin(T * 2 + i))
        walk(c, "asamanjas", 470, -140, t, .3, cut - .1, 1.0, -1, y0 + 30, n="stand", mood="sad", head=-16)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.34 + .08 * u; y0 = GY + 40; cam(c, z, 540, hy(z, y0 - 740, 620)); bg(c, "kaksh", p_kaksh, -30 * u, 20)
        look.sun(a=0); glow(c, 540, y0 - 440, 360 + 20 * sin(T * 2), (255, 236, 190), .35)
        front(c, "amshuman", 540, y0, 1.04, T, sit=0, arms=("rest", "namaste", ss((q - .2) / .4)), mood="happy", shadow=False)
        flash(c, q, .02, .25, (255, 250, 230))
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 39): the yagya ground at dusk; the havan fire burns, the decorated white horse stands beside it; then
    a dark gust sweeps through and the horse is gone (who stole it?)."""
    look.mood("sandhya"); u = ss(t / D); z = 1.04 + .1 * u; y0 = 1440; cam(c, z, 540, hy(z, y0 - 640, 620)); bg(c, "yagya", p_yagya, -20 * u)
    kund(c, 300, y0 - 10, T, .9, .3 * abs(sin(T * 2))); look.light(c, 300, y0 - 160, (255, 160, 70), 300)
    g = ss((t - 1.6) / .9)
    faded(c, 1 - g, lambda: ashva(c, 700, y0 + 20, 1.3, T, -1, False))
    if 0 < g < 1:
        for i in range(8): x = 1200 - 900 * g + i * 60; c.drawOval(R(x - 120, y0 - 560 + i * 60, x + 120, y0 - 470 + i * 60), fill((30, 20, 40), .35 * sin(pi * g), 20))
    look.particles(c, "ember", T, 18, (150, 900, 450, 1400), 892); vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-6%", "-18Hz"); BH = (M, "-8%", "-13Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+6Hz"), "एक रानी के साठ हज़ार पुत्र! यह कैसे हुआ?", "Ek *raani* ke *saath hazaar* putra! Yeh kaise hua?", pad=.1),
 L("raja", "VM", (M, "-2%", "-18Hz"), "राम, तुम्हारे पूर्वज राजा सगर की दो रानियाँ थीं, केशिनी और सुमति, पर कोई संतान नहीं।", "Ram, tumhare purvaj Raja *Sagar* ki do raniyan thin, Keshini aur Sumati, par koi *santaan* nahi.", pad=.1),
 L("tap", "N", (S, "-6%", "+0Hz"), "तब सगर ने हिमालय के वन में सौ वर्ष कठोर तप किया।", "Tab Sagar ne *Himalaya* ke van mein *sau varsh* kathor tap kiya.", pad=.1),
 L("var", "BH", BH, "राजन, तुम्हें अनेक पुत्र होंगे! एक रानी से एक पुत्र, और दूसरी से साठ हज़ार!", "Rajan, tumhe anek putra honge! Ek rani se *ek putra*, aur doosri se *saath hazaar*!", pad=.15),
 L("prashna", "KE", (S, "+4%", "+6Hz"), "मुनिवर, किसे एक पुत्र मिलेगा, और किसे साठ हज़ार?", "Munivar, kise *ek putra* milega, aur kise *saath hazaar*?", pad=.12),
 L("chuno", "N", (S, "+4%", "+2Hz"), "भृगु बोले, तुम ही चुनो। केशिनी ने वंश का एक पुत्र माँगा, सुमति ने साठ हज़ार!", "Bhrigu bole, tum hi chuno. Keshini ne *vansh* ka ek putra maanga, Sumati ne *saath hazaar*!", pad=.15),
 L("tumba", "N", (S, "-4%", "+2Hz"), "केशिनी के पुत्र हुए असमंजस। और सुमति से जन्मा एक तुंबा, जिससे निकले साठ हज़ार बालक!", "Keshini ke putra hue *Asamanjas*. Aur Sumati se janma ek *tumba*, jisse nikle saath hazaar baalak!", pad=.2, pre=.4),
 L("ghade", "N", (S, "+6%", "+3Hz"), "घी भरे घड़ों में पलकर, वे सब वीर युवक बने!", "*Ghee* bhare ghadon mein palkar, woh sab *veer* yuvak bane!", pad=.12),
 L("nikala", "N", (S, "+4%", "-2Hz"), "पर असमंजस बच्चों को सताता था, तो प्रजा ने उसे निकाल दिया। उसका पुत्र अंशुमान सबका प्यारा बना।", "Par Asamanjas bachchon ko *satata* tha, to praja ne use *nikaal* diya. Uska putra *Amshuman* sabka pyara bana.", pad=.2),
 L("agle", "N", (S, "+6%", "+6Hz"), "अगले भाग में: सगर के यज्ञ का घोड़ा कौन चुरा ले गया?", "Agle bhaag mein: Sagar ke *yagya* ka *ghoda* kaun chura le gaya?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, raja=0, tap=0, var=1, prashna=1, chuno=1, tumba=2, ghade=1, nikala=1, agle=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 294, 330, 392, 440]; r = random.Random(89)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .24
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .4 if k % 8 == 0 else .26)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .1)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .02, boom(1.0), .3)
        if n == "tap": au.add(f, s + .3, au.band(au.noise(min(3., D)), 300, 3000) * .25, .12)
        if n == "var": au.add(f, s + D * .36, au.bell(392, 2.4), .12)
        if n == "chuno": au.add(f, s + D * .58, au.bell(523, 2.4), .12)
        if n == "tumba": au.add(f, s + D * .5, boom(1.0), .3); au.add(f, s + D * .5 + .1, au.bell(659, 3.0), .14)
        if n == "ghade": au.add(f, s + D * .45, au.bell(440, 2.4), .12)
        if n == "nikala": au.add(f, s + D * .68, au.bell(587, 2.4), .12)
        if n == "agle": au.add(f, s + 1.6, boom(1.0), .22); wh(s + 1.6, .25, 1.0)
if __name__ == "__main__": run("bhaag089", LINES, SH, ("RAMAYAN  |  BHAAG 89", "RAJA SAGAR KA VAR"), mus, fx)
