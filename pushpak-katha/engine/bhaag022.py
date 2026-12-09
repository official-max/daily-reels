"""Ramayan bhaag 22 (Uttar kaand, sarg 20): Ravan and the devarshi Narad. Ravana roams the earth frightening its people
and sees Narada on a cloud; he salutes him and asks why he has come. Narada: stay a moment, your exploits pleased me.
Why torment men who are already under the power of Death, worn by age, disease, hunger and thirst, now dancing, now in
tears? Go to Yama's abode and conquer him: when Death is subdued the whole universe is subdued. Ravana laughs: he will
conquer Rasatala, subdue the serpents and the gods and churn the ocean for the nectar. Narada: why another path? The
road to Yama's city is very hard. Ravana laughs like autumn thunder: it is as good as done! I will slay Vaivasvata,
son of Surya, and overcome the four guardians of the world. He goes south with his ministers. Narada reflects: how can
he conquer Yama who punishes all beings at the end of their lives? I will go and see this fight myself.
Script: scripts/022.md. Ravan and Narad from cast/ramayan.json; villagers and ministers made here. 60 fps.
    python engine/bhaag022.py preview   -> out/preview_bhaag022.jpg
    python engine/bhaag022.py           -> out/sample_bhaag022.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, vig, clouds, thump, boom, clang, GY, tree
import factory as fa
from bhaag001 import petals, bolt
from bhaag003 import pushpak, sparkle
from bhaag006 import wgrad, cloudbank, walker
import bhaag021                      # registers Narad's veena (fa.WEAPONS["veena"])
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast: Ravan and Narad from the design file; villagers and ministers made here
CASTF = fa.load()
for sp in CASTF: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
BASEV = dict(kind="human", build="normal", crown="none", tilak="none", eyes="calm", top="uttariya", lower="dhoti", weapon="none", pose="stand", size=.95)
GAON = dict(
    budha=dict(BASEV, name="Budha gaonwala", age="old", build="thin", skin=[200, 150, 110], hair="short", hair_rgb=[230, 230, 230], beard="long", cloth=[150, 120, 90], edge=[240, 230, 210], jewel=[200, 200, 200], eyes="sleepy"),
    kisan=dict(BASEV, name="Kisan", age="young", skin=[170, 110, 70], hair="short", hair_rgb=[20, 16, 16], beard="moustache", cloth=[240, 236, 220], edge=[60, 120, 200], jewel=[200, 170, 60]),
    stri=dict(BASEV, name="Gaon ki stri", sex="f", age="adult", skin=[220, 170, 130], hair="long", hair_rgb=[20, 14, 14], beard="none", top="blouse", lower="saree", cloth=[60, 140, 90], edge=[250, 200, 60], jewel=[250, 200, 60], tilak="bindi"),
    nartak=dict(BASEV, name="Nartak", age="young", skin=[200, 140, 100], hair="long", hair_rgb=[30, 20, 20], beard="none", cloth=[240, 120, 40], edge=[255, 220, 90], jewel=[250, 210, 70], eyes="kind"),
)
for k, sp in GAON.items(): rig.CAST[k] = fa.make(sp)
MANTRI = []
for i in range(2): k = f"mantri22{i}"; sp = fa.auto("rakshas", 2201 + i, CASTF, k); sp.update(weapon="none"); rig.CAST[k] = fa.make(sp); MANTRI.append(k)

def blend(a, b, u, **k): return {q: POSE[a][q] + (POSE[b][q] - POSE[a][q]) * u for q in BASE} | k
def flash(c, t, at, a=.6, rgb=(255, 250, 230)): c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .14)))

# ---------------- places, painted once
def p_gagan(c):
    """High above the earth at golden hour: peach and gold sky, a low sun, soft cloud banks: the road of the devarshi."""
    r = random.Random(2201); wgrad(c, [(0, (60, 90, 170)), (.45, (230, 170, 160)), (.75, (255, 215, 150)), (1, (255, 236, 200))], -320, H + 320)
    glow(c, 860, 760, 360, (255, 240, 190), .8); c.drawCircle(860, 760, 90, fill((255, 246, 210)))
    cloudbank(c, r, 6, 450, 800, (255, 230, 220), .45); cloudbank(c, r, 8, 1350, 1950, (255, 246, 236), .95)
def p_dharti(c):
    """The earth seen from Pushpak: green fields in squares, a winding river, small villages, blue hills, thin clouds."""
    r = random.Random(2202); wgrad(c, [(0, (90, 150, 230)), (.35, (190, 220, 245)), (.42, (150, 190, 150)), (1, (90, 150, 80))], -320, H + 320)
    mountains(c, r, 820, 90, (120, 150, 180), (200, 215, 230))
    for j in range(9):
        y = 860 + j * j * 14; hh = 14 + j * 6
        for i in range(-3, 16):
            x = i * (90 + j * 20) - (j % 2) * 40; c.drawRect(R(x, y, x + 80 + j * 18, y + hh), fill(r.choice([(120, 170, 80), (170, 190, 90), (100, 150, 70), (200, 190, 110)])))
    c.drawPath(smooth([(-320, 1900), (200, 1500), (700, 1250), (420, 1050), (640, 900), (560, 850)], False), line((90, 150, 210), 40))
    c.drawPath(smooth([(-320, 1900), (200, 1500), (700, 1250), (420, 1050), (640, 900), (560, 850)], False), line((170, 210, 240), 14))
    for x, y, k in ((160, 1000, .6), (860, 1120, .8), (300, 1350, 1.0), (980, 1500, 1.1)):
        for q in range(4): hx = x + q * 50 * k; c.drawRect(R(hx, y, hx + 36 * k, y + 26 * k), fill((220, 190, 150))); c.drawPath(poly([(hx - 6 * k, y), (hx + 18 * k, y - 20 * k), (hx + 42 * k, y)]), fill((150, 80, 50)))
def p_gaon(c):
    """A village of the human world: mud huts with thatch, a well, a big tree, wheat fields, morning light."""
    r = random.Random(2203); wgrad(c, [(0, (120, 180, 230)), (.6, (240, 230, 200)), (1, (240, 220, 170))], -320, H + 320)
    mountains(c, r, 1060, 120, (150, 170, 160), (220, 230, 225))
    c.drawRect(R(-320, 1060, W + 320, 1200), fill((210, 190, 110)))
    for i in range(50): x = -300 + i * 36; c.drawLine(x, 1200, x + 6, 1110 + 20 * sin(i), line((190, 160, 70), 5))
    for x, w in ((-120, 300), (300, 260), (820, 320)):
        shape(c, poly([(x, 1330), (x, 1110), (x + w, 1110), (x + w, 1330)]), (200, 140, 100), 6)
        shape(c, poly([(x - 40, 1120), (x + w / 2, 980), (x + w + 40, 1120)]), (210, 180, 90), 6)
        c.drawRect(R(x + w / 2 - 40, 1200, x + w / 2 + 40, 1330), fill((90, 60, 40)))
    tree(c, 640, 1240, 420, r, (70, 130, 60))
    c.drawRect(R(-320, 1320, W + 320, H + 320), fill((200, 170, 120)))
    for i in range(30): x, y = r.uniform(-300, W + 300), r.uniform(1360, 1900); c.drawOval(R(x - 26, y - 6, x + 26, y + 6), fill((170, 140, 90), .6))
def p_sagar(c):
    """The dark ocean at dusk: storm clouds, deep blue waves with white crests, a red line of light at the horizon."""
    r = random.Random(2204); wgrad(c, [(0, (30, 20, 60)), (.45, (120, 50, 80)), (.55, (240, 120, 80)), (.6, (40, 60, 120)), (1, (10, 30, 70))], -320, H + 320)
    for i in range(14): x, y, k = r.uniform(-200, W + 200), r.uniform(150, 800), r.uniform(.8, 1.6); [c.drawCircle(x + q * 80 * k, y - (2 - abs(q)) * 24 * k, 110 * k, fill(mix((40, 30, 70), (90, 60, 100), r.random()), .75)) for q in range(-2, 3)]
    for j in range(12):
        y = 1150 + j * j * 6 + j * 30
        pts = [(-320 + i * 60, y + 14 * sin(i * 1.3 + j)) for i in range(30)]; c.drawPath(smooth(pts, False), line((200, 220, 255), 4 + j * .6, .55))
def p_dakshin(c):
    """The road to the south: a dark red sky, black rock spires, a barren plain going into the distance."""
    r = random.Random(2205); wgrad(c, [(0, (30, 10, 20)), (.5, (150, 40, 40)), (.62, (240, 120, 60)), (1, (70, 30, 30))], -320, H + 320)
    for x, h in ((-100, 520), (120, 380), (880, 460), (1120, 600), (980, 300)):
        shape(c, poly([(x - 90, 1250), (x - 30, 1250 - h), (x + 10, 1250 - h - 40), (x + 80, 1250)]), (40, 24, 30), 5)
    mountains(c, r, 1180, 80, (80, 30, 40), (120, 60, 60))
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((90, 50, 40)))
    for i in range(8): y = 1260 + i * i * 10; c.drawLine(-320, y, W + 320, y, line((70, 36, 30), 4, .5))
def p_yamdwar(c):
    """The teaser: a huge black stone gate of the south, fire bowls on both sides, smoky violet sky."""
    r = random.Random(2206); wgrad(c, [(0, (16, 8, 24)), (.6, (70, 30, 60)), (1, (40, 16, 30))], -320, H + 320)
    for x in (140, 940):
        shape(c, poly([(x - 120, 1350), (x - 100, 420), (x + 100, 420), (x + 120, 1350)]), (50, 44, 56), 6)
        for k in range(6): c.drawLine(x - 100, 520 + k * 140, x + 100, 520 + k * 140, line((30, 26, 36), 5))
    shape(c, poly([(-60, 440), (1140, 440), (1100, 300), (-20, 300)]), (60, 52, 66), 6)
    shape(c, poly([(140, 300), (540, 160), (940, 300)]), (60, 52, 66), 6)
    c.drawRect(R(-320, 1340, W + 320, H + 320), fill((40, 30, 36)))
    for i in range(6): y = 1360 + i * i * 14; c.drawLine(-320, y, W + 320, y, line((60, 46, 50), 4, .6))

# ---------------- things
def megh(c, x, y, k=1.0, a=.97):
    """The small cloud Narad stands on."""
    for i in range(7): q = i - 3; c.drawCircle(x + q * 64 * k, y + 30 * k - (3 - abs(q)) * 14 * k, (96 - abs(q) * 8) * k, fill((255, 252, 250), a))
    c.drawOval(R(x - 230 * k, y + 40 * k, x + 230 * k, y + 120 * k), fill((255, 240, 236), a))
def narad(c, n, x, y, T, s=1.0, d=-1, cloud=True, **k):
    yy = y + 14 * sin(T * 1.4)
    if cloud: megh(c, x, yy + 10, s)
    stand(c, "narad", n, x, T, s, d, yy, weapon=k.pop("weapon", True), shadow=False, mood=k.pop("mood", "n"), **k)
def ravan_in(T, n="hero", x=-150, d=1, s=1.15, **k):
    return lambda c: stand(c, "ravan", n, x, T, s, d, -40, weapon=False, mood=k.pop("mood", "angry"), shadow=False, **k)
def deck(c, xp, yp, k, T, n="hero", rx=0, d=1, s=1.15, extra=None, **kw):
    """Pushpak with Ravan standing in front of it on the deck (his face never behind the dome)."""
    yy = yp + 10 * sin(T * 2); pushpak(c, xp, yp, k, T)
    if extra: extra(yy)
    stand(c, "ravan", n, xp + rx * k, T, s * k, d, yy - 60 * k, weapon=False, mood=kw.pop("mood", "angry"), shadow=False, **kw)
def agni(c, x, y, T, k=1.0):
    """A fire bowl on a stand."""
    shape(c, poly([(x - 50 * k, y), (x + 50 * k, y), (x + 30 * k, y + 50 * k), (x - 30 * k, y + 50 * k)]), (120, 100, 90), 4)
    for i in range(5):
        q = i - 2; h = (120 + 40 * sin(T * 9 + i * 1.7)) * k * (1 - abs(q) * .2)
        c.drawPath(smooth([(x + q * 18 * k - 22 * k, y), (x + q * 18 * k, y - h), (x + q * 18 * k + 22 * k, y)]), fill(mix((255, 90, 30), (255, 220, 90), i % 2), .9))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    e = .7; sx, sy = punchcam(t, [(e, 1.0)], amp=12); c.translate(sx, sy); u = ss(t / D); z = 1.42 - .1 * u
    cam(c, z, 540 + 40 * u, 850); bg(c, "gagan", p_gagan, -50 * u)
    k = ss((t - e) / .35); glow(c, 560, 820, 460, (255, 236, 170), .45 + .2 * k)
    narad(c, "point" if k > .5 else "talk", 560, GY - 260, T, 1.12, -1, a1u=50 + 40 * k, a1f=120 - 30 * k, head=-6 * k)
    sparkle(c, T, 10, 2210, 240, 900, 500, 900); flash(c, t, e, .35, (255, 240, 200)); vig(c)
def s_udaan(c, t, D, tk, T):
    u = ss(t / D); z = 1.12; cam(c, z, 540, 980); bg(c, "dharti", p_dharti, 80 - 160 * u, -40 * u)
    deck(c, 900 - 380 * u, 1430, .72, T, "roar" if (t % 2.4) > 1.4 else "hero", 0, -1)
    clouds(c, T * 2, 900, 4, 22, (255, 255, 255), .45, 300, 1700); vig(c)
def s_milan(c, t, D, tk, T):
    u = ss(t / D); z = 1.02 + .05 * u; cam(c, z, 540, 960); bg(c, "gagan", p_gagan, -30 * u)
    g = ss((t - D * .45) / .5); px = 1250 - 520 * ss(t / (D * .4))
    narad(c, "talk", 230, GY - 200, T, .95, 1, a1u=50, a1f=110)
    deck(c, px, 1460, .72, T, "namaste" if g > .5 else "stand", -60, -1, head=14 * g)
    vig(c)
def s_ruko(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .08 * u; cam(c, z, 560, 770); bg(c, "gagan", p_gagan, 40 * u)
    k = ss((t - .2) / .4)
    narad(c, "talk", 540, GY - 300, T, 1.1, -1, talk=tk.get("NR", 0), a1u=60 + 40 * k + 10 * sin(T * 2), a1f=100 - 20 * k, head=-4)
    sparkle(c, T, 8, 2211, 200, 900, 400, 900); vig(c)
def s_manav(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 540 - 60 * u, 1010); bg(c, "gaon", p_gaon, 40 - 60 * u)
    stand(c, "kisan", "stand", 860, T, .95, -1, GY, weapon=False, a1u=60 + 50 * abs(sin(T * 2.2)), a1f=100, lean=10 * abs(sin(T * 2.2)))
    stand(c, "stri", "stand", 560, T + 1, .92, 1, GY - 20, weapon=False, a1u=40, a1f=130, head=6)
    stand(c, "budha", "stand", 240 - 30 * u, T + 2, .95, 1, GY, weapon=False, mood="sad", lean=18, head=14, a1u=30, a1f=60)
    vig(c)
def s_dukh(c, t, D, tk, T):
    h = D * .5; u = ss(t / D)
    if t < h:
        z = 1.3; cam(c, z, 560, 980); bg(c, "gaon", p_gaon, -30 * u)
        w = sin(T * 4); stand(c, "nartak", "stand", 560 + 30 * w, T, 1.0, 1 if w > 0 else -1, GY, weapon=False, mood="n", a1u=140 + 30 * w, a1f=170, a2u=120 - 30 * w, a2f=160, head=10 * w, j=40 * abs(sin(T * 4)))
        petals(c, T, 20, 2212)
    else:
        q = t - h; z = 1.45 + .06 * ss(q / (D - h)); cam(c, z, 540, 1040); bg(c, "gaon", p_gaon, 30 * u)
        stand(c, "stri", "kneel", 560, T, 1.0, 1, GY, weapon=False, mood="sad", head=28, a1u=150, a1f=150, lean=20 + 4 * sin(T * 3))
    vig(c)
def s_yam(c, t, D, tk, T):
    e = D * .5; sx, sy = punchcam(t, [(e, .9)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.4 + .1 * u; cam(c, z, 540, 790); bg(c, "gagan", p_gagan, -40 * u)
    k = ss((t - e) / .4); glow(c, 540, 820, 420, (255, 220, 150), .3 + .3 * k)
    narad(c, "point" if k > .5 else "talk", 540, GY - 280, T, 1.12, 1, talk=tk.get("NR", 0), a1u=60 + 30 * k, a1f=110 - 20 * k, head=-8 * k)
    vig(c)
def s_rasatal(c, t, D, tk, T):
    u = ss(t / D); z = 1.08 + .05 * u; cam(c, z, 540, 1075); bg(c, "sagar", p_sagar, 50 * u)
    k = ss((t - D * .5) / .5)
    for i in range(3): bolt(c, t, 2220 + i, 900 - i * 340, -200, 500, .4 * max(0., sin(T * 3 + i * 2)) ** 8)
    deck(c, 540, 1560, 1.0, T, "point" if k > .5 else "talk", -20, 1, talk=tk.get("RV", 0), a1u=60 + 25 * k + 10 * sin(T * 2), a1f=110 - 20 * k, head=-6)
    vig(c)
def s_kathin(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .08 * u; cam(c, z, 540, 770); bg(c, "gagan", p_gagan, -40 * u)
    narad(c, "talk", 540, GY - 300, T, 1.1, 1, talk=tk.get("NR", 0), a1u=40 + 25 * sin(T * 1.6), a1f=130, head=10)
    sparkle(c, T, 8, 2213, 200, 900, 400, 900); vig(c)
def s_garaj(c, t, D, tk, T):
    evs = [D * .3, D * .65]; sx, sy = punchcam(t, [(e, 1.2) for e in evs], amp=18); c.translate(sx, sy)
    u = ss(t / D); z = 1.06 + .06 * u; cam(c, z, 540, 1075); bg(c, "sagar", p_sagar, -40 * u)
    for i, e in enumerate(evs):
        if 0 <= t - e < .25: c.drawPaint(fill((200, 210, 255), .3 * (1 - (t - e) / .25))); bolt(c, t, 2230 + i, 260 + 500 * i, -200, 700, 1 - (t - e) / .25)
    deck(c, 540, 1560, 1.0, T, "roar", 0, -1, head=-16 - 6 * sin(T * 7))
    vig(c)
def s_pran(c, t, D, tk, T):
    e = D * .55; sx, sy = punchcam(t, [(e, 1.0)], amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.08 + .05 * u; cam(c, z, 540, 1075); bg(c, "dakshin", p_dakshin, 40 * u)
    k = ss((t - e) / .35)
    deck(c, 540, 1560, 1.0, T, "point" if k > .5 else "talk", -20, 1, talk=tk.get("RV", 0), a1u=60 + 30 * k, a1f=110 - 25 * k, head=-8)
    flash(c, t, e, .3, (255, 160, 100)); vig(c)
def s_dakshin(c, t, D, tk, T):
    u = ss(t / D); z = 1.12 - .06 * u; cam(c, z, 540, 1000); bg(c, "dakshin", p_dakshin, -60 * u)
    x = 480 + 380 * ss((t - .4) / (D - .4)); y = 1380 - 160 * u; k = .72 - .22 * u
    def extra(yy):
        for i, dx in enumerate((-230, 230)): stand(c, MANTRI[i], "stand", x + dx * k, T + i, .95 * k, 1, yy - 60 * k, weapon=False, shadow=False, mood="angry")
    deck(c, x, y, k, T, "point", 0, 1, extra=extra)
    clouds(c, T * 2, 900, 3, 23, (255, 180, 150), .3, 300, 900); vig(c)
def s_soch(c, t, D, tk, T):
    h = D * .55; u = ss(t / D); z = 1.5 + .06 * u; cam(c, z, 540, 770); bg(c, "gagan", p_gagan, 30 * u)
    k = ss((t - h) / .5)
    narad(c, "talk" if k < .5 else "point", 540, GY - 300, T, 1.1, -1 if k < .5 else 1, talk=tk.get("NR", 0), a1u=(100 + 10 * sin(T * 1.5)) * (1 - k) + 80 * k, a1f=150 * (1 - k) + 95 * k, head=16 * (1 - k) - 6 * k)
    sparkle(c, T, 8, 2214, 200, 900, 400, 900); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .1 * u; cam(c, z, 540, 1000); bg(c, "yamdwar", p_yamdwar, 30 * u)
    for x in (140, 940): agni(c, x, 1330, T, 1.2)
    glow(c, 540, 900, 380, (255, 120, 60), .35 + .1 * sin(T * 3))
    deck(c, 540, 1360 - 60 * u, .5 + .12 * u, T, "point", 0, 1)
    vig(c)

N, RV, NR = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "+0%", "+9Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "नारद मुनि ने रावण से कहा: मनुष्यों को छोड़ो, जीतना है तो यमराज को जीतो!", "Narad muni ne Ravan se kaha: manushyon ko chhodo, jeetna hai to *Yamraj* ko jeeto!", pad=.2),
 L("udaan", "N", N, "अनरण्य को हराकर रावण पुष्पक पर पूरी धरती को डराता घूम रहा था।", "Anaranya ko haraakar Ravan *Pushpak* par poori *dharti* ko daraata ghoom raha tha.", pad=.2),
 L("milan", "N", N, "तब उसे बादल पर देवर्षि नारद दिखे। रावण ने प्रणाम किया और पूछा: आप कैसे पधारे?", "Tab use baadal par devarshi *Narad* dikhe. Ravan ne *pranaam* kiya aur poochha: aap kaise padhaare?", pad=.2),
 L("ruko", "NR", NR, "ठहरो रावण! तुम्हारे पराक्रम से मैं प्रसन्न हूँ। एक काम की बात सुनो।", "Thahro Ravan! Tumhare *paraakram* se main prasann hoon. Ek kaam ki *baat* suno.", pad=.2),
 L("manav", "NR", NR, "जिसे देवता भी नहीं मार सकते, वह इन मनुष्यों को क्यों सताए? ये तो पहले से मृत्यु के वश में हैं।", "Jise devta bhi nahi maar sakte, wo in *manushyon* ko kyon sataaye? Ye to pehle se *mrityu* ke vash mein hain.", pad=.2),
 L("dukh", "NR", NR, "बुढ़ापा, रोग, भूख, प्यास! कभी नाच-गाना, कभी आँसू। इन्हें मत सताओ।", "Budhaapa, rog, bhookh, pyaas! Kabhi *naach-gaana*, kabhi *aansu*. Inhe mat sataao.", pad=.2),
 L("yam", "NR", NR, "जीतना है तो यमराज को जीतो! मृत्यु को जीत लिया, तो समझो पूरा संसार जीत लिया!", "Jeetna hai to *Yamraj* ko jeeto! Mrityu ko jeet liya, to samjho poora *sansaar* jeet liya!", pad=.2),
 L("rasatal", "RV", RV, "मैं रसातल जीतूँगा, नागों और देवताओं को झुकाऊँगा, और अमृत के लिए समुद्र मथूँगा!", "Main *Rasatal* jeetunga, naagon aur devtaon ko jhukaaunga, aur amrit ke liye *samudra* mathunga!", pad=.2),
 L("kathin", "NR", NR, "दूसरी राह क्यों? यमराज की नगरी का रास्ता तो बहुत कठिन है!", "Doosri raah kyon? Yamraj ki *nagri* ka raasta to bahut *kathin* hai!", pad=.2),
 L("garaj", "N", N, "यह सुनकर रावण शरद के बादल की गरज जैसा हँसा।", "Yeh sunkar Ravan sharad ke baadal ki *garaj* jaisa *hansa*.", pad=.2),
 L("pran", "RV", RV, "समझो हो गया! मैं सूर्य-पुत्र यम को मारूँगा, और चारों लोकपालों को हराऊँगा!", "Samjho ho gaya! Main *Surya-putra Yam* ko maarunga, aur chaaron *lokpalon* ko haraaunga!", pad=.2),
 L("dakshin", "N", N, "और अपने मंत्रियों के साथ रावण दक्षिण दिशा की ओर चल पड़ा।", "Aur apne *mantriyon* ke saath Ravan *dakshin* disha ki or chal pada.", pad=.2),
 L("soch", "NR", NR, "जो अंत में सबको दंड देते हैं, उन यम को रावण कैसे जीतेगा? यह युद्ध मैं खुद देखने जाऊँगा!", "Jo ant mein sabko *dand* dete hain, un Yam ko Ravan kaise jeetega? Yeh *yuddh* main khud dekhne jaaunga!", pad=.3),
 L("end", "N", N, "अगले भाग में: रावण पहुँचा यमलोक!", "Agle bhaag mein: Ravan pahuncha *Yamlok!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, udaan=2, milan=1, ruko=1, manav=0, dukh=0, yam=2, rasatal=3, kathin=1, garaj=3, pran=3, dakshin=2, soch=1, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65, .24), (98, .16), (131, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(22)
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
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": chime(s + .05, .3); au.add(f, s + .7, boom(1.0), .5)
        if n == "udaan": wh(s + .1, .4, 1.8)
        if n == "milan": au.add(f, s + D * .45, au.bell(523, 2.5), .25)
        if n == "ruko": chime(s + .1, .2)
        if n == "yam": au.add(f, s + D * .5, boom(1.0), .5)
        if n == "rasatal": au.add(f, s + .2, boom(1.4), .45); wh(s + D * .5, .3, 1.2)
        if n == "garaj": [au.add(f, s + D * e, boom(1.4), .7) for e in (.3, .65)]
        if n == "pran": au.add(f, s + D * .55, boom(1.2), .6)
        if n == "dakshin": wh(s + .4, .4, 2.0)
        if n == "soch": au.add(f, s + D * .55, au.bell(660, 2.5), .25)
        if n == "end": au.add(f, s + .2, boom(1.4), .5); chime(s + 1.2, .25)
if __name__ == "__main__": run("bhaag022", LINES, SH, ("RAMAYAN  |  BHAAG 22", "RAVAN AUR NARAD"), mus, fx)
