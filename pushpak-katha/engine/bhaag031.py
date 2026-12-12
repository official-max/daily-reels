"""Ramayan bhaag 31 (Uttar kaand, sarg 23f, first half): Ravan and the Mahapurush. Some days after Brahma's boon Ravan
and his counsellors reach the shore of the western ocean. On an island sits alone a being shining like fire. Ravan,
gnashing his teeth, roars: enter into combat with me, and hurls darts and spears. The being is unmoved, like a lion
before a wolf, like Sumeru before a serpent: "O vicious-minded night-ranger, I shall soon rid you of your desire for
combat." In his body dwell the worlds: Brahma in his heart, the oceans in his belly, the mountains his bones, the sun
and moon his eyes. Playfully he strikes Ravan with hands like lightning; Ravan falls, and the being enters the earth.
Ravan asks Prahasta, Shuka, Sarana where he went; they say: into this cave. Ravan enters fearless and sees three crores
of dancing beings shining like fire, all like the Mahapurush. (The second half, from the couch on, is bhaag 32.)
Script: scripts/031.md. Ravan, Prahasta from cast/ramayan.json; Mahapurush is a new design in the cast file (he comes
back in bhaag 32); the counsellors and the dancers are one-time figures. 60 fps.
    python engine/bhaag031.py preview   -> out/preview_bhaag031.jpg
    python engine/bhaag031.py           -> out/sample_bhaag031.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, thump, boom, clang, GY
import factory as fa
from bhaag001 import petals, shadow_of
from front import front
from bhaag003 import pushpak
from bhaag006 import wgrad, cloudbank
import bhaag024                       # registers the whole cast file (and ravanbow)
from bhaag023 import deck, flash, spear
from bhaag024 import fade, fy
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Prahasta", "Mahapurush"): rig.CAST[n.lower()] = fa.make(BY[n])
MANTRI = []
for i in range(2):
    k = f"mantri31_{i}"; sp = fa.auto("rakshas", 3111 + i, CASTF, k); sp.update(weapon="none"); rig.CAST[k] = fa.make(sp); MANTRI.append(k)
MP = "mahapurush"

def bl(a, b, u):
    """Pose values between pose a and pose b (u 0..1), without x."""
    return {q: POSE[a][q] + (POSE[b][q] - POSE[a][q]) * u for q in BASE if q != "x"}

# ---------------- places, painted once (all new: the western ocean from the sky, the island, the cosmos, the cave
# mouth, the dancing hall inside, the deep chamber of the teaser)
def waves(c, r, y0, y1, rgb, n=40, a=.5):
    for i in range(n):
        x, y = r.uniform(-300, W + 300), r.uniform(y0, y1); w = 30 + 60 * (y - y0) / max(1, y1 - y0)
        c.drawPath(smooth([(x - w, y + 6), (x, y - 6), (x + w, y + 6)], False), line(rgb, 4, a))
def p_saagar(c):
    """The western ocean seen from the sky in the afternoon: gold-blue sky, wide turquoise sea, a far island."""
    r = random.Random(3101); wgrad(c, [(0, (60, 120, 200)), (.45, (250, 210, 150)), (.52, (255, 190, 120)), (.53, (40, 140, 170)), (1, (10, 70, 110))], -320, H + 320)
    cloudbank(c, r, 6, 300, 700, (255, 240, 225), .45)
    c.drawPath(smooth([(700, 1020), (790, 985), (900, 990), (980, 1020)]), fill((80, 90, 70)))
    waves(c, r, 1040, H + 300, (200, 240, 250), 60, .45)
def p_dweep(c):
    """The island: a golden evening sky, the sea at the horizon, rocks and sand in front."""
    r = random.Random(3102); wgrad(c, [(0, (120, 60, 110)), (.35, (240, 140, 90)), (.5, (255, 214, 140)), (.53, (50, 110, 140)), (1, (30, 70, 100))], -320, H + 320)
    waves(c, r, 1040, 1300, (255, 220, 180), 30, .4)
    c.drawPath(smooth([(-320, 1330), (200, 1290), (600, 1300), (900, 1280), (W + 320, 1310), (W + 320, H + 320), (-320, H + 320)]), fill((196, 160, 110)))
    for i in range(7):
        x = r.uniform(-200, W + 200); c.drawPath(smooth([(x - 120, 1330), (x - 70, 1240), (x + 20, 1220), (x + 110, 1330)]), fill((110, 90, 80)))
    c.drawRect(R(-320, 1500, W + 320, H + 320), fill((176, 140, 96)))
def p_brahmaand(c):
    """The cosmos in the Mahapurush: deep indigo, many stars, a milky band."""
    r = random.Random(3103); wgrad(c, [(0, (10, 6, 40)), (.5, (50, 20, 90)), (1, (16, 10, 50))], -320, H + 320)
    for i in range(200): c.drawCircle(r.uniform(-300, W + 300), r.uniform(-300, H + 300), r.uniform(1.5, 4), fill((255, 250, 235), r.uniform(.3, .9)))
    c.drawPath(smooth([(-320, 400), (W + 320, 1400), (W + 320, 1600), (-320, 600)]), fill((190, 160, 255), .12))
def p_gufa(c):
    """The cave mouth on the island: dark rocks, a black opening with a warm glow deep inside, sunset sky."""
    r = random.Random(3104); wgrad(c, [(0, (90, 50, 100)), (.4, (230, 130, 90)), (.55, (250, 190, 130)), (1, (120, 90, 80))], -320, H + 320)
    c.drawPath(smooth([(-320, 1400), (-200, 700), (100, 420), (540, 330), (980, 420), (W + 250, 700), (W + 320, 1400)]), fill((86, 70, 70)))
    for i in range(14): x, y = r.uniform(-200, W + 200), r.uniform(450, 1300); c.drawPath(smooth([(x - 60, y), (x, y - 40), (x + 70, y)], False), line((60, 46, 50), 8))
    c.drawPath(smooth([(240, 1420), (260, 900), (540, 700), (820, 900), (840, 1420)]), fill((24, 14, 20)))
    glow(c, 540, 1100, 260, (255, 150, 60), .35)
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((130, 110, 96)))
def p_andar(c):
    """Inside the cave: a vast hall of dark red rock, lit by fire from below, a smooth floor."""
    r = random.Random(3105); wgrad(c, [(0, (20, 8, 16)), (.5, (90, 30, 30)), (.75, (160, 70, 40)), (1, (60, 30, 30))], -320, H + 320)
    for i in range(12):
        x = -200 + i * 130 + r.uniform(-30, 30); c.drawPath(poly([(x - 40, -320), (x + 40, -320), (x + r.uniform(-10, 10), r.uniform(160, 420))]), fill((40, 16, 22)))
    c.drawRect(R(-320, 1150, W + 320, H + 320), fill((110, 60, 46)))
    for i in range(8): y = 1170 + i * 45; c.drawLine(-320, y, W + 320, y, line((140, 80, 56), 3, .4))
def p_kaksh(c):
    """The deep chamber of the teaser: cool blue-violet rock, a soft light."""
    r = random.Random(3106); wgrad(c, [(0, (14, 10, 40)), (.6, (60, 40, 100)), (1, (30, 20, 60))], -320, H + 320)
    for i in range(10):
        x = -200 + i * 150 + r.uniform(-30, 30); c.drawPath(poly([(x - 50, -320), (x + 50, -320), (x, r.uniform(200, 460))]), fill((26, 18, 50)))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((70, 56, 100)))

# ---------------- things
def agni(c, x, y, rr, T, a=1.):
    """The ring of fire around the Mahapurush (drawn BEHIND him): one soft glow and flame tongues on a circle."""
    if a <= 0.01: return
    glow(c, x, y, rr * 1.35, (255, 170, 60), .55 * a)
    for i in range(18):
        q = i / 18 * 2 * pi; L_ = rr * (.18 + .1 * sin(T * 7 + i * 2.3))
        bx, by = x + cos(q) * rr, y + sin(q) * rr * 1.1
        tx, ty = x + cos(q) * (rr + L_), y + sin(q) * (rr + L_) * 1.1
        nx, ny = -sin(q) * 30, cos(q) * 30
        c.drawPath(smooth([(bx - nx, by - ny), (tx, ty), (bx + nx, by + ny)]), fill((255, 120 + 60 * (i % 2), 40), .8 * a))
def sun(c, x, y, rr):
    c.drawCircle(x, y, rr, fill((255, 190, 60))); c.drawCircle(x, y, rr * .75, fill((255, 230, 120)))
    for i in range(12): q = i / 12 * 2 * pi; c.drawLine(x + cos(q) * rr * 1.1, y + sin(q) * rr * 1.1, x + cos(q) * rr * 1.45, y + sin(q) * rr * 1.45, line((255, 200, 80), 8))
def moon(c, x, y, rr):
    c.drawCircle(x, y, rr, fill((236, 240, 252)))
    for a, b, q in ((-.3, -.2, .22), (.35, .25, .16), (.1, -.45, .12)): c.drawCircle(x + a * rr, y + b * rr, q * rr, fill((205, 212, 232)))
def peak(c, x, y, k, rgb=(150, 150, 170)):
    c.drawPath(poly([(x - 140 * k, y), (x - 40 * k, y - 190 * k), (x, y - 150 * k), (x + 50 * k, y - 230 * k), (x + 150 * k, y)]), fill(rgb))
    c.drawPath(poly([(x + 20 * k, y - 190 * k), (x + 50 * k, y - 230 * k), (x + 80 * k, y - 185 * k)]), fill((250, 250, 255)))
def dust(c, x, y, t, n=14, w=300, seed=1):
    r = random.Random(seed)
    for i in range(n): q = r.uniform(-1, 1); u = min(1., t * 1.4); c.drawCircle(x + q * w * u, y - r.uniform(0, 80) * u, (20 + 30 * r.random()) * (1 - .4 * u), fill((210, 180, 140), .7 * (1 - u)))
def kirne(c, T, n, seed, x0, x1, y0, y1, a=1.):
    """Gold sparks rising (fire-light)."""
    r = random.Random(seed)
    for i in range(n):
        ph = r.random(); x = r.uniform(x0, x1) + 20 * sin(T * 2 + i); y = y1 - (y1 - y0) * ((T * .3 + ph) % 1)
        c.drawCircle(x, y, r.uniform(3, 7), fill((255, 210, 110), .8 * a))
def mp(c, n, x, T, s, d, y, **k):
    stand(c, MP, n, x, T, s, d, y, weapon=False, mood=k.pop("mood", "n"), **k)
def ravan_fall(c, x, T, s, u, y=GY):
    """Ravan from hit (u 0) to lying (u 1)."""
    stand(c, "ravan", "stand", x, T, s, 1, y, weapon=False, mood="angry" if u < .5 else "sad", **bl("hit", "down", u))
def couch(c, x, y, k):
    c.drawRoundRect(R(x - 330 * k, y - 90 * k, x + 330 * k, y), 30 * k, 30 * k, fill((250, 250, 255)))
    c.drawRoundRect(R(x - 340 * k, y - 120 * k, x - 260 * k, y), 20 * k, 20 * k, fill((236, 236, 248)))
    for dx in (-300, 290): c.drawRect(R(x + dx * k, y, x + (dx + 22) * k, y + 70 * k), fill((200, 170, 90)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    e = 3.4; sx, sy = punchcam(t, [(e, .8)], amp=14); c.translate(sx, sy)
    u = ss((t - e) / (D - e)); z = 1.0 + .06 * u; cam(c, z, 600 + 30 * u, fy(z, GY + 40) - 70); bg(c, "dweep", p_dweep, -30 * u)
    agni(c, 880, GY - 330, 300, T)
    k = ss((t - e + .4) / .4); bk = t > e + 1.6
    mp(c, "stand" if bk else ("strike" if k > .5 else ("wind" if t > e - 1 else "stand")), 880, T, 1.0, -1, GY + 40, mood="n")
    if t < e: stand(c, "ravan", "roar" if (t % 1.1) < .55 else "point", 360 + 140 * ss((t - e + .7) / .6), T, .9, 1, GY + 40, weapon=True, mood="angry", head=-8)
    else: ravan_fall(c, 520 - 20 * ss((t - e) / .8), T, .9, ss((t - e) / .7), GY + 40)
    if t > e: dust(c, 500, GY + 40, t - e, seed=3121)
    flash(c, t, e, .35, (255, 240, 200)); vig(c)
def s_udaan(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .06 * u; cam(c, z, 540, 960); bg(c, "saagar", p_saagar, -60 * u)
    for i in range(5):
        x = (T * 140 + i * 300) % 1600 - 300; y = 1300 + i * 90
        c.drawPath(smooth([(x - 70, y + 10), (x, y - 12), (x + 70, y + 10)], False), line((230, 250, 255), 5, .6))
    deck(c, 260 + 280 * ss(t / D), 1560 - 120 * ss(t / D), .8, T, "point", 0, 1, mood="angry", head=-6)
    vig(c)
def s_dweep(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .3 * u; cam(c, z, 540, fy(z, GY + 20) - 200 * (1 - u) - 120); bg(c, "dweep", p_dweep, 20 * u)
    agni(c, 540, GY - 300, 330, T, ss(t / .6))
    c.drawPath(smooth([(330, GY + 30), (360, GY - 140), (540, GY - 175), (720, GY - 140), (750, GY + 30)]), fill((110, 90, 80)))
    front(c, MP, 540, GY + 20, 1.0, T, sit=1, arms="knees", shadow=False)
    kirne(c, T, 16, 3122, 200, 880, 500, 1350); vig(c)
def s_lalkaar(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.3, .5)], amp=8); c.translate(sx, sy)
    u = ss(t / D); z = 1.25 + .05 * u; cam(c, z, 560, fy(z, GY + 40) - 120); bg(c, "dweep", p_dweep, -20 * u)
    stand(c, "ravan", "roar" if (t % 1.4) < .7 else "point", 620, T, 1.08, 1, GY + 40, weapon=True, mood="angry", talk=tk.get("RV", 0), head=-8)
    vig(c)
def s_shastra(c, t, D, tk, T):
    u = ss(t / D); z = .98 + .04 * u; cam(c, z, 560, fy(z, GY + 40) - 140); bg(c, "dweep", p_dweep, 30 * u)
    agni(c, 880, GY - 300, 260, T)
    mp(c, "stand", 880, T, .88, -1, GY + 40)
    stand(c, "ravan", "strike" if (t % .7) < .35 else "wind", 270, T, .85, 1, GY + 40, weapon=True, mood="angry")
    r = random.Random(3123)
    for i in range(7):
        ph = r.random(); w = (t * 1.3 + ph) % 1; y0 = 900 + r.uniform(-80, 80)
        if w < .7: spear(c, 420 + (730 - 420) * w / .7, y0 + 60 * w, 8)
        else: f = (w - .7) / .3; spear(c, 730 - 60 * f, y0 + 40 + 400 * f * f, 80 + 200 * f, 200, 1 - f)
    vig(c)
def s_atal(c, t, D, tk, T):
    u = ss(t / D); z = 1.4 + .08 * u; cam(c, z, 560, fy(z, GY + 40) - 170); bg(c, "dweep", p_dweep, -30 * u)
    agni(c, 560, GY - 330, 300, T)
    mp(c, "stand", 560, T, 1.05, -1, GY + 40, head=-4 + 3 * sin(T))
    r = random.Random(3124)
    for i in range(4):
        w = (t * .8 + r.random()) % 1; x = r.uniform(250, 900); spear(c, x, 500 + 900 * w, 95 + r.uniform(-20, 20), 200, 1 - w)
    vig(c)
def s_vachan(c, t, D, tk, T):
    u = ss(t / D); z = 1.55 + .05 * u; cam(c, z, 600, fy(z, GY + 40) - 160); bg(c, "dweep", p_dweep, 20 * u)
    agni(c, 640, GY - 330, 290, T)
    mp(c, "talk", 640, T, 1.05, -1, GY + 40, talk=tk.get("MP", 0), a1u=60 + 20 * sin(T * 1.8), a1f=120)
    vig(c)
def s_brahmaand(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .08 * u; cam(c, z, 540, 960); bg(c, "brahmaand", p_brahmaand, -40 * u)
    agni(c, 540, 860, 360, T)
    a = lambda d: ss((t - d) / .6)
    fade(c, a(2.2), lambda: (sun(c, 170, 520 + 10 * sin(T), 80), moon(c, 910, 520 + 10 * sin(T + 1), 76)))
    fade(c, a(.4), lambda: (peak(c, 140, 1500, 1.1), peak(c, 940, 1500, 1.0, (140, 140, 176))))
    front(c, MP, 540, 1500, 1.15, T, sit=0, arms="abhay", shadow=False)
    def sea():
        r = random.Random(3125)
        for i in range(14): x = (T * 80 + i * 120) % 1400 - 200; y = 1560 + (i % 4) * 60; c.drawPath(smooth([(x - 60, y + 8), (x, y - 10), (x + 60, y + 8)], False), line((140, 200, 255), 6, .8))
    fade(c, a(1.3), sea)
    vig(c)
def s_vaar(c, t, D, tk, T):
    e = 2.4; sx, sy = punchcam(t, [(e, .9)], amp=16); c.translate(sx, sy)
    u = ss((t - e) / (D - e)); z = 1.0 + .06 * u; cam(c, z, 600 + 30 * u, fy(z, GY + 40) - 70); bg(c, "dweep", p_dweep, 30 * u)
    agni(c, 880, GY - 330, 290, T)
    k = ss((t - e + .4) / .35)
    mp(c, "stand" if t > e + 1.6 else ("strike" if k > .5 else ("wind" if t > e - 1.2 else "stand")), 880, T, 1.0, -1, GY + 40)
    if t < e: stand(c, "ravan", "strike" if (t % .8) < .4 else "guard", 360 + 140 * ss((t - e + .7) / .6), T, .9, 1, GY + 40, weapon=True, mood="angry")
    else: ravan_fall(c, 520 - 20 * ss((t - e) / .8), T, .9, ss((t - e) / .6), GY + 40)
    if t > e: dust(c, 500, GY + 40, t - e, seed=3126)
    flash(c, t, e, .5, (255, 250, 220)); vig(c)
def s_lop(c, t, D, tk, T):
    u = ss(t / D); z = 1.15 + .05 * u; cam(c, z, 560, fy(z, GY + 40) - 160); bg(c, "dweep", p_dweep, -20 * u)
    g = ss((t - .3) / (D * .7)); y = GY + 40
    c.save(); c.clipRect(R(-400, -400, W + 400, y)); agni(c, 760, y - 330 + 700 * g, 290, T, 1 - g)
    mp(c, "namaste", 760, T, 1.0, -1, y + 700 * g, shadow=False); c.restore()
    dust(c, 760, y, (t * 1.3) % 1, 16, 260, 3127)
    stand(c, "ravan", "stand", 300, T, .95, 1, y, weapon=False, mood="sad", **bl("down", "crouch", ss((t - D * .6) / .6)))
    vig(c)
def s_kahan(c, t, D, tk, T):
    u = ss(t / D); z = 1.25 + .05 * u; cam(c, z, 560, fy(z, GY + 40) - 120); bg(c, "dweep", p_dweep, 20 * u)
    stand(c, "ravan", "talk" if (t % 1.2) < .7 else "point", 620, T, 1.08, 1, GY + 40, weapon=False, mood="angry", talk=tk.get("RV", 0), head=4 * sin(T * 2))
    kirne(c, T, 8, 3128, 100, 980, 400, 1300, .6); vig(c)
def s_gufa(c, t, D, tk, T):
    u = ss(t / D); z = 1.35 + .05 * u; cam(c, z, 560, fy(z, GY + 40) - 160); bg(c, "gufa", p_gufa, -20 * u)
    stand(c, MANTRI[0], "stand", 840, T + 1, .7, -1, GY - 20, weapon=False, mood="sad")
    stand(c, "prahasta", "point" if t > .6 else "namaste", 540, T, 1.05, -1, GY + 40, weapon=False, mood="n", talk=tk.get("PR", 0), a1u=88, a1f=95)
    vig(c)
def s_naach(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .08 * u; cam(c, z, 540, 1000); bg(c, "andar", p_andar, -40 * u)
    glow(c, 640, 900, 520, (255, 170, 70), .5)
    PO = ("hero", "leap", "point", "namaste", "talk")
    for row, (y, s, n) in enumerate(((1130, .3, 7), (1230, .38, 5))):
        for i in range(n):
            x = 300 + (i + .5) * (780 / n) + 20 * sin(T * 3 + i); ph = T * 1.6 + i * .9 + row
            a, b = PO[int(ph) % 5], PO[(int(ph) + 1) % 5]
            stand(c, MP, "stand", x, T + i, s, 1 if int(ph * .5 + i) % 2 else -1, y - 40 * abs(sin(ph * pi)), weapon=False, mood="happy", shadow=False, **bl(a, b, ss(ph % 1)))
    k = ss(t / 1.2)
    stand(c, "ravan", "guard", 180 + 60 * k, T, .95, 1, GY + 60, weapon=True, mood="n", head=-4)
    kirne(c, T, 18, 3129, 280, 1080, 600, 1300); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .1 * u; cam(c, z, 560, 1080); bg(c, "kaksh", p_kaksh, -30 * u)
    agni(c, 720, 1080, 300, T, ss((t - .2) / .8))
    couch(c, 720, 1180, .85)
    fade(c, ss((t - .3) / .8), lambda: stand(c, MP, "down", 720, T, .8, 1, 1100, weapon=False, shadow=False))
    stand(c, "ravan", "guard", 170 + 50 * ss(t / 2), T, .72, 1, GY + 80, weapon=True, mood="n")
    petals(c, T, 10, 3130); vig(c)

N, RV, PR, MPV = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "+0%", "-28Hz"), (M, "-6%", "-4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "जिसे रावण ने युद्ध के लिए ललकारा, उसने खेल-खेल में एक वार किया, और रावण धरती पर गिर पड़ा!", "Jise Ravan ne *yuddh* ke liye lalkaara, usne khel-khel mein *ek vaar* kiya, aur Ravan dharti par gir pada!", pad=.2),
 L("udaan", "N", N, "ब्रह्मा जी से मंत्र पाकर, कुछ दिन बाद रावण मंत्रियों के साथ पश्चिमी समुद्र के तट पर पहुँचा।", "Brahma ji se mantra paakar, kuch din baad Ravan mantriyon ke saath *pashchimi samudra* ke tat par pahuncha.", pad=.2),
 L("dweep", "N", N, "वहाँ एक द्वीप पर, अग्नि जैसा तेजस्वी एक महापुरुष अकेला बैठा था।", "Wahan ek *dweep* par, agni jaisa *tejasvi* ek Mahapurush akela baitha tha.", pad=.2),
 L("lalkaar", "RV", RV, "ऐ तेजस्वी! उठ, और मुझसे युद्ध कर!", "Ae tejasvi! Uth, aur mujhse *yuddh kar!*", pad=.2),
 L("shastra", "N", N, "दाँत पीसकर रावण गरजा, और उसने भाले और शस्त्र बरसाए।", "Daant peeskar Ravan *garja*, aur usne bhaale aur *shastra* barsaaye.", pad=.2),
 L("atal", "N", N, "पर महापुरुष अटल रहे, जैसे भेड़िये के सामने सिंह, या साँप के सामने सुमेरु पर्वत।", "Par Mahapurush *atal* rahe, jaise bhediye ke saamne *singh*, ya saanp ke saamne Sumeru parvat.", pad=.2),
 L("vachan", "MP", MPV, "दुष्ट निशाचर, मैं जल्द ही तुम्हारी युद्ध की इच्छा मिटा दूँगा।", "Dusht nishachar, main jald hi tumhari *yuddh ki ichha* mita doonga.", pad=.2),
 L("brahmaand", "N", N, "उनके शरीर में सारा ब्रह्मांड बसा था: पर्वत उनकी हड्डियाँ, पेट में सागर, और सूर्य-चंद्र उनकी आँखें।", "Unke sharir mein saara *brahmaand* basa tha: parvat unki haddiyan, pet mein saagar, aur *surya-chandra* unki aankhein.", pad=.2),
 L("vaar", "N", N, "फिर बिजली जैसे हाथ से उन्होंने खेल-खेल में एक वार किया, और रावण तुरंत धरती पर गिर पड़ा!", "Phir *bijli* jaise haath se unhone khel-khel mein ek vaar kiya, aur Ravan turant *dharti par* gir pada!", pad=.2),
 L("lop", "N", N, "और पल भर में वह महापुरुष धरती में समा गए।", "Aur pal bhar mein woh Mahapurush *dharti mein sama* gaye.", pad=.2),
 L("kahan", "RV", RV, "प्रहस्त, शुक, सारण! वह कहाँ गया?", "Prahast, Shuk, Saaran! Woh *kahan* gaya?", pad=.2),
 L("gufa", "PR", PR, "महाराज, देवों और दानवों का घमंड तोड़ने वाले वे, इस गुफ़ा में गए हैं।", "Maharaj, devon aur daanavon ka *ghamand* todne waale woh, is *gufa* mein gaye hain.", pad=.2),
 L("naach", "N", N, "रावण निडर होकर गुफ़ा में घुसा। वहाँ अग्नि जैसे चमकते तीन करोड़ जीव नाच रहे थे, सब उसी महापुरुष जैसे!", "Ravan *nidar* hokar gufa mein ghusa. Wahan agni jaise chamakte *teen karod* jeev naach rahe the, sab usi Mahapurush jaise!", pad=.3),
 L("end", "N", N, "अगले भाग में: अग्नि से घिरे वह महापुरुष कौन थे? अगस्त्य मुनि खोलेंगे रहस्य!", "Agle bhaag mein: agni se ghire woh Mahapurush *kaun* the? Agastya muni kholenge *rahasya!*", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, udaan=1, dweep=1, lalkaar=3, shastra=3, atal=2, vachan=1, brahmaand=0, vaar=3, lop=1, kahan=2, gufa=1, naach=2, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((49, .2), (73.5, .14), (98, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .13 * q + f))
    sc = [247, 277, 330, 370, 415, 494]; r = random.Random(31)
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
        if n == "hook": wh(s + .6, .3, .3); au.add(f, s + .9, boom(1.0), .45)
        if n == "udaan": wh(s + .2, .25, 1.2)
        if n == "dweep": au.add(f, s + .3, au.bell(523, 2.5), .25)
        if n == "lalkaar": au.add(f, s + .3, boom(.8), .3)
        if n == "shastra": [wh(s + .3 + i * .5, .2, .25) for i in range(int(D / .5))]; [au.add(f, s + .8 + i * .7, clang(), .15) for i in range(int(D / .8))]
        if n == "brahmaand": chime(s + .4, .2); chime(s + 2.2, .18)
        if n == "vaar": wh(s + .7, .3, .3); au.add(f, s + 1.0, boom(1.2), .5)
        if n == "lop": au.add(f, s + .3, au.sweep(900, 200, 1.6, 3), .3)
        if n == "naach": chime(s + .3, .2)
        if n == "end": wh(s + .2, .3, 1.5); au.add(f, s + 1.0, au.bell(392, 3.0), .3)
if __name__ == "__main__": run("bhaag031", LINES, SH, ("RAMAYAN  |  BHAAG 31", "RAVAN AUR MAHAPURUSH"), mus, fx)
