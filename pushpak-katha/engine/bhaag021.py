"""Ramayan bhaag 21 (Uttar kaand, sarg 19): Ravan and King Anaranya. After Marutta, Ravana roams the royal cities and
tells every king: fight or submit. Dushkanta, Suratha, Gadhi, Gaya, Pururava take counsel and admit defeat. Ravana comes
to Ayodhya, guarded like Amaravati, ruled by Anaranya. "Fight or submit!" Anaranya, indignant: get ready quickly, I am
getting ready too. He marches out with ten thousand elephants, a million horses, thousands of chariots and foot soldiers
covering the earth. After a long fight Ravana's host consumes the army like fire a libation, like the sea a hundred
rivers. Anaranya shoots eight hundred arrows; none wounds Ravana, like rain on a mountain. Ravana strikes him from his
chariot; he falls like a sala tree struck by lightning. Ravana mocks him. Anaranya: Time, not you, has defeated me. If I
have given, sacrificed, done penance and protected my people, my words will be true: in the Ikshvaku line Rama, son of
Dasaratha, will be born and will take your life. Drums in the sky, a rain of flowers; Anaranya goes to heaven.
Script: scripts/021.md. Ravan, Ram, Anaranya, Narad from cast/ramayan.json (Anaranya and Narad added). 60 fps.
    python engine/bhaag021.py preview   -> out/preview_bhaag021.jpg
    python engine/bhaag021.py           -> out/sample_bhaag021.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, vig, clouds, thump, boom, clang, GY, tree
import factory as fa
from bhaag001 import petals, p_sabha, throne, seated, sit_ground, pillar
from bhaag003 import pushpak, sparkle
from bhaag006 import wgrad, cloudbank, walker
from bhaag007 import rath, baan
from bhaag008 import ghoda
from front import front
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

def veena(c, a, b):
    """Narad's veena: a long dark neck with two round gourds, held along the forearm."""
    u, n = fa._ax(a, b); Pt = lambda q, w: (a[0] + u[0] * q + n[0] * w, a[1] + u[1] * q + n[1] * w)
    c.drawLine(*Pt(-200, 0), *Pt(240, 0), line(INK, 20)); c.drawLine(*Pt(-200, 0), *Pt(240, 0), line((120, 60, 30), 12))
    for q in (-200, 190): shape(c, oval(*Pt(q, 36), 46), (220, 150, 60), 5)
    for w in (-5, 5): c.drawLine(*Pt(-190, w), *Pt(240, w), line((255, 240, 200), 2))
fa.WEAPONS["veena"] = veena

# ---------------- cast: everyone from the design file; the other kings, soldiers and rakshas made by the factory
CASTF = fa.load()
for sp in CASTF: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
RAJA = []
for i, nm in enumerate(("Raja Dushyant", "Raja Gaadhi", "Raja Gay")):
    sp = fa.auto("sainik", 2101 + i, CASTF, nm); sp.update(crown="tall", top="uttariya", weapon="none"); k = nm.split()[1].lower()
    rig.CAST[k] = fa.make(sp); RAJA.append(k)
SAI = []
for i in range(3): k = f"sainik21{i}"; rig.CAST[k] = fa.make(fa.auto("sainik", 2110 + i, CASTF, k)); SAI.append(k)
RAK = []
for i in range(3): k = f"rak21{i}"; rig.CAST[k] = fa.make(fa.auto("rakshas", 2120 + i, CASTF, k)); RAK.append(k)

def fy(z, g=GY + 10): return g - 470 / z      # camera centre that keeps the feet just above the captions
def blend(a, b, u, **k): return {q: POSE[a][q] + (POSE[b][q] - POSE[a][q]) * u for q in BASE} | k

# ---------------- places, painted once
def p_nagar(c):
    """A king's city of red sandstone: walls with battlements, a domed gate tower, banners; afternoon light."""
    r = random.Random(2101); wgrad(c, [(0, (90, 150, 220)), (.6, (240, 210, 170)), (1, (250, 230, 190))], -320, H + 320)
    mountains(c, r, 900, 200, (150, 140, 150), (230, 220, 220))
    for x, h in ((-80, 520), (200, 420), (880, 460), (1160, 540)):
        shape(c, poly([(x - 110, 1320), (x - 110, 1320 - h), (x + 110, 1320 - h), (x + 110, 1320)]), (200, 110, 80), 6)
        shape(c, smooth([(x - 120, 1320 - h), (x - 90, 1320 - h - 90), (x, 1320 - h - 140), (x + 90, 1320 - h - 90), (x + 120, 1320 - h)]), (236, 200, 150), 6)
        c.drawLine(x, 1320 - h - 140, x, 1320 - h - 250, line((90, 60, 40), 6)); c.drawPath(poly([(x, 1320 - h - 250), (x + 90, 1320 - h - 225), (x, 1320 - h - 200)]), fill((240, 120, 30)))
    shape(c, poly([(-320, 1320), (-320, 920), (W + 320, 920), (W + 320, 1320)]), (186, 96, 70), 6)
    for i in range(30): x = -320 + i * 62; c.drawRect(R(x, 880, x + 34, 922), fill((186, 96, 70))); c.drawRect(R(x, 880, x + 34, 922), line(INK, 4))
    for i in range(12): x = -280 + i * 140; c.drawRect(R(x, 980 + (i % 2) * 120, x + 50, 1040 + (i % 2) * 120), fill((120, 50, 40)))
    c.drawRect(R(-320, 1310, W + 320, H + 320), fill((210, 180, 130)))
    for i in range(6): c.drawLine(-320, 1350 + i * 100, W + 320, 1350 + i * 100, line((180, 150, 100), 3, .5))
def p_kot(c):
    """Ayodhya seen from outside: white walls guarded like Amaravati, gold towers, a deep moat, saffron flags."""
    r = random.Random(2102); wgrad(c, [(0, (70, 130, 210)), (.55, (200, 226, 246)), (1, (255, 240, 210))], -320, H + 320)
    for x, h in ((60, 640), (300, 760), (540, 900), (780, 760), (1020, 640)):
        shape(c, poly([(x - 80, 1200), (x - 80, 1200 - h), (x - 40, 1200 - h - 110), (x, 1200 - h - 200), (x + 40, 1200 - h - 110), (x + 80, 1200 - h), (x + 80, 1200)]), (250, 236, 210), 6)
        shape(c, oval(x, 1200 - h - 200, 18), (255, 200, 60), 4); c.drawLine(x, 1200 - h - 210, x, 1200 - h - 320, line((120, 80, 40), 6))
        c.drawPath(poly([(x, 1200 - h - 320), (x + 90, 1200 - h - 296), (x, 1200 - h - 270)]), fill((255, 140, 30)))
        for k in range(4): c.drawRect(R(x - 18, 1200 - h + 60 + k * 120, x + 18, 1200 - h + 110 + k * 120), fill((200, 150, 60)))
    shape(c, poly([(-320, 1260), (-320, 980), (W + 320, 980), (W + 320, 1260)]), (246, 230, 200), 6)
    for i in range(30): x = -320 + i * 62; c.drawRect(R(x, 944, x + 34, 982), fill((246, 230, 200))); c.drawRect(R(x, 944, x + 34, 982), line(INK, 4))
    c.drawLine(-320, 1050, W + 320, 1050, line((230, 180, 60), 12))
    c.drawRect(R(-320, 1260, W + 320, 1330), fill((60, 130, 170)))
    for i in range(3): c.drawLine(-320, 1280 + i * 18, W + 320, 1280 + i * 18, line((180, 220, 240), 3, .7))
    c.drawRect(R(-320, 1330, W + 320, H + 320), fill((150, 190, 100)))
    for i in range(40): x, y = r.uniform(-300, W + 300), r.uniform(1350, 1900); c.drawLine(x, y, x + 10, y - 26, line((90, 140, 60), 4))
def p_ranbhoomi(c):
    """The plain before Ayodhya: dusty orange sky, the white city far away, trampled earth."""
    r = random.Random(2103); wgrad(c, [(0, (150, 90, 80)), (.55, (240, 170, 110)), (1, (250, 210, 160))], -320, H + 320)
    for x, h in ((380, 180), (470, 240), (560, 300), (650, 230), (740, 170)): shape(c, poly([(x - 30, 1130), (x - 30, 1130 - h), (x, 1130 - h - 60), (x + 30, 1130 - h), (x + 30, 1130)]), (246, 226, 200), 3)
    c.drawRect(R(300, 1080, 820, 1130), fill((246, 226, 200))); c.drawRect(R(300, 1080, 820, 1130), line(INK, 3))
    mountains(c, r, 1140, 60, (190, 130, 90), (230, 180, 130))
    c.drawRect(R(-320, 1130, W + 320, H + 320), fill((196, 140, 90)))
    for i in range(9): y = 1150 + i * i * 9; c.drawLine(-320, y, W + 320, y, line((170, 110, 70), 4, .45))
    for i in range(30): x, y = r.uniform(-300, W + 300), r.uniform(1200, 1900); c.drawOval(R(x - 30, y - 8, x + 30, y + 8), fill((150, 100, 60), .5))
def p_badal(c):
    """Up among the clouds: the road of the devarshi."""
    r = random.Random(2104); wgrad(c, [(0, (40, 70, 160)), (.5, (150, 150, 220)), (1, (250, 200, 200))], -320, H + 320)
    cloudbank(c, r, 7, 1250, 1900, (255, 250, 252), .95); cloudbank(c, r, 5, 500, 900, (255, 255, 255), .4)

# ---------------- things
def flash(c, t, at, a=.6, rgb=(255, 250, 230)): c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .14)))
def fade(c, a, draw):
    if a <= 0.01: return
    c.saveLayerAlpha(None, int(255 * min(1., a))); draw(); c.restore()
def haathi(c, x, y, k, T, d=1, cloth=(200, 40, 50)):
    """A war elephant, side view (trunk toward d), walking: grey body, red-gold caparison, tusks, swinging trunk."""
    g = T * 5; c.save(); c.translate(x, y); c.scale(k * d, k); G_ = (130, 130, 140)
    def leg(lx, ph, back):
        a = 10 * sin(g + ph); c.save(); c.translate(lx, -200); c.rotate(a); shape(c, poly([(-34, 0), (-30, 200), (34, 200), (34, 0)]), mix(G_, INK, .3 * back), 5)
        c.drawRect(R(-32, 186, 34, 200), fill((230, 220, 200))); c.restore()
    leg(-120, 1.6, 1); leg(110, 4.7, 1)
    shape(c, smooth([(-200, -200), (-170, -330), (0, -380), (150, -340), (200, -240), (170, -170), (-180, -160)]), G_, 7)
    shape(c, poly([(-150, -330), (100, -350), (120, -230), (-160, -210)]), cloth, 5)
    for i in range(6): c.drawCircle(-140 + i * 50, -218, 9, fill((255, 210, 60)))
    c.drawLine(-150, -330, 100, -350, line((255, 210, 60), 10))
    shape(c, oval(220, -300, 90, 84), G_, 6)
    tr = smooth([(270, -260), (300, -160), (290, -60), (320 + 30 * sin(g * .7), -10)], False); c.drawPath(tr, line(INK, 50)); c.drawPath(tr, line(G_, 38))
    shape(c, smooth([(250, -230), (320, -200), (350, -170), (320, -190), (260, -210)]), (250, 246, 230), 4)
    shape(c, smooth([(150, -360), (90, -300), (100, -200), (170, -220), (190, -320)]), mix(G_, (220, 150, 150), .2), 5)
    c.drawCircle(250, -320, 9, fill(INK)); shape(c, poly([(190, -380), (260, -390), (240, -350)]), (255, 200, 60), 3)
    c.drawPath(smooth([(-200, -200), (-230, -140), (-220, -100)], False), line(G_, 10))
    leg(-90, 0, 0); leg(140, 3.1, 0)
    c.restore()
def chariot(c, x, y, k, T, rider=None, d=1): rath(c, x, y, k, T, d, rgb=(240, 210, 130), flag=(255, 130, 30), rider=rider)
def anaranya(c, n, x, T, s=1.0, d=1, y=GY + 10, **k): stand(c, "anaranya", n, x, T, s, d, y, **k)
def ravan(c, n, x, T, s=1.0, d=-1, y=GY + 20, mood="angry", **k): stand(c, "ravan", n, x, T, s, d, y, weapon=k.pop("weapon", False), mood=mood, **k)
def ravan_in(T): return lambda c: stand(c, "ravan", "hero", -150, T, 1.15, 1, -40, weapon=False, mood="angry", shadow=False)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    e = .9; sx, sy = punchcam(t, [(e, 1.1)], amp=14); c.translate(sx, sy); u = ss(t / D); z = 1.1 + .06 * u
    cam(c, z, 520, fy(z) - 70); bg(c, "ran", p_ranbhoomi, -40 * u)
    g = ss((t - .2) / .6); glow(c, 190, 1080, 420 * (.5 + .5 * g), (255, 220, 140), .55 * g)
    anaranya(c, "kneel", 230, T, 1.08, 1, GY + 10, mood="angry", weapon=False, a1u=60 + 80 * g, a1f=80 + 80 * g, head=-14 * g)
    ravan(c, "block" if t > e else "roar", 800 + 20 * ss((t - e) / .4), T, .98, -1, GY + 20, head=-10)
    sparkle(c, T, int(10 * g), 2105, 40, 260, 800, 1200); flash(c, t, e, .45, (255, 230, 170)); vig(c)
def s_nagar(c, t, D, tk, T):
    h = D * .45
    if t < h:
        u = ss(t / h); z = 1.26 + .06 * u; k = ss((t - h * .45) / .35); sx, sy = punchcam(t, [(h * .5, .8)]); c.translate(sx, sy)
        cam(c, z, 540, fy(z) - 80); bg(c, "nagar", p_nagar, 60 - 60 * u)
        ravan(c, "point" if k > .5 else "talk", 600 - 60 * ss(t / .8), T, 1.0, -1, a1u=55 + 30 * k, a1f=120 - 28 * k, head=-8)
        dust(c, 600, GY + 20, t, 10, 400)
    else:
        q = t - h; u = ss(q / (D - h)); z = 1.08 + .06 * u; xc = 540; cam(c, z, xc, fy(z) - 60); bg(c, "nagar", p_nagar, -40 * u)
        for i, (who, x) in enumerate(zip(RAJA, (180, 540, 900))):
            g = ss((q - (D - h) * (.15 + .22 * i)) / .5)
            stand(c, who, "namaste" if g > .5 else "stand", x, T + i, .9, 1 if i == 0 else -1, GY + 10, weapon=False, head=22 * g, lean=10 * g)
    vig(c)
def s_ayodhya(c, t, D, tk, T):
    h = D * .45
    if t < h:
        u = ss(t / h); z = 1.06 + .06 * u; cam(c, z, 540, 980); bg(c, "kot", p_kot, -60 * u)
        pushpak(c, 1100 - 560 * u, 900 + 160 * u, .7, T, rider=ravan_in(T), tilt=-4)
    else:
        q = (t - h) / (D - h); z = 1.32 + .1 * ss(q); cam(c, z, 540, 980 - 40 * ss(q)); bg(c, "sabha", p_sabha)
        seated(c, "anaranya", T, x=540, s=.96, arms="knees" if q < .5 else "abhay")
    vig(c)
def s_lalkaar(c, t, D, tk, T):
    u = ss(t / D); z = 1.28 + .06 * u; k = ss((t - D * .55) / .4); cam(c, z, 560, fy(z) - 80); bg(c, "kot", p_kot, 40 * u)
    ravan(c, "point" if k > .5 else "talk", 640, T, 1.0, 1, talk=tk.get("RV", 0), a1u=55 + 30 * k + 15 * sin(T * 2) * (1 - k), a1f=120 - 28 * k, head=-6)
    vig(c)
def s_uttar(c, t, D, tk, T):
    u = ss(t / D); z = 1.3 + .12 * u; cam(c, z, 540, 980 + 60 * u); bg(c, "sabha", p_sabha)
    up = ss((t - .3) / .9); walk = ss((t - 1.2) / 1.4); g0 = sit_ground(.96); ry = g0 + (GY + 30 - g0) * walk
    front(c, "anaranya", 540, ry, .96 + .1 * walk, T, sit=1 - up, arms=("knees", "talk", up), talk=tk.get("AN", 0), mood="angry", step=(t - 1.2) * 7 if 0 < walk < 1 else 0, shadow=walk > .3)
    vig(c)
def s_sena(c, t, D, tk, T):
    u = ss(t / D); z = 1.12; cam(c, z, 480 + 160 * u, fy(z) - 60); bg(c, "ran", p_ranbhoomi, 40 - 80 * u)
    for i in range(3): haathi(c, -60 + i * 360 + 120 * u, 1160, .55, T + i, 1)
    for i in range(4): ghoda(c, 80 + i * 250 + 200 * u, 1250, .5, T + i * .3, 1, (240, 236, 226) if i % 2 else (120, 80, 50))
    for i in range(5): walker(c, SAI[i % 3], -40 + i * 170 + 220 * u, T + i * .3, .45, 1, 1330 + (i % 2) * 20)
    x = 600 + 140 * u
    chariot(c, x, GY + 30, 1.2, T, rider=lambda c: anaranya(c, "hero", x - 30, T, .78, 1, GY - 200, weapon=True, shadow=False))
    dust(c, x - 200, GY + 40, t, 12, 500, (220, 170, 120), 3); vig(c)
def s_nigal(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .06 * u; cam(c, z, 540, fy(z) - 80); bg(c, "ran", p_ranbhoomi, -40 * u)
    cx = 1300 - 1700 * ss((t - .3) / (D - .6)); c.drawPaint(fill((80, 20, 20), .2))
    for i, x in enumerate((140, 400, 660, 920)):
        a = ss((x - cx) / 200)
        fade(c, a, lambda i=i, x=x: stand(c, SAI[i % 3], "guard", x, T + i, .72, 1, GY + 10 - (i % 2) * 30, weapon=True))
        if 0 < a < 1: dust(c, x, GY + 20, (1 - a) * .8, 10, 300, (230, 150, 90), i)
    for i in range(3):
        x = cx + 120 + i * 230; walker(c, RAK[i], x, T + i * .3, .8, -1, GY + 20 - (i % 2) * 30, "angry")
    glow(c, cx, 1200, 380, (255, 120, 50), .35); vig(c)
def s_baan(c, t, D, tk, T):
    u = ss(t / D); z = 1.06 + .05 * u; cam(c, z, 560, fy(z) - 60); bg(c, "ran", p_ranbhoomi, 30 * u)
    chariot(c, 260, GY + 30, 1.05, T, rider=lambda c: anaranya(c, "guard", 240, T, .82, 1, GY - 170, weapon=True, mood="angry", a1u=90, a1f=96, shadow=False))
    ravan(c, "hero", 870, T, 1.0, -1, GY + 20, head=-6)
    r = random.Random(2106)
    for i in range(14):
        ph = r.uniform(0, 1); w = (t * 1.5 + ph) % 1.; y0 = r.uniform(780, 860); y1 = r.uniform(880, 1180)
        if t * 1.5 + ph > .9:
            if w < .75: baan(c, 430, y0, 740, y1, w / .75, .95)
            else: q = (w - .75) * 4; c.save(); c.translate(740 - 30 * q, y1 + 200 * q * q); c.rotate(70 * q); c.drawLine(-50, 0, 50, 0, line((60, 30, 20), 6)); c.restore()
    vig(c)
def s_gira(c, t, D, tk, T):
    hit = D * .32; sx, sy = punchcam(t, [(hit, 1.5)], amp=20); c.translate(sx, sy)
    u = ss(t / D); z = 1.12; cam(c, z, 560, fy(z) - 40); bg(c, "ran", p_ranbhoomi, -30 * u)
    f = ss((t - hit) / 1.0)
    chariot(c, 260, GY + 30, 1.05, T, rider=(lambda c: anaranya(c, "stand", 250, T, .82, 1, GY - 170, weapon=False, shadow=False)) if t < hit else None)
    if t >= hit:
        v = blend("hit", "down", f, x=250 + 230 * f, h=254 + (70 - 254) * f)
        body(c, "anaranya", live(v, T, .3), GY - 170 + 170 * ss(f * 1.2), .82 + .1 * f, 1, T, weapon=False, mood="sad", shadow=f > .8)
    q = ss((t - hit + .35) / .35)
    ravan(c, "wind" if q < 1 else "follow", 880, T, 1.0, -1, GY + 20, weapon=False)
    flash(c, t, hit, .6); dust(c, 480, GY + 20, t - hit - .6, 12, 300)
    vig(c)
def s_hasi(c, t, D, tk, T):
    u = ss(t / D); z = 1.3 + .06 * u; cam(c, z, 600, fy(z) - 80); bg(c, "ran", p_ranbhoomi, -50 * u)
    k = .5 + .5 * sin(T * 2.2)
    ravan(c, "roar" if t > D * .6 else "talk", 600, T, 1.0, -1, talk=tk.get("RV", 0), a1u=50 + 30 * k, a1f=120, head=-12)
    vig(c)
def s_kaal(c, t, D, tk, T):
    u = ss(t / D); z = 1.55 + .1 * u; cam(c, z, 520, fy(z) - 120); bg(c, "ran", p_ranbhoomi, 40 * u)
    anaranya(c, "kneel", 520, T, 1.05, 1, GY + 10, talk=tk.get("AN", 0), mood="sad", weapon=False, a1u=40 + 20 * sin(T * 1.7), a1f=110, head=6)
    vig(c)
def s_shraap(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .06 * u; cam(c, z, 560, fy(z) - 130); bg(c, "ran", p_ranbhoomi, -30 * u)
    v = ss((t - D * .3) / .9)
    if v > 0:
        glow(c, 790, 900, 480 * v, (255, 230, 150), .7 * v)
        fade(c, .92 * v, lambda: stand(c, "ram", "hero", 790, T, 1.05, -1, GY - 40 - 30 * sin(T * 1.2), weapon=True, shadow=False))
    anaranya(c, "kneel", 280, T, 1.0, 1, GY + 10, talk=tk.get("AN", 0), mood="angry", weapon=False, a1u=80 + 50 * v, a1f=96 + 50 * v, head=-10)
    vig(c)
def s_swarg(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .04 * u; cam(c, z, 540, fy(z) - 140 - 60 * u); bg(c, "ran", p_ranbhoomi, 20 * u)
    r = ss((t - .5) / (D - 1.2))
    glow(c, 420, 1050 - 500 * r, 380, (255, 240, 200), .6)
    fade(c, 1 - .5 * r, lambda: anaranya(c, "namaste", 420, T, .92, 1, GY + 10 - 650 * r, weapon=False, shadow=r < .05))
    if t > D * .5: walker(c, "ravan", 900 + 300 * ss((t - D * .5) / (D * .5)), T, .9, 1, GY + 20, "angry")
    petals(c, T, 50, 2107); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.4 + .08 * u; cam(c, z, 540, 1000 - 30 * u); bg(c, "badal", p_badal, -50 * u)
    y = GY - 160 + 20 * sin(T * 1.4)
    for i in range(5): c.drawCircle(400 + i * 70, y + 30 - abs(i - 2) * 16, 90, fill((255, 255, 255), .95))
    stand(c, "narad", "talk", 540, T, 1.0, -1, y, weapon=True, a1u=50, a1f=100, shadow=False)
    clouds(c, T * 2, 1300, 3, 7, (255, 255, 255), .5, 1350, 1700); vig(c)

N, RV, AN = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "-4%", "-12Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "हारे हुए राजा का शाप: रावण, तेरी मृत्यु मेरे ही वंश में जन्म लेगी!", "Haare hue raja ka *shraap*: Ravan, teri *mrityu* mere hi vansh mein janm legi!", pad=.2),
 L("nagar", "N", N, "मरुत्त के बाद रावण ने हर राजा को ललकारा: युद्ध करो या हार मानो! दुष्यंत, गाधि, पुरूरवा जैसे राजाओं ने हार मान ली।", "Marutt ke baad Ravan ne har raja ko lalkaara: *yuddh* karo ya haar maano! Dushyant, Gaadhi, Pururava jaise rajaon ne *haar* maan li.", pad=.2),
 L("ayodhya", "N", N, "फिर रावण पहुँचा अयोध्या, राजा अनरण्य के पास।", "Phir Ravan pahuncha *Ayodhya*, raja *Anaranya* ke paas.", pad=.2),
 L("lalkaar", "RV", RV, "अनरण्य! युद्ध करो, या हार मानो!", "Anaranya! *Yuddh* karo, ya *haar* maano!", pad=.2),
 L("uttar", "AN", AN, "ठीक है रावण! जल्दी तैयार हो जाओ, मैं भी युद्ध के लिए आता हूँ!", "Theek hai Ravan! Jaldi *taiyaar* ho jao, main bhi yuddh ke liye aata hoon!", pad=.2),
 L("sena", "N", N, "दस हज़ार हाथी, दस लाख घोड़े, हज़ारों रथ और अपार पैदल सेना लेकर अनरण्य निकले।", "Das hazaar *haathi*, das laakh ghode, hazaaron rath aur apaar paidal *sena* lekar Anaranya nikle.", pad=.2),
 L("nigal", "N", N, "पर रावण की सेना ने उसे ऐसे निगल लिया, जैसे समुद्र नदियों को।", "Par Ravan ki sena ne use aise *nigal* liya, jaise *samudra* nadiyon ko.", pad=.2),
 L("baan", "N", N, "अनरण्य ने रावण पर आठ सौ बाण चलाए, पर एक भी उसे घायल न कर सका, जैसे पर्वत पर बारिश!", "Anaranya ne Ravan par *aath sau baan* chalaaye, par ek bhi use ghayal na kar saka, jaise *parvat* par baarish!", pad=.2),
 L("gira", "N", N, "रावण के प्रहार से राजा रथ से गिर पड़े, जैसे बिजली से गिरा साल का पेड़।", "Ravan ke *prahaar* se raja rath se gir pade, jaise bijli se gira *saal ka ped*.", pad=.2),
 L("hasi", "RV", RV, "मुझसे लड़कर क्या मिला? तीनों लोकों में कोई मेरा सामना नहीं कर सकता!", "Mujhse ladkar kya mila? *Teenon lokon* mein koi mera saamna nahi kar sakta!", pad=.2),
 L("kaal", "AN", AN, "मुझे तुमने नहीं, काल ने हराया है! अगर मैंने दान और तप किया है, तो मेरा वचन सुनो!", "Mujhe tumne nahi, *kaal* ne haraaya hai! Agar maine daan aur tap kiya hai, to mera *vachan* suno!", pad=.2),
 L("shraap", "AN", AN, "इसी इक्ष्वाकु वंश में दशरथ के पुत्र राम जन्म लेंगे, और वही तुम्हारे प्राण लेंगे!", "Isi *Ikshvaku* vansh mein Dashrath ke putra *Ram* janm lenge, aur wahi tumhare praan lenge!", pad=.3),
 L("swarg", "N", N, "आकाश में दुंदुभी बजी, फूल बरसे, और राजा अनरण्य स्वर्ग चले गए।", "Aakash mein *dundubhi* baji, phool barse, aur raja Anaranya *swarg* chale gaye.", pad=.3),
 L("end", "N", N, "अगले भाग में: रावण के सामने आए देवर्षि नारद!", "Agle bhaag mein: Ravan ke saamne aaye devarshi *Narad!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, nagar=2, ayodhya=1, lalkaar=3, uttar=2, sena=2, nigal=3, baan=3, gira=3, hasi=2, kaal=0, shraap=2, swarg=1, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .26), (82, .18), (110, .12)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [220, 247, 262, 330, 349, 440]; r = random.Random(21)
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
        if n == "hook": au.add(f, s + .05, boom(1.2), .6); au.add(f, s + .9, boom(1.0), .5)
        if n == "nagar": au.add(f, s + D * .5, boom(1.0), .45)
        if n == "ayodhya": wh(s + .1, .4, 1.6); au.add(f, s + D * .45, au.bell(523, 3.0), .25)
        if n == "lalkaar": au.add(f, s + D * .55, boom(1.0), .5)
        if n == "uttar": au.add(f, s + 1.2, thump(), .6)
        if n == "sena":
            for i in range(6): au.add(f, s + i * D / 6, thump(), .5)
        if n == "nigal": au.add(f, s + .3, boom(1.4), .5); wh(s + D * .5, .4, 1.4)
        if n == "baan":
            for i in range(10): au.add(f, s + .4 + i * D / 11, clang(), .15); wh(s + .3 + i * D / 11, .15, .25)
        if n == "gira": au.add(f, s + D * .32, boom(1.2), .7); au.add(f, s + D * .32 + 1.0, thump(), .7)
        if n == "shraap": au.add(f, s + D * .3, au.bell(660, 3.0), .35); au.add(f, s + D * .3 + .2, au.bell(990, 2.5), .25)
        if n == "swarg":
            for i in range(4): au.add(f, s + i * .35, thump(), .6)
            chime(s + 1.6, .3)
        if n == "end": chime(s + .2, .3)
if __name__ == "__main__": run("bhaag021", LINES, SH, ("RAMAYAN  |  BHAAG 21", "RAVAN AUR ANARANYA"), mus, fx)
