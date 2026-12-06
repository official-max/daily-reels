"""Ramayan bhaag 19 (Uttar kaand, sarg 17): the story of Vedavati. Ranging the earth, Ravana comes to the Himalayan
forest and sees a radiant young ascetic in black antelope skin and matted locks. He asks why she does penance and whose
daughter she is. After offering hospitality she answers: her father, the brahmarishi Kushadhwaja, son of Brihaspati,
chose Vishnu as her husband and refused all others; Shumbhu, king of the Daityas, slew him at night while he slept, and
her mother entered the fire. She does penance to win Narayana, knows who Ravana is and tells him to go. Ravana scorns
Vishnu and asks her to become his consort; she cries "shame" (who but you would not honour Vishnu?). He seizes her
hair; she cuts it off with her hand turned into a sword, kindles a fire, vows to be reborn for his destruction and
enters the fire; flowers rain. Agastya to Rama: she is Janaka's daughter, your consort, for you are the eternal Vishnu;
she sprang from the earth turned by a plough, like a flame on the altar.
Script: scripts/019.md. Ravan, Sita, Ram, Agastya from cast/ramayan.json; Vedvati is new in the cast file. 60 fps.
    python engine/bhaag019.py preview   -> out/preview_bhaag019.jpg
    python engine/bhaag019.py           -> out/sample_bhaag019.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, aura, vig, stars, moon, clouds, thump, boom, clang, GY, tree
import factory as fa
from bhaag001 import petals, p_sabha, seated
from bhaag003 import pushpak, sparkle
from bhaag005 import fire
from bhaag006 import wgrad, cloudbank
from bhaag001 import shadow_of
from bhaag018 import rockseat
from front import front
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))

# ---------------- cast: everyone from the design file (Vedvati is new there)
CASTF = fa.load()
for sp in CASTF: rig.CAST[sp["name"].lower().replace(" ", "")] = fa.make(sp)
rig.CAST["shambhu"] = fa.make(fa.auto("rakshas", 1901, CASTF, "Shambhu"))

def fy(z, g=GY + 10): return g - 470 / z      # camera centre that keeps the feet just above the captions

# ---------------- places, painted once
def p_agni(c):
    """A clearing in the Himalayan forest at dusk: snow peaks red in the last light, dark deodars (Vedvati's fire)."""
    r = random.Random(1901); wgrad(c, [(0, (40, 30, 80)), (.5, (200, 90, 90)), (1, (250, 170, 110))], -320, H + 320)
    mountains(c, r, 1050, 420, (110, 70, 110), (255, 210, 200))
    for x in (-200, -40, 1000, 1160): tree(c, x, 1300, r.uniform(640, 800), random.Random(x + 19), (30, 70, 60), (50, 30, 30))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1290, W + 320, H + 320), fill((90, 70, 60)))
    for _ in range(30): x, y = r.uniform(-260, W + 260), r.uniform(1330, 1900); c.drawLine(x, y, x + r.uniform(-12, 12), y - r.uniform(30, 60), line((120, 140, 70), 4, .7))
def p_van(c):
    """The Himalayan forest by day: blue sky, snowy range, deodars, a grassy glade with a kusha mat."""
    r = random.Random(1911); wgrad(c, [(0, (60, 120, 200)), (.6, (170, 214, 240)), (1, (226, 240, 236))], -320, H + 320)
    mountains(c, r, 1080, 380, (150, 170, 210), (255, 255, 255))
    cloudbank(c, r, 5, 1040, 1160, (255, 255, 255), .55)
    for x in (-220, -60, 1020, 1200): tree(c, x, 1300, r.uniform(620, 780), random.Random(x + 7), (30, 110, 80), (70, 50, 40))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1290, W + 320, H + 320), fill((120, 160, 80)))
    for _ in range(140): x, y = r.uniform(-260, W + 260), r.uniform(1300, 1950); c.drawLine(x, y, x + r.uniform(-10, 10), y - r.uniform(20, 50), line((80, 130, 60), 4, .8))
def p_raat(c):
    """Night at Kushadhwaja's ashram: moon, a thatched hut with a lamp."""
    r = random.Random(1921); wgrad(c, [(0, (8, 10, 36)), (.6, (30, 40, 90)), (1, (40, 50, 80))], -320, H + 320); stars(c, r, 80, 900)
    moon(c, 820, 420, 90)
    mountains(c, r, 1150, 300, (30, 36, 70), (120, 130, 170))
    shape(c, poly([(240, 1300), (240, 1060), (460, 900), (680, 1060), (680, 1300)]), (110, 80, 60), 6)
    shape(c, poly([(200, 1080), (460, 870), (720, 1080), (680, 1100), (460, 930), (240, 1100)]), (150, 120, 70), 5)
    shape(c, poly([(410, 1300), (410, 1170), (510, 1170), (510, 1300)]), (30, 20, 20), 4)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1290, W + 320, H + 320), fill((30, 40, 50)))
def p_khet(c):
    """A ploughed field at dawn (Mithila): furrows running to a golden horizon."""
    r = random.Random(1931); wgrad(c, [(0, (250, 170, 110)), (.55, (255, 220, 160)), (1, (255, 240, 200))], -320, H + 320)
    glow(c, 540, 1180, 500, (255, 240, 190), .6)
    c.drawRect(skia.Rect.MakeLTRB(-320, 1200, W + 320, H + 320), fill((150, 100, 60)))
    for i in range(-8, 9): c.drawLine(540 + i * 30, 1200, 540 + i * 260, H + 320, line((110, 70, 40), 10, .8))
    for i in range(10): y = 1210 + i * i * 9; c.drawLine(-320, y, W + 320, y, line((180, 130, 80), 3, .4))
def p_yagya(c):
    """Teaser: a royal sacrifice ground, a canopy on pillars, the altar in the middle."""
    r = random.Random(1941); wgrad(c, [(0, (90, 140, 210)), (.6, (240, 210, 170)), (1, (250, 230, 190))], -320, H + 320)
    for x in (130, 950): c.drawRect(skia.Rect.MakeLTRB(x - 24, 640, x + 24, 1300), fill((200, 60, 40))); c.drawRect(skia.Rect.MakeLTRB(x - 24, 640, x + 24, 1300), line(INK, 6))
    shape(c, poly([(40, 660), (540, 470), (1040, 660), (1040, 700), (40, 700)]), (250, 190, 60), 6)
    for i in range(12): x = 70 + i * 82; c.drawPath(smooth([(x, 700), (x + 41, 750), (x + 82, 700)], False), line((230, 60, 50), 14))
    c.drawRect(skia.Rect.MakeLTRB(-320, 1290, W + 320, H + 320), fill((210, 170, 110)))
    for i in range(6): c.drawLine(-320, 1330 + i * 100, W + 320, 1330 + i * 100, line((180, 140, 90), 3, .5))

# ---------------- things
def flash(c, t, at, a=.6, rgb=(255, 240, 220)): c.drawPaint(fill(rgb, a * max(0., 1 - abs(t - at) / .12)))
def fade(c, a, draw):
    c.saveLayerAlpha(None, int(255 * max(0., min(1., a)))); draw(); c.restore()
def mat(c, x, y, w=230):
    """A kusha grass mat on a low flat stone."""
    rockseat(c, x, y, w)
    for i in range(9): c.drawLine(x - w + 30 + i * (2 * w - 60) / 8, y + 4, x - w + 50 + i * (2 * w - 60) / 8, y + 4, line((220, 190, 90), 8))
def ved(c, n, x, T, s=1.15, d=-1, y=GY + 10, mood="n", **k):
    stand(c, "vedvati", n, x, T, s, d, y, weapon=False, mood=mood, **k)
def ravan(c, n, x, T, s=1.0, d=1, y=GY + 20, mood="angry", **k):
    stand(c, "ravan", n, x, T, s, d, y, weapon=False, mood=mood, **k)
def lock(c, x, y, ang, a=1.):
    """A cut lock of matted hair, falling."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(.6, .6)
    q = smooth([(0, 0), (16, 40), (-6, 90), (14, 140), (0, 180)], False); c.drawPath(q, line(INK, 22, a)); c.drawPath(q, line((52, 34, 28), 14, a)); c.restore()
def slash(c, x, y, u):
    """The edge of her hand become a sword: one bright arc."""
    if u <= 0 or u >= 1: return
    a = 1 - u; q = smooth([(x - 120, y - 140), (x + 10, y - 40), (x + 60, y + 120)], False)
    c.drawPath(q, line((255, 250, 220), 30 * a + 4, .5 * a)); c.drawPath(q, line((255, 255, 255), 10, a))
def peacock(c, x, y, k, T, d=1):
    """A peacock with its tail spread (Indra's disguise in the next part)."""
    c.save(); c.translate(x, y); c.scale(k * d, k)
    for i in range(11):
        a = -1.25 + i * .25 + .04 * sin(T * 2 + i); ex, ey = -60 + sin(a) * 230 - 60, -120 - cos(a) * 230
        c.drawLine(-60, -100, ex, ey, line((40, 120, 80), 12)); shape(c, oval(ex, ey, 30, 36), (30, 150, 110), 4); c.drawCircle(ex, ey, 15, fill((30, 60, 160))); c.drawCircle(ex, ey, 6, fill((250, 200, 60)))
    shape(c, smooth([(-80, -40), (-40, -130), (30, -120), (50, -40), (0, 0), (-60, 0)]), (30, 80, 200), 6)
    shape(c, smooth([(20, -110), (40, -200), (60, -240), (80, -220), (60, -180), (50, -100)]), (40, 90, 220), 5)
    shape(c, oval(70, -232, 26, 22), (40, 90, 220), 5); c.drawCircle(78, -238, 6, fill(INK)); shape(c, poly([(92, -236), (118, -228), (92, -222)]), (230, 180, 80), 3)
    for i in range(3): c.drawLine(64, -252, 56 + i * 10, -286, line(INK, 3)); c.drawCircle(56 + i * 10, -288, 6, fill((40, 90, 220)))
    for f in (-30, 10): c.drawLine(f, -10, f, 40, line((200, 140, 60), 6))
    c.restore()
def swan(c, x, y, k, T, d=-1):
    c.save(); c.translate(x, y + 6 * sin(T * 2)); c.scale(k * d, k)
    shape(c, smooth([(-110, -40), (-60, -100), (40, -90), (90, -50), (60, 0), (-80, 0)]), (250, 250, 250), 6)
    c.drawPath(smooth([(70, -70), (110, -150), (80, -220), (110, -250)], False), line(INK, 34)); c.drawPath(smooth([(70, -70), (110, -150), (80, -220), (110, -250)], False), line((250, 250, 250), 24))
    shape(c, oval(118, -252, 26, 20), (250, 250, 250), 5); c.drawCircle(124, -258, 5, fill(INK)); shape(c, poly([(140, -258), (176, -246), (140, -238)]), (250, 140, 40), 3)
    c.restore()
def crow(c, x, y, k, T):
    c.save(); c.translate(x, y); c.scale(k, k); w = 50 * sin(T * 12)
    for s_ in (-1, 1): shape(c, poly([(0, 0), (s_ * 120, -w - 20), (s_ * 60, 10)]), (40, 40, 50), 4)
    shape(c, oval(0, 0, 50, 24), (40, 40, 50), 4); shape(c, oval(50, -10, 22), (40, 40, 50), 4); shape(c, poly([(68, -14), (96, -8), (68, -2)]), (90, 90, 90), 3)
    c.restore()

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    u = ss(t / D); z = 1.28 + .1 * u; cam(c, z, 560, fy(z) - 150); bg(c, "agni", p_agni, -30 * u)
    k = 1.85 + .12 * sin(T * 3) + .3 * ss((t - D * .5) / .4); fire(c, 330, GY - 10, k, T)
    ved(c, "point", 780, T, 1.2, -1, mood="angry", a1u=86 + 6 * sin(T * 3), a1f=92, head=-6)
    embers_(c, T, 30, 340); vig(c)
def embers_(c, T, n, x0, rgb=(255, 180, 80)):
    r = random.Random(77)
    for i in range(n): v = r.uniform(80, 200); q = (T * v / 900 + r.random()) % 1; c.drawCircle(x0 + r.uniform(-160, 160) + 30 * sin(T * 2 + i), GY - 100 - q * 900, r.uniform(3, 7) * (1 - q), fill(rgb, .8 * (1 - q)))
def s_tap(c, t, D, tk, T):
    u = ss(t / D); z = 1.4 + .1 * u; cam(c, z, 560, 980); bg(c, "van", p_van, 30 * u)
    aura(c, 600, 900, T, 360, (255, 240, 190))
    v = ss(t / (D * .5)); pushpak(c, 1180 - 330 * v, 560 + 200 * v, .32, T)
    mat(c, 600, 1120); front(c, "vedvati", 600, 1120 + 150 * 1.0, 1.0, T, sit=1, arms="namaste", shadow=False)
    k = ss((t - D * .45) / 1.2); ravan(c, "stand", -300 + 440 * k, T, .95, 1, mood="n", head=-4)
    vig(c)
def s_ravan1(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .06 * u; cam(c, z, 560, fy(z) - 150); bg(c, "van", p_van, -30 * u)
    ravan(c, "talk", 600, T, 1.0, 1, mood="n", talk=tk.get("RV", 0), a1u=55 + 20 * sin(T * 2), a1f=120, head=-6)
    vig(c)
def s_pita(c, t, D, tk, T):
    u = ss(t / D); z = 1.52 + .06 * u; cam(c, z, 540, fy(z) - 160); bg(c, "van", p_van, 30 * u)
    k = ss((t - D * .5) / .6)
    ved(c, "namaste" if t < .8 else "talk", 560, T, 1.15, -1, talk=tk.get("VV", 0), a1u=50 + 90 * k + 6 * sin(T * 2), a1f=120 + 50 * k, head=8 - 20 * k)
    if k > 0: sparkle(c, T, int(12 * k), 1905, 200, 900, 300, 700)
    vig(c)
def s_shambhu(c, t, D, tk, T):
    u = ss(t / D); cam(c, 1.06 + .08 * u, 540, 1000); bg(c, "raat", p_raat, -20 * u)
    a = 1 - ss((t - D * .75) / .3); glow(c, 460, 1240, 160 * a + 1, (255, 190, 90), .7 * a)
    k = ss(t / (D * .7)); shadow_of(c, lambda: stand(c, "shambhu", "guard", 1180 - 380 * k, T, 1.35, -1, GY + 30, weapon=True, mood="angry", shadow=False), rim=(150, 60, 200))
    vig(c)
def s_narayan(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .08 * u; cam(c, z, 540, fy(z) - 160); bg(c, "van", p_van, -20 * u)
    k = ss((t - D * .62) / .4)
    ved(c, "point" if k > .5 else "talk", 600, T, 1.15, -1, talk=tk.get("VV", 0), mood="angry" if k > .5 else "n", a1u=60 + 30 * k + 6 * sin(T * 2), a1f=120 - 30 * k, head=-4 * k)
    vig(c)
def s_ghamand(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .06 * u; cam(c, z, 560, fy(z) - 110); bg(c, "van", p_van, 30 * u)
    ved(c, "stand", 860, T, 1.05, -1, mood="sad", head=14, a1u=20, a1f=60)
    ravan(c, "hero" if t < D * .5 else "point", 360, T, 1.05, 1, talk=tk.get("RV", 0), a1u=52 + 30 * ss((t - D * .5) / .4), a1f=98, head=-8)
    vig(c)
def s_dhik(c, t, D, tk, T):
    u = ss(t / D); z = 1.55 + .06 * u; sx, sy = punchcam(t, [(.1, 1.2)], amp=14); c.translate(sx, sy); cam(c, z, 540, fy(z) - 160); bg(c, "van", p_van, -30 * u)
    ved(c, "point", 600, T, 1.15, -1, talk=tk.get("VV", 0), mood="angry", a1u=84 + 8 * sin(T * 4), a1f=90, head=-8)
    vig(c)
def s_kesh(c, t, D, tk, T):
    hit = D * .5; q = t - hit; sx, sy = punchcam(t, [(hit, 1.4)], amp=20); c.translate(sx, sy)
    u = ss(t / D); z = 1.22 + .05 * u; cam(c, z, 560, fy(z) - 110); bg(c, "van", p_van, -20 * u)
    if q < 0:
        g = ss(t / (hit * .8)); ravan(c, "point", 300 + 120 * g, T, 1.05, 1, a1u=82 + 30 * g, a1f=96 + 30 * g, head=-6)
        ved(c, "stand", 820, T, 1.08, -1, mood="angry", lean=-6 * g, a1u=20 + 60 * g, a1f=60 + 100 * g)
    else:
        b = ss(q / .4); ravan(c, "hit" if q < .5 else "guard", 420 - 120 * b, T, 1.05, 1, mood="angry")
        ved(c, "point", 820, T, 1.08, -1, mood="angry", a1u=150 - 60 * b, a1f=170 - 80 * b, head=-6)
        for i in range(3): lock(c, 700 + i * 30, 640 + 420 * ss(q / 1.6) + i * 20, 20 * sin(q * 3 + i) + 30 * i, 1 - ss((q - 1.0) / .6))
    slash(c, 720, 640, (t - hit + .05) / .45); flash(c, t, hit, .5)
    vig(c)
def s_pran(c, t, D, tk, T):
    u = ss(t / D); z = 1.36 + .08 * u; cam(c, z, 560, fy(z) - 150); bg(c, "agni", p_agni, 30 * u)
    k = .3 + .9 * ss(t / 1.0) + .1 * sin(T * 3); fire(c, 260, GY - 10, k, T)
    ved(c, "point" if t > D * .4 else "talk", 720, T, 1.18, -1, talk=tk.get("VV", 0), mood="angry", a1u=70 + 18 * ss((t - D * .4) / .3) + 5 * sin(T * 3), a1f=110 - 20 * ss((t - D * .4) / .3), head=-6)
    embers_(c, T, 20, 260); vig(c)
def s_samaa(c, t, D, tk, T):
    u = ss(t / D); z = 1.14 + .08 * u; cam(c, z, 540, fy(z) - 100); bg(c, "agni", p_agni, -20 * u)
    m = ss((t - D * .25) / (D * .35))
    ravan(c, "guard", 120, T, .92, 1, mood="sad", head=10)
    fire(c, 600, GY - 10, 1.2 + .7 * m + .1 * sin(T * 4), T)
    fade(c, 1 - m, lambda: ved(c, "namaste", 860 - 160 * m, T, 1.08, -1, mood="n", head=-10))
    if t > D * .55: petals(c, T, int(40 * ss((t - D * .55) / .5)), 1907)
    embers_(c, T, 30, 600); vig(c)
def s_sita(c, t, D, tk, T):
    half = D * .55
    if t < half:
        u = ss(t / half); z = 1.3 + .1 * u; cam(c, z, 540, fy(z) - 150); bg(c, "khet", p_khet, 0)
        k = ss((t - .1) / (half * .45)); glow(c, 540, 1000, 300 + 140 * k, (255, 230, 150), .7)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-400, -400, W + 400, GY + 14))
        stand(c, "sita", "namaste", 540, T, 1.15, 1, GY + 10 + 820 * (1 - k), weapon=False, mood="n", shadow=False); c.restore()
        dust(c, 540, GY + 10, (t % 1.0), 10, 300, (210, 160, 100))
    else:
        q = t - half; z = 1.12 + .06 * ss(q / (D - half)); cam(c, z, 600, 1000); bg(c, "sabha", p_sabha, 0)
        seated(c, "ram", T, 540, .94, arms="knees")
        stand(c, "agastya", "talk", 920, T, 1.0, -1, GY - 40, talk=tk.get("AG", 0), weapon=True, a1u=60 + 15 * sin(T * 2), a1f=120)
    vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.24 + .06 * u; cam(c, z, 540, 1120); bg(c, "yagya", p_yagya, -30 * u)
    fire(c, 540, GY - 20, .95 + .08 * sin(T * 4), T)
    peacock(c, 230, GY + 20, 1.3, T, 1); swan(c, 860, GY + 30, 1.2, T, -1)
    crow(c, 1300 - 1700 * ((t / 4) % 1), 860 + 30 * sin(T * 3), 1.0, T)
    vig(c)

N, RV, VV, AG = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (S, "-4%", "+10Hz"), (M, "-8%", "-14Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "रावण के विनाश के लिए एक तपस्विनी अग्नि में समा गई! कौन थी वो?", "Ravan ke *vinaash* ke liye ek tapasvini *agni* mein sama gayi! Kaun thi wo?", pad=.2),
 L("tap", "N", N, "हिमालय के वन में रावण ने जटाधारी एक तेजस्वी कन्या को कठोर तप करते देखा।", "*Himalay* ke van mein Ravan ne jataadhaari ek tejasvi kanya ko kathor *tap* karte dekha.", pad=.2),
 L("ravan1", "RV", RV, "हे सुंदरी, इस आयु में ऐसा कठोर तप क्यों? तुम किसकी पुत्री हो?", "He sundari, is aayu mein aisa *kathor tap* kyon? Tum kiski *putri* ho?", pad=.2),
 L("pita", "VV", VV, "मैं ब्रह्मर्षि कुशध्वज की पुत्री वेदवती हूँ। पिता मेरा विवाह भगवान विष्णु से करना चाहते थे।", "Main brahmarshi Kushadhvaj ki putri *Vedvati* hoon. Pita mera vivaah Bhagwan *Vishnu* se karna chaahte the.", pad=.2),
 L("shambhu", "N", N, "इससे क्रोधित होकर दैत्यराज शुम्भु ने रात में सोते हुए उनके पिता का वध कर दिया।", "Isse krodhit hokar daityaraj *Shumbhu* ne raat mein sote hue unke pita ka *vadh* kar diya.", pad=.2),
 L("narayan", "VV", VV, "अब नारायण ही मेरे पति हैं। मैं तुम्हें जानती हूँ, यहाँ से चले जाओ!", "Ab *Narayan* hi mere pati hain. Main tumhe jaanti hoon, yahan se *chale jao!*", pad=.2),
 L("ghamand", "RV", RV, "कौन विष्णु? वो मेरे बराबर नहीं! मैं लंका का स्वामी हूँ, मेरी रानी बनो!", "Kaun *Vishnu*? Wo mere barabar nahi! Main Lanka ka swami hoon, meri *rani* bano!", pad=.2),
 L("dhik", "VV", VV, "धिक्कार है! भगवान विष्णु का अपमान तुम्हारे सिवा कौन करेगा?", "*Dhikkaar* hai! Bhagwan Vishnu ka *apmaan* tumhare siva kaun karega?", pad=.2),
 L("kesh", "N", N, "रावण ने उसके केश पकड़ लिए, पर वेदवती ने हाथ को तलवार बनाकर वे केश काट डाले!", "Ravan ne uske *kesh* pakad liye, par Vedvati ne haath ko *talwaar* banaakar wo kesh kaat daale!", pad=.2),
 L("pran", "VV", VV, "तुम्हारे स्पर्श के बाद मैं जीना नहीं चाहती। मैं फिर जन्म लूँगी, और तुम्हारे विनाश का कारण बनूँगी!", "Tumhare sparsh ke baad main jeena nahi chaahti. Main phir *janm* loongi, aur tumhare *vinaash* ka kaaran banoongi!", pad=.2),
 L("samaa", "N", N, "यह कहकर वो अपनी जलाई अग्नि में समा गई, और आकाश से फूल बरसे।", "Yeh kehkar wo apni jalaai *agni* mein sama gayi, aur aakash se *phool* barse.", pad=.3),
 L("sita", "AG", AG, "हे राम, वही वेदवती धरती से प्रकट होकर जनक की पुत्री सीता बनीं, और आप ही विष्णु हैं!", "He Ram, wahi Vedvati dharti se prakat hokar Janak ki putri *Sita* bani, aur aap hi *Vishnu* hain!", pad=.3),
 L("end", "N", N, "अगले भाग में: रावण के डर से देवता पक्षी क्यों बन गए?", "Agle bhaag mein: Ravan ke dar se *devta* pakshi kyon ban gaye?", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, tap=1, ravan1=1, pita=0, shambhu=2, narayan=1, ghamand=2, dhik=2, kesh=3, pran=3, samaa=2, sita=1, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .28), (82, .18), (110, .12)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [220, 247, 294, 330, 392, 440]; r = random.Random(19)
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
    crackle = lambda t, d, g=.12: au.add(f, t, au.band(au.noise(d), 800, 6000) * (np.random.default_rng(int(t * 10)).random(int(d * SR)) > .97), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .05, boom(1.4), .8); crackle(s, D)
        if n == "aagman": wh(s + .1, .4, 1.6)
        if n == "tap": au.add(f, s + .3, au.bell(523, 3.0), .25)
        if n == "shambhu": au.add(f, s + .2, boom(1.2), .5)
        if n == "dhik": au.add(f, s + .1, boom(1.0), .5)
        if n == "kesh": au.add(f, s + D * .5, clang(), .45); wh(s + D * .45, .4, .4)
        if n == "pran": crackle(s, D)
        if n == "samaa": au.add(f, s + D * .3, boom(1.6), .6); crackle(s, D, .16); au.add(f, s + D * .6, au.bell(660, 3.0), .3); au.add(f, s + D * .6 + .3, au.bell(880, 2.5), .2)
        if n == "sita": au.add(f, s + .2, au.bell(523, 3.0), .3); au.add(f, s + D * .55, au.bell(784, 2.5), .25)
        if n == "end": wh(s + .1, .4, 1.6); crackle(s, D, .08)
if __name__ == "__main__": run("bhaag019", LINES, SH, ("RAMAYAN  |  BHAAG 19", "VEDVATI KI PRATIGYA"), mus, fx)
