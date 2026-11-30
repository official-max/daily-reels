"""Ramayan bhaag 7 (Uttar kaand, sarg 6, second half): Malyavan hears of Vishnu's promise and warns his brothers;
Sumali and Mali boast; the rakshas army leaves Lanka for Devalok despite omens; Vishnu puts on his armour, mounts
Garud, the wind of Garud's wings scatters the rakshasas' standards, and they loose a storm of arrows at him.
Script: scripts/007.md. Characters from cast/ramayan.json via the factory (no new named character). 60 fps.
    python engine/bhaag007.py preview   -> out/preview_bhaag007.jpg
    python engine/bhaag007.py           -> out/sample_bhaag007.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, embers, aura, vig, stars, clouds, thump, boom, GY, speed
import factory as fa
from bhaag001 import petals, shadow_of, bolt
from bhaag003 import sparkle, city
from bhaag004 import cloud_seat
from bhaag005 import fire, quake
from bhaag006 import chakra, wgrad, cloudbank, walker, floater
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: Vishnu, Malyavan, Sumali, Mali from the design file; army, messenger, siddhas one-time
CASTF = fa.load()
RAK = [fa.auto("rakshas", k, CASTF, f"Rakshas {k}") for k in (21, 23, 27, 29, 31)]
DOOT = fa.auto("sainik", 15, CASTF, "Devdoot")
SID = [fa.auto("rishi", k, CASTF, f"Siddh {k}") for k in (12, 14)]
for sp in CASTF + RAK + [DOOT] + SID: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
BRO = ("malyavan", "sumali", "mali")
ARMY = tuple(s["name"].lower().replace(" ", "") for s in RAK)

# ---------------- places, painted once
def p_chhat(c):
    """Lanka's palace roof at night: violet sky, the gold city below, a gold railing in front."""
    r = random.Random(701); wgrad(c, [(0, (14, 8, 40)), (.5, (70, 30, 90)), (.75, (170, 70, 80)), (1, (40, 20, 50))], -240, H + 240); stars(c, r, 90, 700)
    city(c, r, 540, 760, 380); glow(c, 540, 900, 500, (255, 160, 80), .35)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1240, W + 240, 1300), fill((210, 150, 50)))
    for i in range(24): x = -230 + i * 66; shape(c, smooth([(x, 1240), (x + 10, 1190), (x + 22, 1170), (x + 34, 1190), (x + 44, 1240)]), (240, 180, 60), 4)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1160, W + 240, 1176), fill((255, 214, 90)))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1300, W + 240, H + 240), fill((90, 40, 70)))
    for i in range(10): y = 1320 + i * 60; c.drawLine(-240, y, W + 240, y, line((140, 70, 100), 4, .5))
def p_itihaas(c):
    """A vision of old wars: deep blue-black space with gold dust."""
    r = random.Random(711); wgrad(c, [(0, (4, 4, 20)), (.6, (30, 20, 70)), (1, (80, 40, 60))], -240, H + 240); stars(c, r, 200, 1900)
    glow(c, 540, 1300, 800, (200, 100, 60), .35)
    cloudbank(c, r, 12, 1380, 1700, (50, 30, 60), .9, 1.0, 1.8)
def p_kooch(c):
    """Lanka's road at red dawn: Lanka on the left, a long road into the sky to the right."""
    r = random.Random(721); wgrad(c, [(0, (70, 20, 40)), (.5, (220, 90, 60)), (.7, (255, 170, 90)), (1, (90, 50, 50))], -240, H + 240)
    glow(c, 820, 900, 500, (255, 220, 140), .55)
    shape(c, poly([(-240, 1150), (-100, 900), (60, 760), (200, 860), (320, 1150)]), (90, 50, 60), 6); city(c, r, 60, 520, 200)
    cloudbank(c, r, 8, 700, 1000, (250, 150, 130), .6)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1140, W + 240, H + 240), fill((120, 70, 60)))
    c.drawPath(poly([(-240, 1300), (W + 240, 1240), (W + 240, 1500), (-240, 1560)]), fill((170, 110, 80)))
    for _ in range(30): x, y = r.uniform(-200, W + 200), r.uniform(1160, 1900); c.drawLine(x, y, x + r.uniform(40, 120), y, line((90, 50, 50), 4, .5))
def p_apshakun(c):
    """Omens: a blood-dark sky over a heaving sea, black mountains."""
    r = random.Random(731); wgrad(c, [(0, (20, 4, 10)), (.45, (110, 20, 30)), (.7, (200, 70, 40)), (1, (20, 10, 30))], -240, H + 240)
    cloudbank(c, r, 14, 80, 600, (40, 10, 20), .85)
    mountains(c, r, 1150, 360, (40, 20, 34), (90, 40, 50))
    c.drawRect(skia.Rect.MakeLTRB(-240, 1200, W + 240, H + 240), fill((20, 20, 40)))
def p_angaar(c):
    """The march through the sky at dusk: dark orange clouds, a cloud road."""
    r = random.Random(741); wgrad(c, [(0, (30, 10, 40)), (.5, (150, 50, 50)), (.8, (240, 120, 60)), (1, (60, 30, 40))], -240, H + 240); stars(c, r, 30, 400)
    cloudbank(c, r, 10, 300, 800, (90, 40, 60), .6)
    cloudbank(c, r, 16, 1240, 1400, (130, 70, 80), .95, 1.0, 1.7)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1360, W + 240, H + 240), fill((110, 60, 70)))
def p_tej(c):
    """Narayan's courtyard at sunrise: white and gold, a great sun-disc, lotus floor."""
    r = random.Random(751); wgrad(c, [(0, (250, 190, 90)), (.5, (255, 236, 190)), (1, (240, 210, 170))], -240, H + 240)
    glow(c, 620, 700, 700, (255, 255, 230), .9)
    for i in range(24): a = i * pi / 12; c.drawLine(620 + 260 * cos(a), 700 + 260 * sin(a), 620 + 900 * cos(a), 700 + 900 * sin(a), line((255, 220, 120), 10, .35))
    cloudbank(c, r, 10, 1050, 1250, (255, 255, 255), .85)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1300, W + 240, H + 240), fill((236, 200, 140)))
    for i in range(8): x = -100 + i * 180; c.drawCircle(x, 1360, 50, line((220, 150, 80), 5, .6)); c.drawCircle(x, 1360, 20, fill((250, 150, 170), .8))
def p_suvarn(c):
    """High golden sky above the clouds, for Garud's flight."""
    r = random.Random(761); wgrad(c, [(0, (40, 80, 170)), (.5, (130, 170, 230)), (.8, (255, 210, 140)), (1, (255, 240, 210))], -240, H + 240)
    glow(c, 860, 400, 380, (255, 250, 220), .8)
    for row in range(3): cloudbank(c, r, 8, 1100 + row * 260, 1200 + row * 260, mix((255, 230, 200), (255, 255, 255), row / 2), .9, 1.0, 1.7)
def p_ran(c):
    """The battle sky: storm purple above, a plain of dark clouds where the army stands."""
    r = random.Random(771); wgrad(c, [(0, (20, 16, 50)), (.45, (90, 50, 110)), (.7, (220, 120, 80)), (1, (50, 30, 50))], -240, H + 240)
    cloudbank(c, r, 10, 100, 600, (50, 40, 80), .7)
    cloudbank(c, r, 16, 1250, 1400, (100, 70, 100), .95, 1.0, 1.8)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1380, W + 240, H + 240), fill((80, 56, 86)))
def p_aandhi7(c):
    """End: dark storm with a gold rim on the horizon."""
    r = random.Random(781); wgrad(c, [(0, (8, 8, 26)), (.6, (50, 40, 90)), (.8, (230, 150, 70)), (1, (30, 20, 40))], -240, H + 240)
    cloudbank(c, r, 14, 50, 800, (30, 26, 60), .85)
    c.drawRect(skia.Rect.MakeLTRB(-240, 1360, W + 240, H + 240), fill((24, 20, 44)))

# ---------------- things
WING = [(0, 0), (-120, -50), (-300, -76), (-450, -50), (-390, -20), (-440, 4), (-340, 16), (-370, 40), (-250, 44), (-120, 40), (-30, 30)]
def wing(c, x0, y0, ang, rgb, band):
    c.save(); c.translate(x0, y0); c.rotate(ang); shape(c, smooth(WING), rgb, 6)
    c.drawPath(smooth([(-20, 10), (-150, -30), (-300, -50)], False), line(band, 16, .9))
    for i in range(3): c.drawLine(-260 - i * 50, -40 + i * 10, -300 - i * 50, 24 + i * 6, line(mix(rgb, INK, .3), 5, .7))
    c.restore()
def garud(c, x, y, k, T, d=1, rider=None, flap=6.):
    """Garud: a great golden bird (side view, head toward d), wings raised up and back, red crest, hooked beak.
    Vishnu stands on his back between the wings and the head."""
    ang = 40 + 30 * sin(T * flap)
    def tf(): c.save(); c.translate(x, y); c.scale(k * d, k)
    tf(); glow(c, 0, -80, 480, (255, 210, 110), .55)
    wing(c, -40, -20, ang + 14, (220, 140, 40), (200, 60, 40))
    for i in range(5): a = -.5 + i * .25; shape(c, smooth([(-170, 30), (-170 - 170 * cos(a), 30 + 170 * sin(a) - 20), (-180 - 190 * cos(a), 40 + 190 * sin(a)), (-150 - 150 * cos(a), 40 + 150 * sin(a) + 10)]), (230, 70, 50) if i % 2 else (250, 190, 60), 5)
    shape(c, smooth([(-200, 30), (-120, -30), (60, -40), (170, -60), (200, -20), (160, 40), (40, 70), (-140, 70)]), (255, 206, 80), 6)
    c.drawPath(smooth([(-60, 50), (60, 40), (150, 10)], False), line((250, 240, 200), 10, .8))
    for i in range(4): shape(c, smooth([(170 - i * 12, -100), (130 - i * 22, -150 - i * 14), (150 - i * 10, -120), (190, -110)]), (220, 50, 50), 4)
    shape(c, oval(210, -90, 58, 52), (255, 220, 100), 6); shape(c, smooth([(250, -110), (300, -100), (325, -70), (300, -60), (290, -76), (252, -66)]), (240, 140, 40), 4)
    c.drawCircle(228, -104, 13, fill((255, 255, 255))); c.drawCircle(232, -104, 7, fill(INK))
    for i in range(3): c.drawLine(20 + i * 30, 66, 10 + i * 34, 110, line((240, 150, 40), 10))
    c.restore()
    if rider: rider(c, x + d * 70 * k, y - 40 * k, .34 * k)
    tf(); wing(c, -60, 0, ang, (255, 196, 60), (230, 70, 50)); c.restore()
def hari(T, n="hero", ch=1.):
    """Rider for garud(): Vishnu standing on Garud's back, the chakra spinning beside his raised hand."""
    def draw(c, x, y, s):
        stand(c, "vishnu", n, x, T, s, 1, y, weapon=True, shadow=False, a1u=60 + 8 * sin(T * 2), a1f=110)
        if ch > 0: chakra(c, x - 250 * s, y - 640 * s + 10 * sin(T * 2), .9 * s, T, ch)
    return draw
def rath(c, x, y, k, T, d=1, rgb=(120, 30, 50), flag=(255, 190, 50), tilt=0., rider=None):
    """A rakshas war chariot: a big spoked wheel, a red box, a pole with a waving flag."""
    c.save(); c.translate(x, y); c.scale(k * d, k)
    c.save(); c.translate(-110, -200); c.rotate(tilt); c.drawLine(0, 0, 0, -300, line((70, 40, 30), 10)); fl = 18 * sin(T * 7)
    c.drawPath(smooth([(0, -300), (70, -290 + fl), (140, -280 - fl * .5), (70, -250 + fl * .5), (0, -230)]), fill(flag)); c.restore()
    c.restore()
    if rider: rider(c)
    c.save(); c.translate(x, y); c.scale(k * d, k)
    shape(c, poly([(-170, -200), (110, -200), (170, -70), (-170, -70)]), rgb, 6); c.drawLine(-170, -190, 120, -190, line((240, 180, 60), 10))
    c.drawLine(160, -90, 330, -110, line((90, 50, 30), 12))
    c.save(); c.translate(-20, -70); c.drawCircle(0, 0, 80, line(INK, 22)); c.drawCircle(0, 0, 80, line((230, 170, 60), 12))
    c.rotate(-T * 200 * d); [c.drawLine(0, 0, 80 * cos(i * pi / 4), 80 * sin(i * pi / 4), line((200, 140, 50), 7)) for i in range(8)]; c.drawCircle(0, 0, 16, fill((250, 210, 90))); c.restore()
    c.restore()
def giddh(c, x, y, k, T, ph=0.):
    """A vulture as a dark shape, circling."""
    f = 40 * sin(T * 5 + ph); c.save(); c.translate(x, y); c.scale(k, k)
    c.drawPath(smooth([(-150, -f), (-70, -24), (0, -6), (70, -24), (150, -f), (70, 12), (0, 26), (-70, 12)]), fill((24, 8, 16)))
    c.drawPath(poly([(0, 20), (-20, 60), (20, 60)]), fill((24, 8, 16))); c.restore()
def baan(c, x0, y0, x1, y1, u, a=1.):
    """One arrow flying from (x0,y0) toward (x1,y1); u = 0..1 progress. A fiery trail, no wound shown."""
    x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; q = math.atan2(y1 - y0, x1 - x0); dx, dy = cos(q), sin(q)
    c.drawLine(x - dx * 220, y - dy * 220, x, y, line((255, 140, 50), 14, .25 * a))
    c.drawLine(x - dx * 110, y - dy * 110, x, y, line((60, 30, 20), 6, a))
    c.drawPath(poly([(x + dx * 26, y + dy * 26), (x - dy * 12, y + dx * 12), (x + dy * 12, y - dx * 12)]), fill((255, 200, 80), a))
    for sgn in (-1, 1): c.drawLine(x - dx * 110, y - dy * 110, x - dx * 140 + sgn * dy * 16, y - dy * 140 - sgn * dx * 16, line((230, 60, 60), 5, a))
def rak_army(c, T, x0, y, n, s, d=1, gap=150, mood="n", walk=True, ps="guard"):
    for i in range(n):
        who = ARMY[i % len(ARMY)]; x = x0 + i * gap * d
        if walk: walker(c, who, x, T + i * .3, s, d, y - (i % 2) * 20, mood, 7.)
        else: stand(c, who, ps, x, T + i * .4, s, d, y - (i % 2) * 20, weapon=True)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.7, 1.3)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.12 - .1 * u, 540, 1020 - 40 * u); bg(c, "chhat", p_chhat, 30 * sin(T * .5))
    g = ss((t - .55) / .5); h = .35 + .65 * g
    for i in range(2): bolt(c, T, int(t * 7) + i * 5, 160 + 760 * i, -100, 700, .8 * max(0., sin(t * 8 + i * 2)))
    glow(c, 540, 700, 520 * h, (255, 220, 120), .7 * h); chakra(c, 540, 700, 1.5 * h, T, h)
    for who, x, s, ps, d in (("sumali", 150, .56, "guard", 1), ("mali", 940, .54, "guard", -1)):
        stand(c, who, ps, x, T + x * .01, s, d, GY + 20, weapon=True, head=-14 * g)
    stand(c, "malyavan", "block" if g > .3 else "stand", 560, T, .68, -1, GY + 30, weapon=False, mood="n", head=-20 * g)
    c.drawPaint(fill((255, 240, 200), .7 * max(0., 1 - abs(t - .7) / .15))); embers(c, T, 40, (255, 140, 60)); vig(c)
def s_salah(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.04 + .06 * u, 560 - 40 * u, 1020); bg(c, "chhat", p_chhat, -40 + 60 * u)
    stand(c, "malyavan", "talk", 760, T, .76, -1, GY + 30, talk=tk.get("MV", 0), weapon=False, a1u=60 + 25 * sin(T * 2.4), a1f=120)
    stand(c, "sumali", "guard", 330, T, .62, 1, GY + 20, weapon=True, head=6); stand(c, "mali", "stand", 110, T + 1, .54, 1, GY + 10, weapon=True, head=6)
    embers(c, T, 20, (255, 150, 70)); vig(c)
def s_itihaas(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 1000); bg(c, "itihaas", p_itihaas, 40 - 80 * u)
    xs = (140, 340, 540, 740, 940); cx = -200 + 1400 * ss((t - .2) / (D - .2))
    for i, x in enumerate(xs):
        a = 1 - ss((cx - x) / 160)
        if a > .01: c.saveLayerAlpha(None, int(255 * a)); shadow_of(c, lambda i=i, x=x: stand(c, ARMY[i], "roar" if i % 2 else "guard", x, T + i, .5 + .06 * (i == 2), 1 if x < 540 else -1, GY + 10, weapon=True, shadow=False), rgb=(20, 8, 30), rim=(200, 80, 255)); c.restore()
        else: sparkle(c, T, 4, 200 + i, x - 80, x + 80, 900, 1300)
    glow(c, cx, 820, 460, (255, 220, 120), .8); chakra(c, cx, 820, 1.8, T, 1.)
    vig(c)
def s_ekta(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .65, .9)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.0 + .12 * u, 540, 1000); bg(c, "chhat", p_chhat, 40)
    g = ss((t - D * .55) / .4); aura(c, 540, 1000, T, 300 + 400 * g, (255, 90, 60))
    stand(c, "sumali", "hero" if g > .5 else "guard", 150, T, .58, 1, GY + 20, weapon=True, a1u=52 + 100 * g, a1f=98 + 70 * g)
    stand(c, "mali", "hero" if g > .5 else "guard", 930, T + 1, .56, -1, GY + 20, weapon=True, a1u=52 + 100 * g, a1f=98 + 70 * g)
    stand(c, "malyavan", "point", 540, T, .7, -1, GY + 30, talk=tk.get("MV", 0), weapon=False, a1u=82 + 60 * g + 6 * sin(T * 3), a1f=92 + 60 * g)
    embers(c, T, 30 + int(30 * g), (255, 120, 60)); vig(c)
def s_sumali(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.06 + .08 * u, 600, 1000); bg(c, "chhat", p_chhat, -60)
    fire(c, 250, GY - 40, .9, T); embers(c, T, 24, (255, 170, 70))
    stand(c, "sumali", "talk", 600, T, .8, -1, GY + 30, talk=tk.get("SU", 0), weapon=True, a1u=60 + 30 * sin(T * 2), a1f=120)
    stand(c, "malyavan", "stand", 940, T, .58, -1, GY + 10, weapon=False, head=8); vig(c)
def s_mali(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .7, 1.)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.1 + .1 * u, 520, 1000); bg(c, "chhat", p_chhat, 60)
    g = ss((t - D * .62) / .4); aura(c, 520, 1000, T, 420 + 200 * g, (255, 110, 60))
    stand(c, "mali", "roar" if g > .5 else "talk", 520, T, .82, 1, GY + 30, talk=tk.get("ML", 0), weapon=True, a1u=60 + 25 * sin(T * 2.6), a1f=120)
    stand(c, "sumali", "guard", 160, T, .6, 1, GY + 10, weapon=True); embers(c, T, 40 + int(40 * g), (255, 120, 50)); vig(c)
def s_kooch(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .04 * u, 480 + 120 * u, 1020); bg(c, "kooch", p_kooch, 60 - 120 * u)
    for i, (x0, fl) in enumerate(((-120, (255, 190, 50)), (420, (230, 50, 60)))):
        x = x0 + 260 * u + 30 * i
        rath(c, x, 1300 - i * 40, .9, T + i, 1, flag=fl, rider=lambda c, x=x, i=i: stand(c, ARMY[i + 1], "guard", x - 20, T + i, .42, 1, 1300 - i * 40 - 170, weapon=True, shadow=False))
    rak_army(c, T, 120 + 300 * u, GY + 40, 5, .46, 1, 190)
    dust(c, 300 + 300 * u, GY + 50, T, 12, 600, (180, 120, 100), 3); vig(c)
def s_apshakun(c, t, D, tk, T):
    qx, qy = quake(t, 9 if t > .4 else 0); c.translate(qx, qy); u = ss(t / D); cam(c, 1.04 + .08 * u, 540, 1000); bg(c, "apshakun", p_apshakun, 30 * sin(T * 3), 0)
    for i in range(2): bolt(c, T, int(t * 6) + i * 3, 260 + 560 * i, -100, 900, .7 * max(0., sin(t * 7 + i * 2)))
    for k in range(5):
        y = 1260 + k * 90 + 30 * sin(T * 3 + k); h = 80 + 60 * sin(T * 2.2 + k * 1.3)
        c.drawPath(smooth([(-240, y)] + [(x, y - h * (.5 + .5 * sin(x * .01 + T * 4 + k))) for x in range(-200, W + 240, 120)] + [(W + 240, y + 200), (-240, y + 200)]), fill(mix((40, 40, 90), (120, 40, 60), k / 5), .9))
        c.drawPath(smooth([(x, y - h * (.5 + .5 * sin(x * .01 + T * 4 + k))) for x in range(-200, W + 240, 120)], False), line((255, 200, 180), 5, .5))
    for i in range(6): a = T * .9 + i * pi / 3; giddh(c, 540 + 400 * cos(a), 680 + 200 * sin(a), 1.1 + .3 * (i % 2), T, i)
    vig(c)
def s_aage(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.02 + .06 * u, 540, 1020); bg(c, "angaar", p_angaar, 80 - 160 * u)
    for i in range(6): shadow_of(c, lambda i=i: walker(c, ARMY[i % 5], -60 + i * 110 + 120 * u, T + i * .3, .36, 1, GY - 90, "n", 7.), rgb=(40, 16, 30), rim=(255, 90, 40))
    for i, (who, s) in enumerate((("malyavan", .66), ("sumali", .68), ("mali", .6))):
        x = 330 + i * 270 + 60 * u; aura(c, x, GY - 200, T + i, 260, (255, 100, 40)); walker(c, who, x, T + i * .4, s, 1, GY + 30 - i * 6)
    embers(c, T, 60, (255, 130, 50)); vig(c)
def s_kavach(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.1 - .08 * u, 560, 1000); bg(c, "tej", p_tej, -30 + 60 * u)
    g = ss((t - D * .35) / .6)
    if g > 0: aura(c, 660, 900, T, 300 + 400 * g, (255, 220, 100))
    for i in range(int(18 * g)): a = i * pi / 9 + T * .6; c.drawLine(660 + 300 * cos(a), 900 + 300 * sin(a), 660 + (420 + 60 * g) * cos(a), 900 + (420 + 60 * g) * sin(a), line((255, 200, 60), 8, .6))
    stand(c, "vishnu", "hero" if g > .5 else "stand", 660, T, .82, -1, GY + 20, weapon=True, head=-4)
    if g > 0: chakra(c, 660 + 250 * .82, GY + 20 - 640 * .82 + 10 * sin(T * 2), .9 * .82 * g, T, g)
    k = 1 - ss((t - D * .55) / .5)
    if k > 0: c.saveLayerAlpha(None, int(255 * k)); stand(c, "devdoot", "kneel", 220 - 120 * (1 - k), T, .58, 1, GY + 30, weapon=False, head=18); c.restore()
    c.drawPaint(fill((255, 250, 230), .8 * max(0., 1 - abs(t - D * .38) / .18))); sparkle(c, T, 14, 111, 300, 1000, 300, 1000); vig(c)
def s_garud(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0, 540, 1000); bg(c, "suvarn", p_suvarn, 120 - 240 * u)
    clouds(c, T, 500, 6, 31, (255, 255, 255), .45, 200, 1000); speed(c, T, 10, 33)
    g = ss(t / (D * .55)); garud(c, -300 + 820 * g, 860 - 60 * g + 20 * sin(T * 2), 1.2, T, 1, hari(T))
    for i, (who, x, d) in enumerate((("siddh12", 150, 1), ("siddh14", 930, -1))): floater(c, who, x, 1420, T + i, .42, d, "namaste", head=-14)
    petals(c, T, 30, 113); vig(c)
def s_aandhi(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.5, 1.)]); c.translate(sx, sy); u = ss(t / D); cam(c, 1.0 + .06 * u, 540, 1000); bg(c, "ran", p_ran, -40 * u)
    g = ss((t - .3) / 1.2)
    r = random.Random(9)
    for i in range(22): y = r.uniform(700, 1500); v = r.uniform(1400, 2400); x = (r.uniform(0, 1600) - T * v) % 1700 - 300; c.drawLine(x, y, x + r.uniform(200, 400), y + 60, line((230, 230, 255), 5, .5 * g))
    for i, (x, fl) in enumerate(((140, (255, 190, 50)), (620, (230, 50, 60)))):
        rath(c, x - 40 * g, 1380, .7, T + i, 1, flag=fl, tilt=-80 * g + 6 * sin(T * 9) * g)
    for i in range(3): stand(c, ARMY[i], "hit" if g > .4 else "guard", 300 + i * 260 - 30 * g, T + i, .44, 1, GY + 10, weapon=g < .5, mood="sad")
    for i in range(4):
        q = ss((t - .5 - i * .15) / 1.0)
        if q > 0: c.save(); c.translate(360 + i * 160 - 500 * q, 1250 - 200 * q); c.rotate(-720 * q + i * 40); c.drawLine(-60, 0, 60, 0, line((200, 200, 210), 10, 1 - q * .6)); c.restore()
    garud(c, 660, 500 + 20 * sin(T * 2), .9, T, -1, hari(T), flap=10.); vig(c)
def s_baan(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .08 * u, 600, 900); bg(c, "ran", p_ran, 40, -20 * u)
    gx, gy = 640, 540 + 20 * sin(T * 2); aura(c, gx, gy - 60, T, 520, (255, 220, 120))
    garud(c, gx, gy, .9, T, -1, hari(T))
    r = random.Random(11)
    for i in range(26):
        x0 = r.uniform(-100, 500); ph = r.uniform(0, 1); sp = r.uniform(1.3, 2.); w = ((t * sp + ph) % 1.0)
        if t * sp + ph > 1: baan(c, x0, 1500, gx + r.uniform(-260, 260), gy - 60 + r.uniform(-200, 160), w * .82, .9)
    for i in range(3): stand(c, ARMY[i + 1], "point", 120 + i * 180, T + i, .44, 1, GY + 20, weapon=True, a1u=150 + 6 * sin(T * 4 + i), a1f=160)
    vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.0 + .1 * u, 540, 1000); bg(c, "aandhi7", p_aandhi7, 0, 30 - 60 * u)
    for i in range(2): bolt(c, T, int(t * 5) + i * 7, 200 + 680 * i, -100, 600, .7 * max(0., sin(t * 6 + i * 2)))
    garud(c, 640 - 60 * u, 560 + 20 * sin(T * 2), .9, T, -1, hari(T))
    for i, who in enumerate(BRO): shadow_of(c, lambda who=who, i=i: stand(c, who, "hero" if i == 1 else "guard", 150 + i * 220, T + i, .5, 1, GY + 30, weapon=True, shadow=False), a=.95, rim=(255, 110, 50))
    embers(c, T, 30, (255, 140, 60)); vig(c); c.drawPaint(fill((6, 4, 20), .45 * ss((t - 3.2) / .5)))

N, MY, SU, ML = (S, "+2%", "+0Hz"), (M, "-6%", "-22Hz"), (M, "-4%", "-28Hz"), (M, "+8%", "-20Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "विष्णु जी का वचन: राक्षसों का नाश! और ये खबर पहुँची माल्यवान तक!", "Vishnu ji ka vachan: rakshason ka *naash!* Aur ye khabar pahunchi *Malyavan* tak!", pad=.3),
 L("salah", "MV", MY, "देवता शंकर से होकर नारायण तक पहुँचे। हरि ने हमारे नाश का वचन दिया है!", "Devta *Shankar* se hokar *Narayan* tak pahunche. Hari ne hamare naash ka vachan diya hai!", pad=.3),
 L("itihaas", "MV", MY, "नारायण ने हिरण्यकशिपु, नमुचि, कालनेमि जैसे असुरों को मारा है!", "Narayan ne *Hiranyakashipu*, Namuchi, *Kalanemi* jaise asuron ko maara hai!", pad=.3),
 L("ekta", "MV", MY, "इसलिए हम तीनों एक होकर नारायण का सामना करें!", "Isliye hum teeno *ek* hokar Narayan ka *saamna* karein!", pad=.3),
 L("sumali", "SU", SU, "हमने वेद पढ़े, दान दिए, यज्ञ किए, लंबी आयु का वर पाया है!", "Humne *Ved* padhe, daan diye, *yagya* kiye, lambi aayu ka var paaya hai!", pad=.3),
 L("mali", "ML", ML, "मृत्यु हो या नारायण, कोई हमसे लड़ने का साहस नहीं करता! चलो, देवताओं पर टूट पड़ें!", "*Mrityu* ho ya Narayan, koi humse ladne ka *saahas* nahi karta! Chalo, devtaon par toot padein!", pad=.3),
 L("kooch", "N", N, "घमंड में चूर राक्षस रथों, हाथियों और शेरों पर सवार होकर देवलोक की ओर निकले!", "*Ghamand* mein choor rakshas rathon, haathiyon aur sheron par savaar hokar *devlok* ki or nikle!", pad=.3),
 L("apshakun", "N", N, "तब भयंकर अपशकुन हुए: समुद्र उमड़ा, पर्वत काँपे, गिद्ध मँडराने लगे।", "Tab bhayankar *apshakun* hue: samudra umda, parvat kaanpe, *giddh* mandraane lage.", pad=.3),
 L("aage", "N", N, "पर राक्षस रुके नहीं। आगे-आगे तीनों भाई, जलते अंगारों जैसे!", "Par rakshas *ruke nahi.* Aage-aage teeno bhai, jalte *angaaron* jaise!", pad=.3),
 L("kavach", "N", N, "देवदूत से खबर पाकर, नारायण ने हज़ार सूर्यों जैसा कवच पहना, और शंख, चक्र, गदा, धनुष लिए।", "Devdoot se khabar paakar, Narayan ne *hazaar suryon* jaisa *kavach* pehna, aur shankh, chakra, gada, dhanush liye.", pad=.3),
 L("garud", "N", N, "फिर पर्वत जैसे विशाल गरुड़ पर सवार हुए। पीतांबर में श्याम हरि, जैसे बादल में बिजली!", "Phir parvat jaise vishaal *Garud* par savaar hue. *Peetambar* mein shyam Hari, jaise badal mein bijli!", pad=.3),
 L("aandhi", "N", N, "गरुड़ के पंखों की आँधी से राक्षसों के ध्वज गिर पड़े, हथियार बिखर गए!", "Garud ke pankhon ki *aandhi* se rakshason ke *dhwaj* gir pade, hathiyaar bikhar gaye!", pad=.3),
 L("baan", "N", N, "तब हज़ारों राक्षसों ने माधव पर बाणों की बौछार कर दी...", "Tab hazaaron rakshason ne *Madhav* par *baanon* ki bauchhaar kar di...", pad=.5),
 L("end", "N", N, "अगले भाग में: गरुड़ पर विष्णु जी और राक्षसों का महायुद्ध!", "Agle bhaag mein: Garud par Vishnu ji aur rakshason ka *mahayuddh!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, salah=1, itihaas=2, ekta=2, sumali=1, mali=2, kooch=3, apshakun=2, aage=2, kavach=1, garud=2, aandhi=3, baan=3, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73, .3), (110, .2), (147, .14)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .35 * q + f))
    sc = [294, 311, 370, 392, 440, 523, 587]; r = random.Random(17)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .2
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .8 if k % 8 == 0 else .55)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 380 * x) * np.exp(-x * 50), .3)
            if k % (4 if h else 6) == 0: f = r.choice(sc) / (2 if h == 3 else 1); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.2), .6); au.add(f, s + .7, boom(1.6), .9); au.add(f, s + .72, au.bell(880, 2.5), .35)
        if n == "itihaas": au.add(f, s + .3, au.sweep(200, 900, 2.5, 3), .25)
        if n == "ekta": au.add(f, s + D * .65, boom(1.4), .8)
        if n == "mali": au.add(f, s + D * .7, boom(1.4), .8)
        if n == "kooch":
            for i in range(int(D / .5)): au.add(f, s + i * .5, thump(50, .4, 8), .5)
        if n == "apshakun": au.add(f, s + .4, boom(2.0), .8); wh(s + 1.2, .3, 1.5)
        if n == "kavach": au.add(f, s + D * .38, au.sweep(300, 1400, 1.8, 3), .3); au.add(f, s + D * .4, au.bell(990, 3), .45)
        if n == "garud": wh(s + .1, .4, 1.6); au.add(f, s + .3, au.bell(660, 2.5), .3)
        if n == "aandhi": au.add(f, s + .5, boom(1.4), .8); wh(s + .4, .5, 2.0)
        if n == "baan":
            for i in range(10): wh(s + .3 + i * D / 12, .2, .25)
        if n == "end": au.add(f, s + .2, boom(1.2), .5); wh(s + .8, .4, 1.2)
if __name__ == "__main__": run("bhaag007", LINES, SH, ("RAMAYAN  |  BHAAG 7", "RAKSHASON KI CHADHAI"), mus, fx)
