"""Ramayan bhaag 59 (Baal kaand, sarg 8): King Dasaratha, righteous and performing great austerities, had no heir. He
decides on the horse-sacrifice (Ashvamedha) for a son, asks his chief minister Sumantra to send for the preceptors;
Sumantra brings Suyagna, Vamadeva, Javali, Kasyapa and Vasishtha. The king asks them to advise him; the brahmins led
by Vasishtha praise his choice: a place of sacrifice on the north bank of the Sarayu, the horse loosed. The king has
the pavilion built and the horse released under the protection of warriors. In the queens' apartments he tells them
of the sacrifice for a son, and their lotus-like faces brighten like flowers at the end of the cold season.
Script: scripts/059.md. Dashrath, Vasishtha, Vamadev from the cast (unchanged); Sumantra is a new cast design. The
other rishis, warriors and the queens are nameless here (factory / one-off specs). 60 fps.
    python engine/bhaag059.py preview   -> out/preview_bhaag059.jpg
    python engine/bhaag059.py           -> out/sample_bhaag059.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, stars
import factory as fa
from front import front, turn
from bhaag001 import petals, p_sabha, seated, arch, lamp, pillar
from bhaag006 import wgrad
from bhaag008 import ghoda
from bhaag034 import hy
from bhaag056 import tower, birds, ripples, flag, GOLDC
from bhaag057 import kund
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for k, n in (("dashrath", "Dashrath"), ("vasishtha", "Vasishtha"), ("vamadev", "Vamadev"), ("sumantra", "Sumantra")): rig.CAST[k] = fa.make(BY[n])
def minor(key, kind, seed, **upd):
    sp = fa.auto(kind, seed, CASTF, key); sp.update(upd); p = fa.make(sp); p["weapon"] = None if upd.get("weapon", "") == "none" else p["weapon"]; rig.CAST[key] = p
minor("rishi1", "rishi", 5901, cloth=(240, 200, 60), weapon="none")
minor("rishi2", "rishi", 5902, cloth=(232, 120, 40), weapon="none")
minor("veer1", "sainik", 5903, cloth=(200, 60, 50), crown="helmet", weapon="none")
minor("veer2", "sainik", 5904, cloth=(60, 110, 180), crown="helmet", weapon="none")
def rani(key, **k):
    sp = dict(name=key, kind="human", sex="f", age="young", skin="wheat", hair="braid", hair_rgb=[26, 18, 24], beard="none", crown="tiara",
              tilak="bindi", eyes="kind", top="blouse", lower="saree", cloth=[200, 40, 70], edge=[255, 210, 70], jewel=[60, 190, 230],
              weapon="none", pose="stand", size=.92); sp.update(k); p = fa.make(sp); p["weapon"] = None; rig.CAST[key] = p
rani("rani1", cloth=[214, 40, 60], skin=[240, 200, 160])
rani("rani2", cloth=[240, 150, 30], hair="long", skin=[226, 180, 140], jewel=[220, 50, 80])
rani("rani3", cloth=[90, 60, 170], skin=[200, 150, 110], edge=[250, 230, 200])

# ---------------- places, painted once
def mandap(c, x, base, k=1., rgb=(255, 140, 30)):
    """A yagya pavilion: four posts, a saffron canopy with a pointed top, garlands."""
    for dx in (-200, -70, 70, 200): c.drawRect(R(x + dx * k - 10 * k, base - 330 * k, x + dx * k + 10 * k, base), fill((150, 100, 50)))
    shape(c, poly([(x - 250 * k, base - 320 * k), (x, base - 470 * k), (x + 250 * k, base - 320 * k)]), rgb, 5)
    c.drawRect(R(x - 250 * k, base - 330 * k, x + 250 * k, base - 300 * k), fill((230, 60, 50)))
    for i in range(10): xx = x - 230 * k + i * 51 * k; c.drawPath(smooth([(xx, base - 300 * k), (xx + 25 * k, base - 270 * k), (xx + 51 * k, base - 300 * k)], False), line((255, 200, 40), 8 * k))
    c.drawPath(poly([(x - 8 * k, base - 470 * k), (x, base - 520 * k), (x + 8 * k, base - 470 * k)]), fill(GOLDC))
def p_tat(c):
    """The north bank of the Saryu in the morning: blue river behind, sandy bank, a yagya pavilion, saffron flags."""
    r = random.Random(5911); wgrad(c, [(0, (120, 180, 240)), (.4, (250, 230, 190)), (1, (230, 200, 150))], -320, H + 320)
    for x, h, w in ((-180, 300, 60), (20, 380, 70), (1080, 380, 70), (1260, 300, 60)): tower(c, x, 900, h, w, (236, 214, 190), gems=False)
    c.drawRect(R(-320, 880, W + 320, 1060), fill((90, 150, 200)))
    for i in range(16): y = 900 + r.uniform(0, 150); x = r.uniform(-300, 1380); c.drawLine(x, y, x + r.uniform(40, 120), y, line((200, 230, 250), 4, .7))
    c.drawPath(smooth([(-320, 1060), (200, 1040), (700, 1070), (W + 320, 1040), (W + 320, H + 320), (-320, H + 320)]), fill((226, 196, 140)))
    mandap(c, 170, 1180, .9)
    for i in range(40): c.drawCircle(r.uniform(-300, 1380), r.uniform(1220, 2200), r.uniform(4, 9), fill((200, 170, 120), .7))
def p_galiyara(c):
    """A palace corridor: a row of cusped arches in warm sandstone, light falling in, a patterned floor."""
    wgrad(c, [(0, (150, 80, 60)), (.5, (230, 170, 110)), (1, (240, 210, 160))], -320, H + 320)
    for x in range(-300, W + 400, 300):
        c.drawRect(R(x - 120, 420, x + 120, 1240), fill((255, 236, 190))); arch(c, x, 1240, 120, 800, (250, 220, 150))
        glow(c, x, 900, 200, (255, 250, 220), .35)
    for x in range(-150, W + 400, 300): pillar(c, x, 360, 1260, 44, (210, 150, 100), GOLDC)
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((170, 110, 80)))
    for i in range(-6, 14):
        for j in range(8): x = i * 140 + (70 if j % 2 else 0); y = 1270 + j * 110; c.drawPath(poly([(x, y), (x + 70, y + 50), (x, y + 100), (x - 70, y + 50)]), line((140, 86, 60), 3))
def p_chhat(c):
    """A palace terrace at night: dark blue sky with stars, a pale moon, the domes of Ayodhya below, two lamps."""
    r = random.Random(5912); wgrad(c, [(0, (14, 18, 50)), (.6, (50, 50, 100)), (1, (60, 50, 70))], -320, H + 320); stars(c, r, 90, 900)
    glow(c, 860, 420, 260, (200, 220, 255), .35); c.drawCircle(860, 420, 70, fill((240, 236, 220)))
    for x, h, w in ((-200, 340, 70), (0, 440, 90), (200, 300, 60), (900, 300, 60), (1080, 440, 90), (1280, 340, 70)): tower(c, x, 1160, h, w, (90, 80, 120), (180, 150, 90), gems=False)
    shape(c, poly([(-320, 1260), (-320, 1170), (W + 320, 1170), (W + 320, 1260)]), (150, 140, 170), 5)
    for i in range(30): x = -320 + i * 60; c.drawRect(R(x + 10, 1260, x + 40, 1380), fill((130, 120, 150)))
    c.drawRect(R(-320, 1380, W + 320, H + 320), fill((100, 90, 120)))
    for i in range(8): c.drawLine(-320, 1420 + i * 90, W + 320, 1420 + i * 90, line((80, 70, 100), 3))
def p_ranivas(c):
    """The queens' apartments: rose walls, silk curtains, a lattice window, a lotus pool in the floor."""
    r = random.Random(5913); wgrad(c, [(0, (180, 70, 100)), (.5, (250, 170, 170)), (1, (250, 210, 190))], -320, H + 320)
    c.save(); c.clipRect(R(360, 380, 720, 900)); wgrad(c, [(0, (140, 190, 240)), (1, (250, 230, 200))], 380, 900)
    for i in range(12): c.drawLine(360 + i * 36, 380, 360 + i * 36 - 300, 900, line((200, 120, 120), 6)); c.drawLine(360 + i * 36, 380, 360 + i * 36 + 300, 900, line((200, 120, 120), 6))
    c.restore(); arch(c, 540, 900, 180, 520, (250, 220, 150))
    for x0, d in ((-200, 1), (1280, -1)):
        for i in range(4): c.drawPath(smooth([(x0 + d * i * 70, 300), (x0 + d * (i * 70 + 40), 800), (x0 + d * i * 70, 1240)], False), line((230, 60, 110) if i % 2 else (250, 180, 60), 46, .85))
    c.drawRect(R(-320, 1240, W + 320, H + 320), fill((210, 160, 150)))
    for i in range(8): c.drawLine(-320, 1280 + i * 100, W + 320, 1280 + i * 100, line((190, 140, 130), 3))
    for x in (150, 930): lamp(c, x, 560)
def p_mahal_raat(c):
    """A private chamber at lamplight: deep red walls, a carved screen, brass lamps."""
    wgrad(c, [(0, (40, 16, 30)), (.6, (110, 40, 50)), (1, (130, 70, 60))], -320, H + 320)
    for x in (-100, 1180): pillar(c, x, 300, 1260, 50, (150, 80, 70), (220, 160, 60))
    c.save(); c.clipRect(R(200, 400, 880, 1100))
    for i in range(30): c.drawCircle(200 + (i % 6) * 120 + 60, 400 + (i // 6) * 140 + 70, 50, line((200, 140, 70), 6, .6))
    c.restore(); c.drawRect(R(-320, 1240, W + 320, H + 320), fill((90, 40, 40)))
    for x in (160, 920): lamp(c, x, 520)

# ---------------- things
G = GY + 40
def ashva(c, x, y, k, T, d=1, run_=True):
    """The sacrificial horse: a white horse with a red-gold saddle cloth and a gold plume (still legs when run_ is False)."""
    tt = T if run_ else 0.0; ghoda(c, x, y, k, tt, d, (246, 242, 234))
    c.save(); c.translate(x, y); c.scale(k * d, k)
    shape(c, poly([(-70, -258), (60, -260), (74, -165), (-84, -165)]), (200, 30, 50), 4)
    c.drawLine(-84, -170, 74, -170, line(GOLDC, 10)); c.drawLine(-70, -250, 60, -252, line(GOLDC, 6))
    for i in range(4): c.drawCircle(-50 + i * 34, -212, 9, fill(GOLDC))
    c.drawPath(smooth([(200, -385), (190, -450), (225, -470), (215, -400)]), fill((255, 120, 40))); c.drawCircle(205, -388, 10, fill(GOLDC))
    c.restore()
def dust(c, x, y, T, a=1.):
    r = random.Random(int(T * 8))
    for i in range(6): c.drawCircle(x + r.uniform(-120, 60), y - r.uniform(0, 50), r.uniform(20, 46), fill((210, 180, 130), .35 * a, 12))
def kamal(c, x, y, u, k=1.):
    """A lotus that opens with u (0 bud .. 1 open)."""
    c.drawLine(x, y + 60 * k, x, y, line((60, 130, 70), 8 * k))
    for i in range(7):
        a = (i - 3) * (12 + 18 * u); c.save(); c.translate(x, y); c.rotate(a)
        shape(c, smooth([(0, 0), (-18 * k, -40 * k), (0, -(70 + 20 * u) * k), (18 * k, -40 * k)]), mix((240, 120, 160), (255, 200, 220), u * (i % 2)), 3); c.restore()
def pool(c, T, u, y=1560):
    c.drawOval(R(120, y - 70, 960, y + 90), fill((70, 140, 170))); c.drawOval(R(120, y - 70, 960, y + 90), line((230, 190, 150), 14))
    for i, x in enumerate((240, 400, 560, 720, 860)): c.drawOval(R(x - 50, y + 6, x + 50, y + 40), fill((50, 130, 70)))
    for i, x in enumerate((300, 480, 660, 820)): kamal(c, x, y + 10 + 4 * sin(T * 2 + i), ss((u - i * .08) / .5), .9)
def dim(c, a): c.drawRect(R(-2000, -2000, 4000, 4000), fill((20, 10, 40), a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Saryu bank: Dashrath, big, raises his hand; the decorated white horse beside him leaps away; flags flutter."""
    u = ss(t / D); z = 1.12 + .05 * u; y0 = G; cam(c, z, 500, hy(z, y0 - 700, 660)); bg(c, "tat", p_tat, 20 - 40 * u)
    flag(c, 1000, 640, T, 1.2)
    r = ss((t - 1.2) / (D - 1.2)); hx = 630 + 800 * r * r
    if r > 0: dust(c, hx - 160, y0, T, min(1., r * 4))
    ashva(c, hx, y0 + 20, 1.12, T, 1, r > 0)
    front(c, "dashrath", 190, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .5) / .5)), mood="n", shadow=True)
    vig(c)
def s_sankalp(c, t, D, tk, T):
    """Ayodhya court: Dashrath on the throne facing us, then raises his hand as he makes up his mind; petals fall."""
    u = ss(t / D); z = 1.2 + .3 * u; cam(c, z, 540, 900 - 20 * u); bg(c, "sabha", p_sabha)
    seated(c, "dashrath", T, x=540, s=.94, arms="knees" if t < D * .45 else "abhay", mood="n")
    petals(c, T, 22, 5921); vig(c)
def s_aagya(c, t, D, tk, T):
    """Court: Dashrath on the throne calls out; Sumantra, big in front, bows and hurries away to the left."""
    u = ss(t / D); z = 1.15; cam(c, z, 440 - 20 * u, hy(z, G - 700, 600)); bg(c, "sabha", p_sabha)
    seated(c, "dashrath", T, x=540, s=.94, arms="talk", talk=tk.get("D", 0), mood="angry" if t < D * .5 else "n")
    g = ss((t - .3) / .4); w0 = D * .62
    if t < w0: stand(c, "sumantra", "namaste" if g > .5 else "stand", 130, T, 1.0, 1, G + 30, weapon=False, mood="n", head=14 * g, lean=8 * g)
    else: walk(c, "sumantra", 130, -500, t, w0, D + .4, 1.0, -1, G + 30, A=50, mood="n")
    vig(c)
def s_aagman(c, t, D, tk, T):
    """Palace corridor: Sumantra leads Vasishtha and Vamadev in, two more rishis behind; the camera walks with them."""
    u = ss(t / D); z = 1.12; cam(c, z, 420 + 200 * u, hy(z, G - 700, 620)); bg(c, "gali", p_galiyara, 80 - 120 * u)
    for who, x0, s, y in (("rishi1", -640, .8, G - 40), ("rishi2", -380, .8, G - 40)): walk(c, who, x0, x0 + 820, t, 0, D + .5, s, 1, y, A=40)
    walk(c, "vamadev", -380, 390, t, 0, D * .9, .92, 1, G + 10, A=42, mood="happy")
    walk(c, "vasishtha", -90, 680, t, 0, D * .9, 1.0, 1, G + 20, A=44, mood="n")
    walk(c, "sumantra", 260, 1040, t, 0, D * .9, 1.0, 1, G + 30, A=50, mood="n")
    vig(c)
def s_prashna(c, t, D, tk, T):
    """Court, close: Dashrath (side view) greets Vasishtha with folded hands and asks for guidance; Vasishtha listens and nods."""
    u = ss(t / D); z = 1.22 + .06 * u; cam(c, z, 550, hy(z, G - 700, 600)); bg(c, "sabha", p_sabha, -40 * u)
    n = ss((t - .2) / .4); k = ss((t - D * .5) / .3)
    stand(c, "dashrath", "namaste" if t < D * .4 else "talk", 260, T, 1.0, 1, G + 20, weapon=False, talk=tk.get("D", 0), mood="n", head=10 * n * (1 - k))
    stand(c, "vasishtha", "stand", 810, T, 1.02, -1, G + 20, weapon=False, mood="n", head=4 + 8 * abs(sin(T * 2.2)) * k, a1u=10, a1f=40)
    vig(c)
def s_uchit(c, t, D, tk, T):
    """Court: Vasishtha, big, facing us, praises the choice and blesses; Vamadev behind him joins his hands."""
    u = ss(t / D); z = 1.36 + .1 * u; y0 = G + 30; cam(c, z, 560, hy(z, y0 - 720, 600)); bg(c, "sabha", p_sabha, 30 - 40 * u)
    glow(c, 470, y0 - 520, 360 * ss(t / .8), (255, 230, 160), .3)
    front(c, "vamadev", 820, y0 - 40, .86, T + 1, sit=0, arms=("rest", "namaste", ss((t - 1.2) / .5)), mood="happy", shadow=True)
    front(c, "vasishtha", 470, y0, 1.04, T, sit=0, arms=("rest", "abhay", ss((t - D * .45) / .5)) if t > D * .3 else "rest", talk=tk.get("V", 0), mood="happy", shadow=True)
    vig(c)
def s_ashva(c, t, D, tk, T):
    """Saryu bank: workers raise the pavilion; the decorated horse gallops across, two warriors run behind to guard it."""
    u = ss(t / D); z = 1.05; hx = -100 + 1200 * u; cam(c, z, 330 + 400 * u, G - 400 / z); bg(c, "tat", p_tat, 40 - 80 * u)
    walk(c, "veer2", -800, 360, t, 0, D, .86, 1, G - 40, A=70, mood="n")
    dust(c, hx - 170, G, T)
    ashva(c, hx, G, 1.1, T, 1)
    walk(c, "veer1", -620, 580, t, 0, D, .94, 1, G + 10, A=70, mood="n")
    vig(c)
def s_kyon(c, t, D, tk, T):
    """Night on the palace terrace: Dashrath alone, facing us, sad; then he lifts his head and folds his hands in prayer."""
    u = ss(t / D); z = 1.2 + .1 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 720, 600 - 20 * u)); bg(c, "chhat", p_chhat, -30 * u)
    for x in (140, 940): lamp(c, x, 1180)
    front(c, "dashrath", 540, y0, 1.0, T, sit=0, arms=("rest", "namaste", ss((t - D * .6) / .6)), mood="sad", shadow=True)
    vig(c)
def s_rani(c, t, D, tk, T):
    """The queens' apartments: Dashrath tells the three queens of the sacrifice; their faces brighten; the lotuses open."""
    u = ss(t / D); z = .95 + .05 * u; cam(c, z, 600, hy(z, G - 700, 640)); bg(c, "rani", p_ranivas, 20 - 30 * u)
    j = ss((t - D * .4) / .5)
    stand(c, "dashrath", "talk" if t < D * .55 else "stand", 190, T, 1.0, 1, G + 20, weapon=False, talk=.35 * abs(sin(T * 7)) * (t < D * .45), mood="happy", a1u=30, a1f=100)
    for i, (who, x, y) in enumerate((("rani1", 600, G + 20), ("rani2", 800, G), ("rani3", 1000, G - 20))):
        jj = ss((t - D * .4 - i * .15) / .5)
        stand(c, who, "namaste" if jj > .6 else "stand", x, T + i, .92, -1, y, weapon=False, mood="happy" if jj > .5 else "sad", head=10 - 18 * jj)
    pool(c, T, j)
    petals(c, T, 18 * (j > .3), 5922); vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 9): at lamplight Sumantra, big, facing us, begins to tell the king an old prophecy."""
    u = ss(t / D); z = 1.3 + .14 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 700, 620)); bg(c, "raat", p_mahal_raat)
    glow(c, 540, y0 - 520, 380 * ss(t / .8), (255, 200, 120), .3)
    front(c, "sumantra", 540, y0, 1.0, T, sit=0, arms=("rest", "talk", ss((t - .3) / .5)), talk=.3 * abs(sin(T * 6)) * (t < D - 3.6), mood="n", shadow=True)
    vig(c)

N = (S, "+2%", "+0Hz"); DV = (M, "+0%", "-10Hz"); VV = (M, "-8%", "-16Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+16%", "+6Hz"), "जिस राजा के पास सब कुछ था, उसने एक घोड़ा क्यों छोड़ दिया?", "Jis raja ke paas *sab kuch* tha, usne ek *ghoda* kyon chhod diya?", pad=.12),
 L("sankalp", "N", (S, "+8%", "+0Hz"), "अयोध्या के राजा दशरथ ने एक दिन ठान लिया: मैं अश्वमेध यज्ञ करूँगा!", "Ayodhya ke Raja *Dashrath* ne ek din thaan liya: main *Ashvamedh yagya* karunga!", pad=.12),
 L("aagya", "D", (M, "+8%", "-10Hz"), "सुमंत्र! गुरुओं और पुरोहितों को तुरंत बुलाओ!", "*Sumantra!* Guruon aur purohiton ko *turant* bulao!", pad=.12),
 L("aagman", "N", (S, "+10%", "+2Hz"), "मंत्री सुमंत्र दौड़े, और ले आए वसिष्ठ, वामदेव जैसे महान ऋषि।", "Mantri *Sumantra* daude, aur le aaye *Vasishtha*, Vamadev jaise mahaan rishi.", pad=.12),
 L("prashna", "D", (M, "-4%", "-10Hz"), "हे ऋषियो, मैं अश्वमेध करना चाहता हूँ। मुझे मार्ग दिखाइए।", "He rishiyo, main *Ashvamedh* karna chahta hoon. Mujhe *maarg* dikhaiye.", pad=.12),
 L("uchit", "V", (M, "-6%", "-16Hz"), "उचित निर्णय, राजन! सरयू के उत्तरी तट पर यज्ञ हो, और घोड़ा छोड़ा जाए।", "*Uchit* nirnay, Rajan! *Saryu* ke uttari tat par yagya ho, aur *ghoda* chhoda jaaye.", pad=.12),
 L("ashva", "N", (S, "+12%", "+2Hz"), "यज्ञशाला बनी, और सजा हुआ घोड़ा, योद्धाओं के साथ छोड़ दिया गया!", "*Yagyashala* bani, aur saja hua *ghoda*, yoddhaon ke saath chhod diya gaya!", pad=.12),
 L("kyon", "N", (S, "-10%", "-4Hz"), "पर क्यों? क्योंकि राजा के पास सब कुछ था, बस एक पुत्र नहीं। यह यज्ञ था, पुत्र के लिए!", "Par kyon? Kyonki raja ke paas sab kuch tha, bas ek *putra* nahi. Ye yagya tha, *putra ke liye*!", pad=.15, pre=.5),
 L("rani", "N", (S, "-4%", "+2Hz"), "राजा ने रानियों को बताया, तो उनके चेहरे कमल जैसे खिल उठे।", "Raja ne *raniyon* ko bataya, to unke chehre *kamal* jaise khil uthe.", pad=.2),
 L("end", "N", (S, "+10%", "+2Hz"), "अगले भाग में: सुमंत्र ने सुनाई एक पुरानी भविष्यवाणी, दशरथ के पुत्र की!", "Agle bhaag mein: *Sumantra* ne sunayi ek purani *bhavishyavaani*, Dashrath ke putra ki!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, sankalp=1, aagya=2, aagman=2, prashna=0, uchit=1, ashva=3, kyon=0, rani=1, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((73.4, .18), (110, .12), (146.8, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [294, 330, 349, 440, 466, 587]; r = random.Random(59)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in ((0, 4) if h < 3 else (0, 2, 3, 5, 6)): au.add(b, t, thump(), .7 if k % 8 == 0 else .5)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .25)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    hoof = lambda t, n, gap=.16: [au.add(f, t + i * gap, thump(120, .12, 30), .35) for i in range(n)]
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .5, au.bell(784, 1.6), .2); hoof(s + 1.0, int((D - 1.0) / .16))
        if n == "sankalp": au.add(f, s + D * .45, boom(.7), .3)
        if n == "aagya": au.add(f, s + D * .62, thump(), .4)
        if n == "aagman": au.add(f, s + .4, au.bell(523, 2.4), .18)
        if n == "uchit": au.add(f, s + D * .45, au.bell(659, 2.6), .22)
        if n == "ashva": hoof(s + .1, int(D / .16)); au.add(f, s + .2, au.bell(988, 1.2), .12)
        if n == "kyon": au.add(f, s + .2, au.bell(330, 3.0), .2)
        if n == "rani":
            for k in range(3): au.add(f, s + D * .4 + k * .5, au.bell((784, 988, 1175)[k], 1.8), .1)
        if n == "end": au.add(f, s + .3, au.bell(440, 3.0), .2)
if __name__ == "__main__": run("bhaag059", LINES, SH, ("RAMAYAN  |  BHAAG 59", "ASHVAMEDH KA SANKALP"), mus, fx)
