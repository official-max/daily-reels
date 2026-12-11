"""Ramayan bhaag 28 (Uttar kaand, sarg 23c): Ravan challenges the Sun god. After reflecting awhile, the lord of Lanka goes
towards the solar region, passing the night on the lovely summit of Mount Sumeru; in Pushpaka, swift as the sun's steeds,
he beholds the resplendent Sun: golden bracelets, a gem-set halo/crown, brilliant ear-rings, keyuras, garlands of red
lotuses, red sandal, a thousand rays. Overwhelmed by the rays, Ravana tells Prahasta: go and tell the Sun, Ravana has come
to challenge you, fight or admit defeat, quickly. Prahasta meets the two door-keepers Pingala and Dandi, gives the
message and stands silent, overpowered by the rays. Dandi tells Surya; Surya: either subdue Ravana or tell him "I have
been defeated, do as you think best". Dandi tells Ravana; Ravana proclaims his victory with a roll of drums and goes.
Script: scripts/028.md. Ravan, Prahasta and Surya (added in this part) from cast/ramayan.json; the door-keepers, the
drummers and the teaser king are one-time figures. 60 fps.
    python engine/bhaag028.py preview   -> out/preview_bhaag028.jpg
    python engine/bhaag028.py           -> out/sample_bhaag028.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, live, stand, vig, embers, thump, boom, clang, GY
import factory as fa
from bhaag001 import petals, pillar, arch
from front import front
from bhaag003 import pushpak, sparkle
from bhaag006 import wgrad, cloudbank
import bhaag024                       # registers the whole cast file
from bhaag023 import deck, flash, ghost
from bhaag024 import fade, fy
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast: main ones from the design file (Surya added there in this part); one-time ones made here
CASTF = fa.load()
for sp in CASTF: rig.CAST.setdefault(sp["name"].lower().replace(" ", ""), fa.make(sp))
rig.CAST["surya"] = fa.make(next(s for s in CASTF if s["name"] == "Surya"))
sp = fa.auto("sainik", 2801, CASTF, "pingal"); sp.update(crown="helmet", weapon="danda", cloth=[230, 120, 30], edge=[255, 220, 90], skin="wheat"); rig.CAST["pingal"] = fa.make(sp)
sp = fa.auto("sainik", 2802, CASTF, "dandi"); sp.update(crown="turban", weapon="danda", cloth=[200, 50, 40], edge=[255, 214, 70], beard="moustache", skin="fair"); rig.CAST["dandi"] = fa.make(sp)
sp = fa.auto("rakshas", 2803, CASTF, "dhol0"); sp.update(weapon="none", top="kavach"); rig.CAST["dhol0"] = fa.make(sp)
sp = fa.auto("rakshas", 2804, CASTF, "dhol1"); sp.update(weapon="none", top="kavach"); rig.CAST["dhol1"] = fa.make(sp)
sp = fa.auto("sainik", 2805, CASTF, "raja"); sp.update(crown="tall", weapon="bow", top="kavach", build="strong"); rig.CAST["raja"] = fa.make(sp)

# ---------------- places, painted once (all new: the dusk sky, Sumeru at night, the dawn race, the Sun's realm,
# the Sun's golden gate, the cloud terrace before it, the open plain of the teaser)
SUNX, SUNY = 250, 640
def rays(c, x, y, r0, r1, n=24, a=.35, rgb=(255, 240, 170), rot=0.):
    for i in range(n):
        q = i / n * 2 * pi + rot; w = pi / n * .45
        c.drawPath(poly([(x + cos(q - w) * r0, y + sin(q - w) * r0), (x + cos(q) * r1, y + sin(q) * r1), (x + cos(q + w) * r0, y + sin(q + w) * r0)]), fill(rgb, a))
def p_surya(c):
    """Open sky before the blazing Sun: white-gold disc high on the left, orange sky, clouds below."""
    r = random.Random(2801); wgrad(c, [(0, (255, 150, 50)), (.45, (255, 200, 110)), (.8, (240, 120, 60)), (1, (150, 50, 40))], -320, H + 320)
    glow(c, SUNX, SUNY, 620, (255, 252, 220), .9); c.drawCircle(SUNX, SUNY, 230, fill((255, 248, 210))); c.drawCircle(SUNX, SUNY, 230, line((255, 190, 60), 12))
    cloudbank(c, r, 10, 1250, 1750, (255, 190, 140), .8); cloudbank(c, r, 10, 1500, 1900, (250, 150, 110), .9)
def p_saanjh(c):
    """Leaving Bali's world: a violet-rose dusk sky high above the clouds."""
    r = random.Random(2802); wgrad(c, [(0, (40, 30, 90)), (.5, (170, 90, 150)), (.8, (250, 160, 120)), (1, (90, 50, 90))], -320, H + 320)
    for i in range(50): c.drawCircle(r.uniform(-300, W + 300), r.uniform(-300, 600), r.uniform(1.5, 3.5), fill((255, 255, 240), r.uniform(.3, .8)))
    cloudbank(c, r, 10, 1200, 1700, (230, 170, 190), .7); cloudbank(c, r, 10, 1450, 1900, (200, 130, 170), .9)
def p_sumeru(c):
    """Night on Mount Sumeru: a golden peak under a deep blue starry sky, a big moon."""
    r = random.Random(2803); wgrad(c, [(0, (6, 10, 40)), (.6, (30, 40, 100)), (1, (20, 20, 50))], -320, H + 320)
    for i in range(160): c.drawCircle(r.uniform(-300, W + 300), r.uniform(-300, 1100), r.uniform(1.5, 4), fill((255, 255, 240), r.uniform(.3, .9)))
    glow(c, 860, 300, 200, (230, 240, 255), .5); c.drawCircle(860, 300, 80, fill((240, 244, 255)))
    mountains(c, r, 1200, 240, (60, 60, 110), (150, 150, 200), 7)
    shape(c, poly([(-320, H + 320), (-100, 1300), (300, 1120), (540, 1040), (780, 1120), (1180, 1300), (W + 320, H + 320)]), (200, 150, 60), 6)
    c.drawPath(poly([(300, 1120), (540, 1040), (780, 1120), (640, 1150), (440, 1150)]), fill((255, 214, 110)))
    for i in range(12): x = r.uniform(-200, W + 200); y = r.uniform(1300, 1900); c.drawPath(poly([(x - 60, y), (x, y - 40), (x + 70, y)]), fill((170, 120, 50)))
def p_bhor(c):
    """Dawn race: pink-gold sky, the rising sun on the right, long cloud streaks."""
    r = random.Random(2804); wgrad(c, [(0, (90, 120, 200)), (.45, (250, 170, 150)), (.7, (255, 210, 130)), (1, (200, 110, 90))], -320, H + 320)
    glow(c, 900, 1150, 420, (255, 240, 180), .8); c.drawCircle(900, 1150, 120, fill((255, 236, 170)))
    for i in range(14): y = r.uniform(200, 1700); x = r.uniform(-300, W); c.drawPath(smooth([(x, y), (x + 300, y - 10), (x + 600, y)], False), line((255, 240, 230), r.uniform(10, 26), .5))
    cloudbank(c, r, 10, 1500, 1900, (250, 200, 180), .9)
def p_tej(c):
    """The Sun's own realm: a blazing gold field, a lotus floor of light, cloud pillars."""
    r = random.Random(2805); wgrad(c, [(0, (230, 90, 30)), (.4, (255, 180, 70)), (.75, (255, 220, 140)), (1, (230, 130, 60))], -320, H + 320)
    rays(c, 540, 700, 120, 1500, 30, .25)
    for x in (-60, 1140): cloudbank(c, r, 6, 200, 1500, (255, 230, 190), .5)
    c.drawRect(R(-320, 1380, W + 320, H + 320), fill((240, 150, 60)))
    for i in range(9):
        x = -240 + i * 200
        for k in range(5): q = (k - 2) * .5; shape(c, smooth([(x, 1470), (x + sin(q) * 50 - 18, 1470 - cos(q) * 40), (x + sin(q) * 70, 1470 - cos(q) * 80), (x + sin(q) * 50 + 18, 1470 - cos(q) * 40)]), (250, 110, 90), 3)
def p_sdwaar(c):
    """The Sun's gate: a huge golden arch whose opening blazes white, pillars of light, a cloud floor."""
    r = random.Random(2806); wgrad(c, [(0, (200, 70, 30)), (.5, (255, 170, 80)), (1, (220, 110, 60))], -320, H + 320)
    glow(c, 540, 860, 520, (255, 250, 220), .9)
    shape(c, poly([(160, 1420), (160, 700), (540, 330), (920, 700), (920, 1420), (800, 1420), (800, 740), (540, 480), (280, 740), (280, 1420)]), (250, 190, 60), 7)
    c.drawPath(poly([(280, 1420), (280, 740), (540, 480), (800, 740), (800, 1420)]), fill((255, 250, 225)))
    for k in range(8): c.drawCircle(540 + cos(pi + k / 7 * pi) * 330, 700 + sin(pi + k / 7 * pi) * 300, 16, fill((220, 40, 60)))
    for x in (60, 1020): pillar(c, x, 500, 1420, 46, (250, 200, 80), (220, 60, 50))
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((250, 200, 160)))
    cloudbank(c, r, 10, 1450, 1900, (255, 230, 210), .9)
def p_megh(c):
    """A terrace of golden clouds before the Sun's realm, where Pushpak waits."""
    r = random.Random(2807); wgrad(c, [(0, (250, 130, 60)), (.5, (255, 200, 130)), (1, (230, 140, 90))], -320, H + 320)
    glow(c, 980, 260, 420, (255, 250, 220), .8); c.drawCircle(980, 260, 140, fill((255, 246, 210)))
    cloudbank(c, r, 8, 500, 900, (255, 225, 190), .5)
    c.drawRect(R(-320, 1410, W + 320, H + 320), fill((250, 215, 170)))
    cloudbank(c, r, 12, 1380, 1550, (255, 236, 210), 1.); cloudbank(c, r, 12, 1600, 1900, (250, 210, 180), 1.)
def p_jeet(c):
    """Ravan's victory: a red-gold sky full of torn clouds."""
    r = random.Random(2808); wgrad(c, [(0, (90, 20, 30)), (.5, (210, 80, 40)), (1, (120, 40, 30))], -320, H + 320)
    cloudbank(c, r, 10, 100, 900, (160, 50, 40), .6)
    c.drawRect(R(-320, 1410, W + 320, H + 320), fill((150, 70, 50)))
    cloudbank(c, r, 12, 1400, 1900, (200, 110, 80), 1.)
def p_mandhata(c):
    """Teaser: a green earth plain at golden afternoon, a far city on the hills."""
    r = random.Random(2809); wgrad(c, [(0, (80, 140, 220)), (.6, (250, 220, 160)), (1, (120, 160, 90))], -320, H + 320)
    mountains(c, r, 1150, 200, (110, 140, 130), (200, 220, 210), 6)
    for i in range(7): x = 600 + i * 70; shape(c, poly([(x, 1180), (x, 1100 - (i % 3) * 30), (x + 20, 1070 - (i % 3) * 30), (x + 40, 1100 - (i % 3) * 30), (x + 40, 1180)]), (230, 200, 140), 3)
    c.drawRect(R(-320, 1180, W + 320, H + 320), fill((110, 160, 80)))
    for i in range(40): x = r.uniform(-300, W + 300); y = r.uniform(1220, 1900); c.drawPath(poly([(x - 8, y), (x, y - 30), (x + 8, y)]), fill((80, 130, 60)))

# ---------------- things
def nagaada(c, x, y, T, hit):
    """A big kettle-drum on a stand; it shakes and sends rings of sound when it is struck."""
    k = 1 + .04 * hit
    shape(c, smooth([(x - 120 * k, y - 140), (x - 110, y - 40), (x, y), (x + 110, y - 40), (x + 120 * k, y - 140)]), (130, 60, 30), 6)
    shape(c, oval(x, y - 140, 122 * k, 30), (240, 220, 180), 5)
    for i in range(6): c.drawLine(x - 110 + i * 44, y - 130, x - 90 + i * 36, y - 20, line((90, 40, 20), 4))
    if hit > .05: c.drawPath(smooth([(x - 160, y - 210), (x, y - 250 - 30 * hit), (x + 160, y - 210)], False), line((255, 240, 200), 6, hit))
def speed(c, T, a=.6, seed=9):
    r = random.Random(seed)
    for i in range(18):
        y = r.uniform(200, 1800); x = (r.uniform(0, 1600) - T * 2600) % 1800 - 300
        c.drawLine(x, y, x + r.uniform(160, 360), y, line((255, 255, 255), r.uniform(4, 9), a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.15, 1.)], amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.02 + .08 * u; cam(c, z, 560, 990 + 10 * u); bg(c, "surya", p_surya, -20 * u)
    rays(c, SUNX, SUNY, 250, 700, 20, .3, rot=T * .15)
    k = ss((t - .5) / .5)
    deck(c, 740, 1540, .92, T, "roar" if k < .5 else "point", 0, -1, mood="angry", tilt=2, head=-8)
    embers(c, T, 12, (255, 240, 180)); flash(c, t, .15, .5); vig(c)
def s_soch(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 - .06 * u; cam(c, z, 560, 980); bg(c, "saanjh", p_saanjh, 40 - 80 * u)
    k = ss((t - D * .6) / .4)
    deck(c, 560, 1500, 1.0, T, "talk" if k < .5 else "point", 0, 1, mood="n" if k < .5 else "happy", head=14 * (1 - k) + 3 * sin(T * 1.2))
    sparkle(c, T, 8, 2810, 100, 980, 300, 800); vig(c)
def s_sumeru(c, t, D, tk, T):
    h = D * .48
    if t < h:
        q = ss(t / h); z = 1.0 + .08 * q; cam(c, z, 540, 960 + 20 * q); bg(c, "sumeru", p_sumeru, -20 * q)
        deck(c, 540, 1190, .86, T * .5, "stand", 0, 1, mood="n", head=6)
        sparkle(c, T, 12, 2811, 0, 1080, 100, 700)
    else:
        q = ss((t - h) / (D - h)); z = 1.12; cam(c, z, 540, 1000); bg(c, "bhor", p_bhor, 60 - 120 * q)
        speed(c, T); deck(c, 380 + 300 * q, 1400 - 80 * q, .92, T, "hero", 0, 1, mood="happy", tilt=-5)
    vig(c)
def surya_big(c, x, y, s, T, arms="abhay", talk=0., a=1.):
    glow(c, x, y - 760 * s, 520 * s, (255, 250, 210), .9 * a)
    c.drawCircle(x, y - 760 * s, 330 * s, line((255, 230, 120), 14 * s, .8 * a))
    front(c, "surya", x, y, s, T, sit=0, arms=arms, talk=talk, mood="n")
def s_darshan(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .35 * u; cam(c, z, 540, 1020 - 140 * u); bg(c, "tej", p_tej, 0, -30 * u)
    surya_big(c, 540, 1440 + 6 * sin(T * 1.4), 1.3, T)
    petals(c, T, 18, 2812); vig(c)
def s_chaundh(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.5, 1.)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.16 + .08 * u; cam(c, z, 640, 990); bg(c, "surya", p_surya, 30 - 30 * u)
    rays(c, SUNX, SUNY, 250, 1400, 24, .35 + .1 * sin(T * 3), rot=T * .2)
    k = ss((t - .4) / .4)
    deck(c, 760, 1500, 1.0, T, "block" if k > .5 else "hero", 0, -1, mood="sad" if k > .5 else "angry", head=10 * k)
    flash(c, t, .5, .5); vig(c)
def s_aadesh(c, t, D, tk, T):
    u = ss(t / D); z = 1.08 + .05 * u; cam(c, z, 560, fy(z) - 110); bg(c, "megh", p_megh, -20 * u)
    k = ss((t - D * .45) / .3)
    stand(c, "prahasta", "stand" if k < .5 else "namaste", 870, T, 1.0, -1, GY + 30, weapon=False, mood="n", head=4)
    stand(c, "ravan", "talk" if k < .5 else "point", 290, T, 1.06, 1, GY + 30, weapon=False, mood="angry", talk=tk.get("RV", 0), head=-4 + 3 * sin(T * 1.6))
    vig(c)
def s_dwaarpal(c, t, D, tk, T):
    u = ss(t / D); z = 1.06 + .12 * u; cam(c, z, 540, fy(z) - 120); bg(c, "sdwaar", p_sdwaar, 10 * u)
    stand(c, "pingal", "guard", 160, T, .92, 1, GY + 20, weapon=True, mood="n")
    stand(c, "dandi", "guard", 920, T + 1, .92, -1, GY + 20, weapon=True, mood="n")
    w = ss(t / (D * .8))
    stand(c, "prahasta", "run" if w < 1 else "talk", -200 + 740 * w, T * 1.2, .96, 1, GY + 30, weapon=False, mood="angry")
    vig(c)
def s_bebas(c, t, D, tk, T):
    u = ss(t / D); z = 1.16 + .06 * u; cam(c, z, 560, fy(z) - 130); bg(c, "sdwaar", p_sdwaar, -30 * u)
    glow(c, 640, 800, 380 + 30 * sin(T * 3), (255, 255, 230), .6)
    k = ss((t - .8) / .6)
    stand(c, "prahasta", "talk" if k < .5 else "block", 330 - 30 * k, T, 1.04, 1, GY + 30, weapon=False, mood="n" if k < .5 else "sad", head=12 * k)
    stand(c, "dandi", "namaste" if k < .5 else "run", 860 + 400 * ss((t - D * .55) / (D * .45)), T * (1 if k < .5 else 1.2), .98, -1 if k < .5 else 1, GY + 30, weapon=k >= .5, mood="n")
    vig(c)
def s_dandi(c, t, D, tk, T):
    u = ss(t / D); z = 1.18 + .08 * u; cam(c, z, 560, fy(z) - 140); bg(c, "tej", p_tej, 30 - 30 * u)
    surya_big(c, 720, GY + 30, 1.08, T, arms="rest")
    w = ss(t / 1.4)
    stand(c, "dandi", "run" if w < 1 else "namaste", -150 + 450 * w, T * 1.2, 1.0, 1, GY + 30, weapon=w < 1, mood="n", talk=.3 * (w >= 1) * (1 + sin(T * 9)) / 2)
    petals(c, T, 10, 2813); vig(c)
def s_uttar(c, t, D, tk, T):
    u = ss(t / D); z = 1.5 + .1 * u; cam(c, z, 540, 760 - 20 * u); bg(c, "tej", p_tej, -20 * u, 20)
    surya_big(c, 540, 1520, 1.3, T, arms="talk", talk=tk.get("SU", 0))
    vig(c)
def s_sandesh(c, t, D, tk, T):
    u = ss(t / D); z = 1.1 + .05 * u; cam(c, z, 560, fy(z) - 110); bg(c, "megh", p_megh, 20 - 30 * u)
    k = ss((t - D * .6) / .3)
    stand(c, "dandi", "namaste", 220, T, 1.0, 1, GY + 30, weapon=False, mood="n", talk=.4 * (1 + sin(T * 9)) / 2 * (1 - k))
    stand(c, "ravan", "stand" if k < .5 else "roar", 860, T, 1.06, -1, GY + 30, weapon=False, mood="n" if k < .5 else "happy", head=-6 * k)
    vig(c)
def s_nagaade(c, t, D, tk, T):
    beat = lambda q: max(0., 1 - ((T * 3 + q) % 1) / .3)
    sx, sy = punchcam(t, [(i * .33, .4) for i in range(int(D * 3))], amp=6); c.translate(sx, sy)
    h = D * .62
    if t < h:
        u = ss(t / h); z = 1.08 + .06 * u; cam(c, z, 580, fy(z) - 110); bg(c, "jeet", p_jeet, -20 * u)
        stand(c, "ravan", "roar", 380, T, 1.08, 1, GY + 10, weapon=True, mood="happy")
        b = beat(0); stand(c, "dhol0", "strike" if b > .4 else "wind", 900, T, .9, -1, GY + 40, weapon=False, mood="angry")
        nagaada(c, 740, GY + 40, T, b)
    else:
        q = ss((t - h) / (D - h)); cam(c, 1.0, 540, 960); bg(c, "surya", p_surya, -40 * q)
        deck(c, 600 + 320 * q, 1480 - 200 * q, .9 - .25 * q, T, "roar", 0, 1, mood="happy", tilt=-6 * q)
    embers(c, T, 14, (255, 200, 120)); vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .05 * u; cam(c, z, 540, fy(z) - 90); bg(c, "mandhata", p_mandhata, -20 * u)
    k = ss((t - .3) / 1.4)
    fade(c, k, lambda: stand(c, "raja", "guard", 850, T, 1.08, -1, GY + 30, weapon=True, mood="n"))
    stand(c, "ravan", "hero", 250, T, 1.06, 1, GY + 30, weapon=True, mood="angry")
    vig(c)

N, RV, SU = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "-6%", "+8Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "जिस सूरज की ओर कोई आँख भर देख न सके, रावण उसी को युद्ध के लिए ललकारने पहुँचा!", "Jis *Suraj* ki or koi aankh bhar dekh na sake, Ravan usi ko *yuddh* ke liye lalkaarne pahuncha!", pad=.2),
 L("soch", "N", N, "बलि के महल से लौटकर रावण ने कुछ देर सोचा, और सूर्यलोक की ओर चल पड़ा।", "Bali ke mahal se lautkar Ravan ne kuch der *socha*, aur *Suryalok* ki or chal pada.", pad=.2),
 L("sumeru", "N", N, "रात उसने सुमेरु पर्वत की सुंदर चोटी पर बिताई। सुबह पुष्पक सूर्य के घोड़ों जैसी तेज़ी से उड़ा।", "Raat usne *Sumeru parvat* ki sundar choti par bitaayi. Subah Pushpak *Surya ke ghodon* jaisi tezi se uda.", pad=.2),
 L("darshan", "N", N, "सामने थे सूर्य देव! सोने के कंगन, रत्नों का मुकुट, कानों में कुंडल, और लाल कमलों की माला।", "Saamne the *Surya dev!* Sone ke kangan, ratnon ka mukut, kaanon mein kundal, aur *laal kamalon* ki maala.", pad=.2),
 L("chaundh", "N", N, "हज़ार किरणों से दमकते सूर्य को देख, रावण की आँखें चौंधिया गईं।", "Hazaar *kirnon* se damakte Surya ko dekh, Ravan ki aankhen *chaundhiya* gayin.", pad=.2),
 L("aadesh", "RV", RV, "प्रहस्त! जाओ, सूर्य से कहो: रावण आया है। या तो युद्ध करो, या हार मानो! जल्दी!", "Prahast! Jaao, Surya se kaho: Ravan aaya hai. Ya to *yuddh karo*, ya *haar maano!* Jaldi!", pad=.2),
 L("dwaarpal", "N", N, "प्रहस्त आगे बढ़ा। सूर्य के द्वार पर दो द्वारपाल खड़े थे, पिंगल और दंडी।", "Prahast aage badha. Surya ke dwaar par do *dwaarpaal* khade the, *Pingal aur Dandi.*", pad=.2),
 L("bebas", "N", N, "संदेश देकर प्रहस्त चुप खड़ा रह गया। सूर्य की किरणों ने उसे बेबस कर दिया था।", "Sandesh dekar Prahast *chup* khada reh gaya. Surya ki kirnon ne use *bebas* kar diya tha.", pad=.2),
 L("dandi", "N", N, "दंडी ने भीतर जाकर सूर्य देव को रावण की बात सुनाई।", "*Dandi* ne bheetar jaakar Surya dev ko Ravan ki *baat* sunaayi.", pad=.2),
 L("uttar", "SU", SU, "दंडी, या तो रावण को जीत लो, या उससे कह दो: मैं हार गया, जो ठीक लगे करो!", "Dandi, ya to Ravan ko *jeet lo*, ya usse keh do: *main haar gaya*, jo theek lage karo!", pad=.2),
 L("sandesh", "N", N, "दंडी ने यह उत्तर रावण को सुना दिया।", "Dandi ne yeh *uttar* Ravan ko suna diya.", pad=.2),
 L("nagaade", "N", N, "रावण ने नगाड़े बजवाकर अपनी जीत का ऐलान किया, और वहाँ से आगे चल दिया।", "Ravan ne *nagaade* bajwaakar apni *jeet* ka elaan kiya, aur wahaan se aage chal diya.", pad=.3),
 L("end", "N", N, "अगले भाग में: रावण का सामना हुआ महाराज मान्धाता से!", "Agle bhaag mein: Ravan ka saamna hua *Maharaj Mandhata* se!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, soch=1, sumeru=1, darshan=0, chaundh=2, aadesh=2, dwaarpal=1, bebas=1, dandi=0, uttar=0, sandesh=1, nagaade=3, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .22), (82.5, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .11 * q + f))
    sc = [220, 247, 277, 330, 370, 440]; r = random.Random(28)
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
        if n == "hook": au.add(f, s + .15, boom(1.2), .6)
        if n == "sumeru": chime(s + .3, .12); wh(s + D * .48, .35, 1.4)
        if n == "darshan": chime(s + .3, .25); au.add(f, s + .3, boom(1.5), .2)
        if n == "chaundh": au.add(f, s + .5, boom(1.0), .4); wh(s + .4, .3, .8)
        if n == "aadesh": au.add(f, s + D * .45, clang(), .15)
        if n == "dwaarpal": [au.add(f, s + .3 + i * .35, thump(60, .3, 9), .25) for i in range(int(D * .8 / .35))]
        if n == "bebas": wh(s + .8, .3, 1.2)
        if n == "dandi": chime(s + 1.4, .18)
        if n == "uttar": [au.add(f, s + .5 + i * 1.2, au.bell(1568, 1.2), .07) for i in range(int(D / 1.2))]
        if n == "nagaade": [au.add(f, s + i / 3, thump(70, .4, 7), .7) for i in range(int(D * .62 * 3))]; wh(s + D * .62, .35, 1.4)
        if n == "end": wh(s + .2, .3, 1.5); au.add(f, s + .5, boom(1.4), .35)
if __name__ == "__main__": run("bhaag028", LINES, SH, ("RAMAYAN  |  BHAAG 28", "SURYA KO LALKAAR"), mus, fx)
