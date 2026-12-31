"""Ramayan bhaag 94 (Baal kaand, sarg 43): after Brahma leaves, Bhagiratha stands on the tip of one toe, arms raised,
living on air, and worships Shiva for a full year. Mahadeva, pleased: "I will receive the descent of Ganga on my head."
Ganga, as a mighty river, falls with torrential force on Shiva's head, thinking she will bear him down to the nether
world. Shiva reads her thought, grows angry and holds her fast in his locks; for countless years she wanders round in
them and finds no way out. Bhagiratha does penance again; Shiva lets Ganga loose into the Bindusara lake; she divides
into seven streams, three to the east, three to the west, and the seventh follows Bhagiratha's chariot. The gods come
in their vimanas to watch; (Jahnu drinks her up and lets her out again: left out); she reaches the sea and the lower
regions, and as soon as she touches the ashes the sons of Sagara are freed from sin and go to heaven.
Script: scripts/094.md. Bhagirath, Shiva, Brahma from the cast (unchanged).
    python engine/bhaag094.py preview   -> out/preview_bhaag094.jpg
    python engine/bhaag094.py           -> out/sample_bhaag094.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
import front as frontmod
from front import front, turn
from bhaag006 import cloudbank, wgrad
from bhaag007 import rath
from bhaag034 import hy
from bhaag085 import ganga, faded
from bhaag087 import lotus
from bhaag091 import p_paatal
from bhaag092 import heaps
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Bhagirath", "Shiva", "Brahma"):
    rig.CAST[n.lower()] = fa.make(BY[n])
frontmod.ARMS.setdefault("up", ((-62, -30), (-70, -170)))   # both arms raised (tapasya), mirrored by front()

# ---------------- places
G = GY + 40
def p_tapo(c):
    """A bare high plateau of the mountains: a clear cold blue sky, grey-green rock, far snow peaks, a few pines."""
    r = random.Random(9401); wgrad(c, [(0, (40, 80, 150)), (.35, (110, 160, 210)), (.6, (200, 222, 236)), (1, (120, 130, 120))], -320, H + 320)
    for k, (yb, colr, sn) in enumerate(((1120, (130, 150, 180), (246, 250, 255)), (1300, (96, 116, 110), None))):
        pts = [(-320, yb + 300)]; x = -320
        while x < W + 320: pts += [(x + 150, yb - r.uniform(160, 380)), (x + 300, yb - r.uniform(0, 90))]; x += 300
        pts += [(W + 320, yb + 300)]; c.drawPath(poly(pts), fill(colr))
        if sn:
            for i in range(1, len(pts) - 1, 2):
                px, py = pts[i]; c.drawPath(poly([(px, py), (px - 60, py + 80), (px + 60, py + 80)]), fill(sn))
    for x in (-160, 1220, 1100, -40):
        h = r.uniform(240, 340); c.drawPath(poly([(x, 1420 - h), (x - 80, 1420), (x + 80, 1420)]), fill((40, 76, 66)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((120, 128, 112)))
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(1430, 2200); c.drawOval(R(x - 46, y - 10, x + 46, y + 10), fill((100, 108, 94)))
def p_akash(c):
    """Where heaven meets the peaks: a high golden-rose sky, a bank of clouds below, a snowy summit rock in front."""
    r = random.Random(9402); wgrad(c, [(0, (70, 60, 140)), (.3, (210, 140, 170)), (.55, (255, 214, 170)), (1, (200, 210, 236))], -320, H + 320)
    cloudbank(c, r, 10, 1050, 1300, (250, 244, 250), .85, 1.0, 1.8)
    c.drawPath(smooth([(-320, H + 320), (-320, 1460), (200, 1360), (540, 1330), (880, 1360), (W + 320, 1460), (W + 320, H + 320)]), fill((226, 232, 244)))
    c.drawPath(smooth([(-200, 1480), (300, 1400), (540, 1390), (800, 1400), (1280, 1480)], False), line((190, 200, 226), 8, .7))
    cloudbank(c, r, 6, 1500, 1700, (255, 255, 255), .6, 1.2, 2.0)
def p_bindu(c):
    """The Bindusara lake among green hills, mountains behind, under a bright sky."""
    r = random.Random(9403); wgrad(c, [(0, (60, 120, 200)), (.45, (170, 210, 240)), (1, (230, 240, 250))], -320, H + 320)
    mountains(c, r, 1000, 330, (110, 130, 170), (246, 250, 255), 8)
    for k, (yb, colr) in enumerate(((1080, (90, 150, 100)), (1130, (60, 120, 80)))):
        pts = [(-320, yb + 200)]; x = -320
        while x < W + 320: pts += [(x + 130, yb - r.uniform(40, 140)), (x + 260, yb - r.uniform(0, 40))]; x += 260
        pts += [(W + 320, yb + 200)]; c.drawPath(smooth(pts), fill(colr))
    c.drawRect(R(-320, 1150, W + 320, H + 320), fill((40, 110, 150)))
def p_maidan(c):
    """The plains: a wide green land under a warm sky, low hills far away; the road of the chariot."""
    r = random.Random(9404); wgrad(c, [(0, (80, 130, 210)), (.45, (200, 220, 240)), (.62, (250, 230, 190)), (1, (150, 170, 90))], -320, H + 320)
    cloudbank(c, r, 6, 300, 700, (255, 255, 255), .6, .8, 1.3)
    pts = [(-320, 1300)]; x = -320
    while x < W + 320: pts += [(x + 160, 1160 - r.uniform(20, 90)), (x + 320, 1180)]; x += 320
    pts += [(W + 320, 1300)]; c.drawPath(smooth(pts), fill((120, 150, 110)))
    c.drawRect(R(-320, 1200, W + 320, H + 320), fill((140, 170, 80)))
    for i in range(36): x, y = r.uniform(-300, 1380), r.uniform(1230, 2200); c.drawOval(R(x - 30, y - 6, x + 30, y + 6), fill((110, 146, 64)))
    c.drawRect(R(-320, 1480, W + 320, 1600), fill((196, 170, 120)))

# ---------------- things
def summit(c, x, y, w=300):
    """The snowy rock under Shiva's feet."""
    shape(c, smooth([(x - w, y + 40), (x - w * .8, y - 30), (x - w * .2, y - 50), (x + w * .5, y - 40), (x + w, y + 40)]), (236, 240, 250), 5)
def head_y(y0, s): return y0 - 600 * s        # centre of a standing front-view head (front(), sit=0)
def top_y(y0, s): return y0 - 700 * s         # top of the jata
def jata_swirl(c, x, y, r, T, a=1., k=1.):
    """Ganga held in Shiva's locks: rings of white-blue water circling BEHIND his head (drawn before Shiva)."""
    if a <= 0: return
    for i in range(3):
        rr = r * (1 + .22 * i) * k; ph = T * (2.2 - .4 * i) + i * 1.3
        c.drawOval(R(x - rr, y - rr * .9, x + rr, y + rr * .9), line((90, 160, 220), 34 - 6 * i, .5 * a))
        for j in range(6):
            q = ph + j * pi / 3; sw = 40
            c.drawArc(R(x - rr, y - rr * .9, x + rr, y + rr * .9), deg(q), sw, False, line((240, 250, 255), 9 - 2 * i, .85 * a))
def deg(q): return (q * 180 / pi) % 360
def spray(c, x, y, T, n=14, w=160, a=1., seed=1):
    """Foam thrown up where the falling water hits."""
    r = random.Random(seed)
    for i in range(n):
        ph = r.uniform(0, 1); u = (T * 1.4 + ph) % 1; ang = r.uniform(-2.6, -.5); v = r.uniform(.5, 1) * w
        px, py = x + cos(ang) * v * u, y + sin(ang) * v * u + 50 * u * u
        c.drawCircle(px, py, 14 * (1 - u) + 4, fill((245, 252, 255), .8 * a * (1 - u)))
def years(c, t, per=1.3, y=640, a=1.):
    """The sun races across the sky (days and seasons passing)."""
    ph = (t / per) % 1; x = -100 + 1280 * ph; yy = y - 300 * sin(ph * pi)
    glow(c, x, yy, 200, (255, 250, 220), .45 * a); c.drawCircle(x, yy, 60, fill((255, 252, 236), a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Mahadev, big and facing us on a snowy summit; the great stream of Ganga pours from the sky into his jata and
    circles behind his head; he stands firm, his hand raised."""
    look.sun(a=0); u = ss(t / D); z = 1.3 + .08 * u; y0 = G + 40; s = 1.04
    cam(c, z, 540, hy(z, top_y(y0, s), 680)); bg(c, "akash", p_akash, 0, -20 * u)
    hx, hy_ = 540, head_y(y0, s)
    jata_swirl(c, hx, hy_ - 20, 190, T, .9)
    ganga(c, T, [(760, -500), (680, -100), (600, 200), (548, top_y(y0, s) + 30)], 70, 150, 1.)
    summit(c, 540, y0 + 10, 340)
    front(c, "shiva", 540, y0, s, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .6)), mood="n", shadow=False)
    spray(c, 548, top_y(y0, s) - 10, T, 12, 220, .8, 941); vig(c)
def s_tap(c, t, D, tk, T):
    """Bhagirath on a bare high plateau, big, arms raised, standing on the tip of one toe; the sun races over the sky,
    the light turns from day to dusk and back (a whole year)."""
    look.sun(a=0); u = ss(t / D); z = 1.2 + .1 * u; y0 = G; s = 1.04
    cam(c, z, 540, hy(z, top_y(y0, s), 640)); bg(c, "tapo", p_tapo, 30 * u, 0)
    years(c, t, 1.1, 760)
    c.drawOval(R(470, y0 - 10, 560, y0 + 16), fill((80, 84, 74), .7))      # the small rock under his toe
    lift = 14 + 3 * sin(T * 1.7)
    front(c, "bhagirath", 540, y0 - lift, s, T, sit=0, arms="up", mood="n", shadow=False)
    c.drawRect(R(-400, -400, 1500, 2400), fill((30, 20, 70), .18 * (.5 + .5 * sin(t * 2 * pi / 1.1 - 1.4))))
    vig(c)
def s_var(c, t, D, tk, T):
    """Mahadev appears in a soft blue-white light before Bhagirath (two-shot), then close on Mahadev, pleased, speaking."""
    cut = D * .32
    if t < cut:
        look.sun(a=0); u = ss(t / cut); z = 1.08 + .05 * u; y0 = G
        cam(c, z, 560, hy(z, top_y(y0, 1.0), 560)); bg(c, "tapo", p_tapo, -20 * u, 0)
        a = ss(t / (cut * .7))
        glow(c, 780, y0 - 560, 400, (220, 236, 255), .45 * a)
        faded(c, a, lambda: front(c, "shiva", 780, y0 + 10, .98, T, sit=0, arms=("rest", "abhay", a), mood="happy", shadow=False))
        stand(c, "bhagirath", "namaste", 270, T, 1.0, 1, y0 + 40, weapon=False, mood="shock" if a < .6 else "happy", head=-8 * a, lean=8 * a)
        vig(c); return
    q = t - cut; u = ss(q / (D - cut)); z = 1.62 + .08 * u; y0 = G; s = 1.0
    look.sun(a=0); cam(c, z, 540, hy(z, top_y(y0, s), 620)); bg(c, "tapo", p_tapo, 20 * u, 0)
    glow(c, 540, head_y(y0, s), 420 + 20 * sin(T * 2), (220, 236, 255), .35)
    front(c, "shiva", 540, y0, s, T, sit=0, arms=("rest", ("abhay", "talk", ss((q - 1.2) / .5)), 1), talk=tk.get("SH", 0), mood="happy", shadow=False)
    vig(c)
def s_gire(c, t, D, tk, T):
    """Ganga, a mighty river, comes down from the sky and crashes on Mahadev's head; foam bursts, the camera shakes."""
    look.sun(a=0); u = ss(t / D); z = 1.08 + .1 * u; y0 = G + 40; s = 1.0
    a = ss(t / (D * .45)); hit = t > D * .45
    sh = 10 * max(0, 1 - (t - D * .45) / .8) if hit else 0
    cam(c, z, 540 + sh * sin(T * 50), hy(z, top_y(y0, s), 700) + sh * cos(T * 43)); bg(c, "akash", p_akash, -20 * u, 0)
    end_y = -400 + (top_y(y0, s) + 30 + 400) * a
    if hit: jata_swirl(c, 540, head_y(y0, s) - 20, 170, T, ss((t - D * .5) / .8) * .6)
    ganga(c, T, [(820, -600), (720, -300), (620, (end_y - 300) * .5 + 0), (548, end_y)], 60, 140 + 40 * a, 1.)
    summit(c, 540, y0 + 10, 320)
    front(c, "shiva", 540, y0, s, T, sit=0, arms=("rest", "abhay", 1), mood="n", shadow=False)
    if hit: spray(c, 548, top_y(y0, s) - 10, T, 18, 280, 1., 942)
    vig(c)
def s_soch(c, t, D, tk, T):
    """Ganga's pride: the torrent grows wider and darker, a storm of spray; Mahadev stands unmoved (closer)."""
    look.sun(a=0); u = ss(t / D); z = 1.72 + .14 * u; y0 = G + 40; s = 1.0; sh = 6 + 4 * u
    cam(c, z, 540 + sh * sin(T * 47), hy(z, top_y(y0, s), 640) + sh * cos(T * 39)); bg(c, "akash", p_akash, 20 * u, 0)
    c.drawRect(R(-400, -400, 1500, 2400), fill((30, 40, 80), .25 * u))
    jata_swirl(c, 540, head_y(y0, s) - 20, 180, T, .5)
    ganga(c, T, [(800, -600), (700, -300), (610, 100), (548, top_y(y0, s) + 30)], 80 + 60 * u, 200 + 80 * u, 1.)
    summit(c, 540, y0 + 10, 320)
    front(c, "shiva", 540, y0, s, T, sit=0, arms=("rest", "abhay", 1), mood="n", shadow=False)
    spray(c, 548, top_y(y0, s) - 10, T, 22, 320, 1., 943)
    look.particles(c, "rain", T, 30, (100, 200, 1000, 1500), 944, .5); vig(c)
def s_jata(c, t, D, tk, T):
    """Payoff: close on Mahadev, angry; he holds Ganga fast: the stream is drawn into his jata and circles there, strong
    rings of water behind his head; no water reaches the ground."""
    look.sun(a=0); u = ss(t / D); z = 1.55 + .12 * u; y0 = G + 40; s = 1.0
    cam(c, z, 540, hy(z, top_y(y0, s), 640)); bg(c, "akash", p_akash, -10 * u, 0)
    g = ss((t - .6) / 1.2)
    jata_swirl(c, 540, head_y(y0, s) - 20, 170, T, .6 + .4 * g, 1 + .15 * g)
    tail = 1 - ss((t - D * .55) / (D * .35))
    if tail > 0: ganga(c, T, [(800, -600), (700, -300), (610, 100), (548, top_y(y0, s) + 30)], 70, 150, tail)
    front(c, "shiva", 540, y0, s, T, sit=0, arms=("rest", "talk", ss((t - .4) / .5)), mood="angry", shadow=False)
    vig(c)
def s_bhatak(c, t, D, tk, T):
    """Countless years: Ganga circles in Mahadev's locks while the sky turns day and night; then Bhagirath, palms
    joined, does tapasya again on the plateau."""
    cut = D * .5
    if t < cut:
        look.sun(a=0); u = ss(t / cut); z = 1.4 - .1 * u; y0 = G + 40; s = 1.0
        cam(c, z, 540, hy(z, top_y(y0, s), 660)); bg(c, "akash", p_akash, 10 * u, 0)
        years(c, t, .9, 700, .8)
        jata_swirl(c, 540, head_y(y0, s) - 20, 180, T * 1.6, 1.)
        summit(c, 540, y0 + 10, 320)
        front(c, "shiva", 540, y0, s, T, sit=0, arms=("rest", "abhay", 1), mood="n", shadow=False)
        c.drawRect(R(-400, -400, 1500, 2400), fill((20, 20, 70), .25 * (.5 + .5 * sin(t * 2 * pi / .9))))
        vig(c); return
    q = t - cut; u = ss(q / (D - cut)); z = 1.3 + .1 * u; y0 = G; s = 1.04
    look.mood("sandhya"); look.sun(a=0); cam(c, z, 540, hy(z, top_y(y0, s), 640)); bg(c, "tapo", p_tapo, -30 * u, 0)
    front(c, "bhagirath", 540, y0, s, T, sit=0, arms=("rest", "namaste", ss(q / .6)), mood="sad", shadow=False)
    vig(c)
def stream7(c, T, x, y, a=1.):
    """From the falling point in the lake seven streams run out: three to the left (east), three to the right (west),
    one straight towards us."""
    for k, (dx, dy) in enumerate(((-700, 120), (-640, 300), (-560, 520), (700, 120), (640, 300), (560, 520), (0, 760))):
        g = ss(a * 1.6 - k * .08)
        if g <= 0: continue
        ex, ey = x + dx * g, y + dy * g
        ganga(c, T + k, [(x, y), (x + dx * .3 * g, y + dy * .45 * g), (x + dx * .7 * g, y + dy * .8 * g), (ex, ey)], 40, 110 if k == 6 else 80, 1.)
def s_bindu(c, t, D, tk, T):
    """Mahadev lets Ganga loose into the Bindusara lake: she falls from above into the water and divides into seven
    streams; then the seventh follows King Bhagirath's golden chariot across the plain."""
    cut = D * .42
    if t < cut:
        look.sun(a=0); u = ss(t / cut); z = 1.0 + .06 * u; cam(c, z, 540, 1000); bg(c, "bindu", p_bindu, 0, -20 * u)
        look.water(c, 1150, 1150, (40, 110, 150))
        fall = ss(t / (cut * .35))
        ganga(c, T, [(540, -300), (540, -300 + 500 * fall), (540, -300 + 1000 * fall), (540, -300 + 1500 * fall)], 50, 120, 1.)
        if fall >= 1: stream7(c, T, 540, 1200, (t - cut * .35) / (cut * .65)); spray(c, 540, 1200, T, 16, 260, 1., 945)
        vig(c); return
    q = t - cut; u = ss(q / (D - cut)); z = 1.12; y0 = 1540
    xr = 160 + 520 * u
    cam(c, z, 300 + 380 * u, hy(z, y0 - 860, 520)); bg(c, "maidan", p_maidan, -80 * u, 0)
    ganga(c, T, [(-900 + 500 * u, 1300), (-500 + 500 * u, 1360), (-200 + 520 * u, 1440), (xr - 260, 1500)], 140, 90, 1.)
    rider = lambda cc: stand(cc, "bhagirath", "namaste" if q > .6 else "stand", xr - 40, T, .9, 1, y0 - 190, weapon=False, mood="happy", head=-4 + 4 * sin(T * 1.6), shadow=False)
    rath(c, xr, y0, 1.15, T, 1, rgb=(236, 200, 110), flag=(255, 140, 30), rider=rider)
    look.particles(c, "dust", T, 14, (int(xr) - 400, 1400, int(xr), 1560), 946, .6); vig(c)
def s_mukti(c, t, D, tk, T):
    """Deep under the earth: Ganga flows in over the grey ash heaps; small golden lights rise from them towards the sky;
    Bhagirath, palms joined, watches with joy."""
    look.mood("raat"); look.sun(a=0); u = ss(t / D); z = 1.12 + .08 * u; y0 = G + 40
    cam(c, z, 560, hy(z, y0 - 760, 580)); bg(c, "paatal", p_paatal, -20 * u, 0)
    a = ss(t / (D * .4))
    ganga(c, T, [(1300, 900), (1100, 1250), (900, 1430), (1100 - 1000 * a, y0 + 30)], 60, 180, 1.)
    heaps(c, y0 + 10, (420, 700), .9 * (1 - .6 * ss((t - D * .35) / (D * .4))))
    rise = ss((t - D * .4) / (D * .5))
    if rise > 0:
        r = random.Random(947)
        for i in range(14):
            x = r.choice((420, 700)) + r.uniform(-120, 120); ph = r.uniform(0, 1); yy = y0 - 60 - ((T * .25 + ph) % 1) * 1100
            c.drawCircle(x, yy, 12, fill((255, 236, 170), .9 * rise))
        look.light(c, 560, y0 - 300, (255, 220, 150), 520, .6 * rise)
    stand(c, "bhagirath", "namaste", 250, T, 1.02, 1, y0 + 70, weapon=False, mood="happy" if rise > .2 else "sad", head=-14 * rise + 3 * sin(T * 1.3))
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 44): Brahma appears on his lotus above the shore of Ganga and speaks to Bhagirath, who bows."""
    look.sun(a=0); u = ss(t / D); z = 1.16 + .06 * u; y0 = G + 40
    cam(c, z, 600, hy(z, y0 - 800, 520)); bg(c, "bindu", p_bindu, 0, 0)
    look.water(c, 1150, 1150, (40, 110, 150))
    a = ss(t / 1.)
    glow(c, 780, y0 - 620 - 200 * (1 - a), 380, (255, 236, 200), .4 * a)
    lotus(c, 780, y0 - 260 - 200 * (1 - a), 210)
    front(c, "brahma", 780, y0 - 300 - 200 * (1 - a), .86, T, sit=0, arms=("rest", "abhay", ss((t - .6) / .5)), mood="happy", shadow=False)
    stand(c, "bhagirath", "namaste", 280, T, 1.0, 1, y0 + 60, weapon=False, mood="happy", head=-10 + 3 * sin(T * 1.2), lean=6, shadow=False)
    vig(c)

N = (S, "+2%", "+0Hz"); SHV = (M, "-4%", "-9Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+0%", "+4Hz"), "गंगा बरसों शिव की जटाओं में क़ैद क्यों रहीं?", "*Ganga* barson Shiv ki *jataon* mein kaid kyon rahin?", pad=.1),
 L("tap", "N", (S, "+8%", "+2Hz"), "भगीरथ एक अंगूठे पर खड़े होकर, साल भर शिव को पूजते रहे।", "*Bhagirath* ek *angoothe* par khade hokar, saal bhar Shiv ko poojte rahe.", pad=.1),
 L("var", "SH", SHV, "भगीरथ, मैं प्रसन्न हूँ! गंगा को मैं अपने सिर पर लूँगा।", "Bhagirath, main *prasann* hoon! Ganga ko main apne *sir* par loonga.", pad=.12),
 L("gire", "N", (S, "+12%", "+4Hz"), "तब गंगा महानदी बनकर, पूरे वेग से शिव के सिर पर गिरीं!", "Tab *Ganga* mahanadi bankar, poore *veg* se Shiv ke sir par girin!", pad=.1),
 L("soch", "N", (S, "-6%", "-2Hz"), "पर गंगा ने सोचा, अपने वेग से मैं महादेव को पाताल ले जाऊँगी!", "Par Ganga ne socha, apne veg se main *Mahadev* ko *paatal* le jaaungi!", pad=.12, pre=.4),
 L("jata", "N", (S, "-2%", "-6Hz"), "महादेव ने मन पढ़ लिया, और क्रोध में गंगा को जटाओं में ही रोक लिया!", "Mahadev ne man padh liya, aur *krodh* mein Ganga ko *jataon* mein hi rok liya!", pad=.15, pre=.3),
 L("bhatak", "N", (S, "-8%", "+0Hz"), "अनगिनत बरस गंगा जटाओं में घूमती रहीं। भगीरथ ने फिर तप किया।", "*Anginat baras* Ganga jataon mein ghoomti rahin. Bhagirath ne *phir tap* kiya.", pad=.1),
 L("bindu", "N", (S, "+12%", "+4Hz"), "तब शिव ने गंगा को बिंदुसर में छोड़ा, और एक धारा भगीरथ के रथ के पीछे चली!", "Tab Shiv ne Ganga ko *Bindusar* mein chhoda, aur ek dhaara Bhagirath ke *rath* ke peechhe chali!", pad=.1),
 L("mukti", "N", (S, "-6%", "+2Hz"), "पाताल में राख छूते ही, सगर के साठ हज़ार पुत्र स्वर्ग चले गए!", "Paatal mein *raakh* chhoote hi, Sagar ke saath hazaar putra *swarg* chale gaye!", pad=.2),
 L("agle", "N", (S, "+4%", "+4Hz"), "अगले भाग में: गंगा का नया नाम... भागीरथी!", "Agle bhaag mein: Ganga ka naya naam... *Bhagirathi*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, tap=1, var=1, gire=2, soch=2, jata=2, bhatak=0, bindu=2, mukti=1, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 262, 330, 392, 440]; r = random.Random(94)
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
    roar = lambda t, d, g: au.add(f, t, au.band(au.noise(d), 120, 2200) * np.minimum(1, np.arange(int(d * SR)) / SR / .4), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n in ("hook", "soch"): roar(s, D, .2)
        if n == "hook": au.add(f, s + .05, boom(1.0), .2)
        if n == "var": au.add(f, s + .2, au.bell(392, 3.0), .12)
        if n == "gire": roar(s, D, .22); au.add(f, s + D * .45, boom(1.2), .3)
        if n == "jata": au.add(f, s + .6, boom(1.0), .22); roar(s, D * .6, .12)
        if n == "bindu": au.add(f, s + D * .15, boom(.8), .18); roar(s, D, .1)
        if n == "mukti": au.add(f, s + D * .4, au.bell(523, 3.0), .12); au.add(f, s + D * .6, au.bell(659, 3.0), .1)
        if n == "agle": au.add(f, s + .2, au.bell(440, 3.0), .12)
if __name__ == "__main__": run("bhaag094", LINES, SH, ("RAMAYAN  |  BHAAG 94", "GANGA AVTARAN"), mus, fx)
