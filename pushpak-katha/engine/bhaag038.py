"""Ramayan bhaag 38 (Uttar kaand, sarg 28): Seeing Sumali reduced to dust, Ravan's son (Ravani, Meghnad) rallies the
rakshasas and falls on the gods in his chariot; the gods flee. Indra: do not tremble, do not flee, return; behold my
invincible son! Jayanta comes in his chariot and fights Ravani; Ravani's missiles cover the quarters in darkness. In
the darkness the gods strike the gods, and Puloman, foremost of the daityas, Shachi's father, seizes his daughter's son
Jayanta and dives into the sea. Not seeing his son, Indra has Matali bring his chariot; a bitter wind blows, the sun
stops shining, a great meteor falls. Ravan mounts Pushpaka, dismisses his son and takes his place (Ravani watches).
(Kumbhakarna fights the Rudras and is wounded; the rakshas army is routed: left out.) Ravan challenges Indra; Indra
bends his great bow and lets fly flaming arrows, Ravan answers with a hail of arrows, and the whole sky is darkened.
Script: scripts/038.md. Indra, Ravan, Meghnad from cast/ramayan.json; Jayanta and Puloman added to it. 60 fps.
    python engine/bhaag038.py preview   -> out/preview_bhaag038.jpg
    python engine/bhaag038.py           -> out/sample_bhaag038.mp4
"""
import lab, rig
from math import degrees
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, thump, boom, GY, stars, speed
import factory as fa
from bhaag001 import petals, bolt
from bhaag003 import pushpak
from bhaag004 import wave_front
from bhaag006 import wgrad, cloudbank
from bhaag007 import rath
from bhaag023 import flash, ghost, deck
from bhaag024 import fade, baans
from bhaag025 import swirl
from bhaag029 import kingrath
from bhaag031 import bl
from bhaag034 import B, hy, sparks
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast (approved designs; the bow variants change only the weapon in the hand, like bhaag 30)
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Indra", "Meghnad", "Jayanta", "Puloman"): rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["indrabow"] = fa.make(dict(BY["Indra"], weapon="bow"))
rig.CAST["ravanbow"] = fa.make(dict(BY["Ravan"], weapon="bow"))
DEV = []
for i in range(4):
    sp = fa.auto("sainik", 3800 + i, CASTF, f"devsainik38_{i}"); sp.update(cloth=[(60, 110, 200), (230, 180, 60), (240, 240, 250), (60, 150, 140)][i]); rig.CAST[sp["name"]] = fa.make(sp); DEV.append(sp["name"])

# ---------------- places, painted once (all new: the smoky battlefield on the clouds, the darkness of Meghnad's
# missiles, the storm Indra rides into, the red sky of Pushpak, the night sea of Puloman, the violet maaya teaser)
def p_ranbhoomi(c):
    """Battlefield above the clouds by day: hazy gold sky, smoke columns, torn banners, a floor of cloud."""
    r = random.Random(3801); wgrad(c, [(0, (90, 80, 130)), (.45, (230, 170, 110)), (.7, (250, 220, 170)), (1, (130, 100, 110))], -320, H + 320)
    for i in range(5): x = r.uniform(-200, W + 200); [c.drawCircle(x + 40 * sin(j), 1300 - j * 120, 90 + j * 14, fill((110, 90, 100), .22)) for j in range(8)]
    for i in range(7): x = r.uniform(-250, W + 250); c.drawLine(x, 1390, x + r.uniform(-50, 50), 960, line((70, 50, 50), 8)); c.drawPath(poly([(x, 980), (x + 80, 1010), (x + 10, 1040)]), fill(r.choice([(230, 60, 60), (250, 220, 80), (60, 110, 200)])))
    cloudbank(c, r, 10, 1050, 1250, (200, 170, 170), .5, 1.0, 1.8)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((214, 190, 190)))
    cloudbank(c, r, 14, 1400, 1490, (240, 220, 220), .95, 1.0, 1.6)
def p_andhera(c):
    """The darkness of Meghnad's missiles: near black, a faint violet haze, dark cloud floor."""
    r = random.Random(3802); wgrad(c, [(0, (6, 4, 14)), (.6, (30, 18, 46)), (1, (14, 8, 20))], -320, H + 320)
    for i in range(30): c.drawCircle(r.uniform(-300, W + 300), r.uniform(-200, 1300), r.uniform(120, 260), fill((40, 26, 60), .3))
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((30, 22, 40)))
    cloudbank(c, r, 14, 1400, 1490, (50, 38, 64), .95, 1.0, 1.6)
def p_aandhi(c):
    """The storm Indra rides into: grey-blue churning sky, the sun hidden behind cloud, a dark cloud floor."""
    r = random.Random(3803); wgrad(c, [(0, (30, 40, 70)), (.5, (80, 96, 130)), (.75, (140, 150, 170)), (1, (50, 56, 80))], -320, H + 320)
    glow(c, 860, 360, 260, (255, 240, 200), .25); c.drawCircle(860, 360, 80, fill((230, 226, 210), .35))
    cloudbank(c, r, 12, 200, 600, (40, 50, 80), .7, 1.0, 2.2)
    cloudbank(c, r, 10, 900, 1250, (70, 80, 110), .6, 1.0, 1.8)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((60, 66, 90)))
    cloudbank(c, r, 14, 1400, 1490, (90, 96, 124), .95, 1.0, 1.6)
def p_laalgagan(c):
    """Ravan's side of the sky: deep red and black clouds, a low orange horizon."""
    r = random.Random(3804); wgrad(c, [(0, (30, 6, 16)), (.45, (120, 30, 40)), (.72, (240, 120, 60)), (1, (60, 20, 30))], -320, H + 320)
    cloudbank(c, r, 12, 250, 800, (60, 14, 30), .6, 1.0, 2.0)
    cloudbank(c, r, 10, 1000, 1250, (150, 60, 60), .5, 1.0, 1.8)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((80, 40, 50)))
    cloudbank(c, r, 14, 1400, 1490, (110, 60, 70), .95, 1.0, 1.6)
def p_samudra(c):
    """The night sea where Puloman dives: dark green-blue water, a pale moon behind cloud, foam lines."""
    r = random.Random(3805); wgrad(c, [(0, (8, 14, 40)), (.55, (30, 60, 100)), (.62, (20, 70, 90)), (1, (6, 26, 40))], -320, H + 320); stars(c, r, 50, 700)
    glow(c, 820, 380, 300, (200, 230, 255), .35); c.drawCircle(820, 380, 70, fill((236, 240, 230)))
    cloudbank(c, r, 6, 330, 470, (30, 40, 70), .8, 1.0, 1.6)
    for i in range(40): y = r.uniform(1200, 1900); x = r.uniform(-300, W + 300); c.drawLine(x, y, x + r.uniform(60, 160), y, line((140, 200, 220), 4, .35))
def p_maaya(c):
    """Teaser: violet maaya sky, dark clouds."""
    r = random.Random(3806); wgrad(c, [(0, (16, 6, 30)), (.5, (70, 30, 110)), (.75, (130, 70, 170)), (1, (30, 14, 44))], -320, H + 320); stars(c, r, 40, 900)
    cloudbank(c, r, 10, 1050, 1250, (60, 30, 90), .6, 1.0, 1.8)
    c.drawRect(R(-320, 1390, W + 320, H + 320), fill((40, 22, 60)))
    cloudbank(c, r, 14, 1400, 1490, (70, 44, 100), .95, 1.0, 1.6)

# ---------------- things
G = GY + 40
def P_(c, who, n, x, T, s, d, y, **k): k.setdefault("weapon", True); return stand(c, who, n, x, T, s, d, y, **k)
def bowman(c, who, x, y, s, T, pull, d=1, mood="angry", up=0., **k):
    """Shooting: bow arm forward, string hand drawn back by pull 0..1."""
    k.setdefault("head", -6 * up)
    stand(c, who, "guard", x, T, s, d, y, weapon=True, mood=mood, a1u=88 + 26 * up, a1f=90 + 26 * up, a2u=110 - 30 * pull + 18 * up, a2f=180 - 30 * pull, **k)
def smoke_ring(c, T, x, y, rin, a=1., seed=3810, rgb=(12, 8, 22)):
    """Dark smoke closing in AROUND a person: blobs only outside radius rin (never on the face)."""
    r = random.Random(seed)
    for i in range(40):
        q = r.uniform(0, 2 * pi) + T * .25 * (1 if i % 2 else -1); d = rin + r.uniform(60, 520); rr = r.uniform(90, 170)
        c.drawCircle(x + cos(q) * d, y + sin(q) * d * 1.1, rr, fill(rgb, .55 * a, 30))
def darksky(c, u, ybot=900):
    """The sky going dark from the top (behind the people)."""
    c.drawRect(R(-400, -400, W + 400, ybot + 200), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, -400), (0, ybot + 200)], [col((6, 4, 12), .92 * u), col((6, 4, 12), 0)])))
def ulka(c, t, e, a=1.):
    """A great meteor streaking down across the storm sky from time e."""
    if t < e: return
    q = min(1., (t - e) / 1.2); x, y = 1150 - 900 * q, -100 + 700 * q
    for i in range(14): f = i / 14; c.drawCircle(x + 90 * f * 9, y - 70 * f * 9, 34 * (1 - f) + 4, fill(mix((255, 240, 180), (255, 90, 30), f), .7 * (1 - f) * a))
    glow(c, x, y, 120, (255, 210, 120), .8 * a); c.drawCircle(x, y, 26, fill((255, 250, 230), a))
def bubbles(c, T, x, y, a=1.):
    r = random.Random(3811)
    for i in range(18):
        h = (T * r.uniform(90, 160) + r.uniform(0, 400)) % 400; c.drawCircle(x + r.uniform(-260, 260) + 12 * sin(T * 3 + i), y - h, r.uniform(6, 16), line((210, 240, 255), 3, .7 * a * (1 - h / 400)))
def shake(c, t, a=6): c.translate(a * sin(t * 41), a * cos(t * 37))
JRATH = dict(rgb=(230, 236, 250), flag=(80, 160, 240))   # Jayanta's white chariot (the same one, empty, in s_andhera)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.5, .7), (1.7, .6)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.42 + .1 * u; cam(c, z, 560, hy(z, G - 160 - 780, 610)); bg(c, "ranbhoomi", p_ranbhoomi, -30 * u)
    darksky(c, .5 + .4 * u, 1000)
    pull = (t * 1.3) % 1; look = sin(T * 2.4) * 14 * ss((t - 1.2) / .6)
    rath(c, 470, G + 40, 1.08, T, 1, tilt=3 * sin(T * 2), rider=lambda c: bowman(c, "jayanta", 480, G - 160, .98, T, pull if t < 1.4 else 0, 1, mood="n" if t < 1.4 else "sad", head=-4 + look), **JRATH)
    if t < 1.6: baans(c, t, T, 800, 1300, (G - 760, G - 640), 5, 3812)
    smoke_ring(c, T, 500, G - 560, 720 - 340 * u, .5 + .5 * u)
    c.save(); c.resetMatrix(); c.drawPaint(fill((10, 4, 20), .12 + .2 * u)); c.restore(); vig(c)
def s_megh(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.4, .8)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.1 + .08 * u; cam(c, z, 560, hy(z, G - 160 - 820, 440)); bg(c, "ranbhoomi", p_ranbhoomi, 50 * u)
    for i, n in enumerate(DEV): P_(c, n, "run", 380 - i * 130 - 380 * ss((t - .3 - i * .12) / (D * .8)), T * 1.8 + i, .6, -1, G - 140 - 20 * (i % 2), mood="sad")
    x = 1150 - 420 * ss(t / (D * .55)); k = ss((t - D * .45) / .3)
    rath(c, x, G + 40, 1.14, T, -1, rgb=(60, 40, 90), flag=(150, 90, 230),
         rider=lambda c: stand(c, "meghnad", "guard" if k < .5 else "roar", x - 10, T, 1.0, -1, G - 160, weapon=True, mood="angry", talk=.5 * k * (1 + sin(T * 9)) / 2, shadow=False))
    sparks(c, T, 12, x, G, .7); vig(c)
def s_indra(c, t, D, tk, T):
    u = ss(t / D); z = 1.55 + .1 * u; cam(c, z, 520, hy(z, G - 830, 400)); bg(c, "ranbhoomi", p_ranbhoomi, -40 * u)
    for i in range(2): P_(c, DEV[i], "run" if t < D * .5 else "guard", 960 + i * 120 - 120 * ss(t / (D * .5)), T * 1.5 + i, .56, -1 if t < D * .5 else 1, G - 170, mood="sad" if t < D * .5 else "n")
    k = ss((t - .2) / .5)
    P_(c, "indra", "hero", 470, T, 1.04, 1, G, mood="angry", talk=tk.get("IN", 0), a1u=50, a1f=110, a2u=-40 + 190 * k + 6 * sin(T * 3), a2f=60 + 110 * k, head=-6 + 3 * sin(T * 1.6))
    vig(c)
def s_baan(c, t, D, tk, T):
    e = D * .5; sx, sy = punchcam(t, [(.3, .7), (e, .9)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = .98 + .05 * u; cam(c, z, 545, hy(z, G - 160 - 790, 460)); bg(c, "ranbhoomi", p_ranbhoomi, 30 * u)
    dk = ss((t - e) / (D * .45)); darksky(c, dk, 1150)
    pa, pb = (t * 1.4) % 1, (t * 1.4 + .5) % 1
    rath(c, 170, G + 40, .9, T, 1, rider=lambda c: bowman(c, "jayanta", 180, G - 140, .86, T, pa, 1, head=0), **JRATH)
    rath(c, 920, G + 40, .9, T, -1, rgb=(60, 40, 90), flag=(150, 90, 230), rider=lambda c: bowman(c, "meghnad", 910, G - 140, .88, T, pb, -1, head=0))
    baans(c, t, T, 360, 740, (G - 700, G - 560), 5, 3813); baans(c, t + .3, T, 740, 360, (G - 760, G - 620), 5, 3814)
    if dk > 0: [c.drawCircle(540 + 500 * sin(i * 1.7 + T * .4), 200 + 120 * (i % 4) + 300 * dk, 160, fill((8, 6, 16), .5 * dk, 30)) for i in range(10)]
    vig(c)
def s_andhera(c, t, D, tk, T):
    e = D * .5
    if t < e:
        sx, sy = punchcam(t, [(.3, .8), (1.0, .7)], amp=10); c.translate(sx, sy)
        z = 1.1 + .05 * ss(t / e); cam(c, z, 540, hy(z, G - 800, 460)); bg(c, "andhera", p_andhera, -30 * t)
        for i, (x, d) in enumerate(((250, 1), (480, -1), (640, 1), (870, -1))):
            hit = ((t * 1.6 + i * .3) % 1) > .5
            ghost(c, lambda: P_(c, DEV[i], ("strike" if d > 0 else "block") if hit else "guard", x, T + i, .86, d, G - 20 * (i % 2), mood="angry"), (70, 60, 100), .9)
        j = int(t / .7) % 2; rig.burst(c, 365 + 390 * j, G - 520, t % .7, 120, (200, 190, 255))
    else:
        q = t - e; u = ss(q / (D - e)); z = 1.2 + .14 * u; cam(c, z, 540, hy(z, G - 700, 520)); bg(c, "andhera", p_andhera, 30 * u)
        glow(c, 540, G - 260, 360, (160, 180, 255), .25 + .1 * sin(T * 3))
        rath(c, 560, G + 40, 1.1, T * .2, 1, **JRATH)
        smoke_ring(c, T, 540, G - 300, 420 - 60 * u, .8, 3815, (20, 14, 34))
        flash(c, q, 0, .5, (10, 6, 20))
    vig(c)
def s_rath(c, t, D, tk, T):
    e = D * .62; sx, sy = punchcam(t, [(.5, .6), (e + .9, 1.0)], amp=12); c.translate(sx, sy); shake(c, T, 3)
    u = ss(t / D); z = 1.04 + .08 * u; cam(c, z, 420 + 120 * u, hy(z, G - 140 - 760, 460)); bg(c, "aandhi", p_aandhi, -60 * u)
    if (T * 1.3) % 2 < .15: bolt(c, T, int(T * 1.3), 760, -100, 700, .8)
    ulka(c, t, e)
    x = 60 + 360 * ss(t / (D * .7))
    kingrath(c, x, T * 1.6, 1.0, 1, "indra", n="hero", weapon=True, mood="angry", head=-6 + 2 * sin(T * 2))
    speed(c, T, 10, 3816); vig(c)
def s_pushpak(c, t, D, tk, T):
    sx, sy = punchcam(t, [(D * .55, .8)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.06 + .1 * u; cam(c, z, 580, hy(z, G - 860, 430)); bg(c, "laalgagan", p_laalgagan, 40 * u)
    a = ss(t / (D * .55)); k = ss((t - D * .5) / .4)
    if k < 1:
        mx = 170 - 420 * ss((t - D * .3) / (D * .45))
        P_(c, "meghnad", "guard" if k < .3 else "namaste", mx, T, .9, 1, G, mood="n", weapon=k < .3, head=4 * k)
    deck(c, 1080 - 380 * a, G + 70, .78, T, "guard" if k < .5 else "roar", 0, -1, s=1.2, who="ravan", weapon=True, mood="angry", talk=.4 * k * (1 + sin(T * 8)) / 2)
    sparks(c, T, 10, 640, G, .6); vig(c)
def s_dhanush(c, t, D, tk, T):
    e = D * .38; sx, sy = punchcam(t, [(e, .9)], amp=12); c.translate(sx, sy)
    w = ss((t - e) / .9); z = 1.55 - .6 * w; cam(c, z, 330 + 230 * w, hy(z, G - 840, 430 - 30 * w)); bg(c, "aandhi", p_aandhi, 40 * w)
    dk = ss((t - e - .6) / (D - e - .6)); darksky(c, dk, 1100)
    pull = ss(t / e) if t < e else (t * 1.5) % 1
    bowman(c, "indrabow", 300, G, 1.02, T, pull, 1, up=.2)
    if t > e: baans(c, t - e, T, 520, 820, (G - 860, G - 700), 7, 3817)
    if w > .05:
        deck(c, 830, G + 70, .6, T, "guard", 0, -1, s=1.2, who="ravanbow", weapon=True, mood="angry", a1u=90, a1f=92, a2u=110 - 30 * ((t * 1.5 + .5) % 1), a2f=170)
        baans(c, t - e + .3, T, 760, 460, (G - 760, G - 620), 6, 3818)
    flash(c, t, e, .3, (255, 220, 160)); vig(c)
def s_samudra(c, t, D, tk, T):
    e = D * .66; u = ss(t / D); dn = ss((t - e) / (D - e))
    z = 1.42 - .1 * u; cam(c, z, 540, hy(z, G - 900, 470)); bg(c, "samudra", p_samudra, -20 * u)
    y = G + 60 + 900 * dn
    glow(c, 520, y - 560, 420, (120, 200, 230), .22)
    P_(c, "puloman", "stand", 420, T, 1.1, 1, y, mood="n", weapon=False, a1u=70, a1f=80, a2u=12, a2f=30, head=4 + 2 * sin(T * 1.4), shadow=False)
    P_(c, "jayanta", "stand", 620, T, .84, 1, y + 10, mood="sad", weapon=False, head=8 + 3 * sin(T * 2), shadow=False)
    wave_front(c, T, G - 230)
    bubbles(c, T, 540, G - 220, dn)
    vig(c)
def s_end(c, t, D, tk, T):
    sx, sy = punchcam(t, [(.5, .7)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.32 + .08 * u; cam(c, z, 520, hy(z, G - 830, 430)); bg(c, "maaya", p_maaya, -30 * u)
    k = ss((t - .3) / .6)
    fade(c, .75, lambda: P_(c, "indra", "kneel", 890, T, .82, -1, G, mood="sad", weapon=False, head=16))
    swirl(c, T, 340, G - 420, 300, .5 + .5 * k)
    P_(c, "meghnad", "hero", 340, T, 1.04, 1, G, mood="angry", a1u=60 + 10 * sin(T * 2), a1f=100, head=-6)
    vig(c)

N, IN = (S, "+2%", "+0Hz"), (M, "+8%", "-4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+18%", "+2Hz"), "सोचो, युद्ध में इंद्र का बेटा ही गायब हो जाए तो?", "Socho, yuddh mein Indra ka *beta* hi *gayab* ho jaaye to?", pad=.15),
 L("megh", "N", (S, "+14%", "-2Hz"), "नाना सुमाली का अंत देख, रावण का बेटा मेघनाद रथ पर टूट पड़ा।", "Naana Sumali ka ant dekh, Ravan ka beta *Meghnad* rath par toot pada.", pad=.15),
 L("indra", "IN", IN, "देवताओ, भागो मत! देखो, मेरा पुत्र जयंत आ रहा है!", "Devtao, bhaago mat! Dekho, mera putra *Jayanta* aa raha hai!", pad=.15),
 L("baan", "N", (S, "+14%", "+0Hz"), "जयंत और मेघनाद लड़े, और मेघनाद के अस्त्रों से चारों ओर अंधेरा छा गया।", "Jayanta aur Meghnad lade, aur Meghnad ke astron se chaaron ore *andhera* chha gaya.", pad=.15),
 L("andhera", "N", (S, "+0%", "-2Hz"), "अंधेरे में देवता आपस में ही लड़ पड़े... और जयंत गायब हो गया!", "Andhere mein devta aapas mein hi lad pade... aur Jayanta *gayab* ho gaya!", pad=.25, pre=.2),
 L("rath", "N", (S, "+15%", "+0Hz"), "बेटे को न देख, इंद्र अपने दिव्य रथ पर निकले, और आकाश से उल्का गिरी!", "Bete ko na dekh, Indra apne divya *rath* par nikle, aur aakash se *ulka* giri!", pad=.15),
 L("pushpak", "N", (S, "+10%", "-3Hz"), "उधर रावण पुष्पक पर चढ़ा, और मेघनाद को हटाकर ख़ुद सामने आ गया।", "Udhar Ravan *Pushpak* par chadha, aur Meghnad ko hatakar khud saamne aa gaya.", pad=.15),
 L("dhanush", "N", (S, "+12%", "+0Hz"), "इंद्र ने धनुष ताना, और दोनों के बाणों से पूरा आकाश काला पड़ गया!", "Indra ne *dhanush* taana, aur dono ke baanon se poora aakash *kaala* pad gaya!", pad=.25),
 L("samudra", "N", (S, "-4%", "-2Hz"), "और जयंत? उसे उसके अपने नाना, दैत्य पुलोमा, समुद्र में ले गए थे!", "Aur Jayanta? Use uske apne *naana,* daitya *Puloma,* *samudra* mein le gaye the!", pad=.3, pre=.5),
 L("end", "N", (S, "+8%", "+2Hz"), "अगले भाग में: मेघनाद ने देवराज इंद्र को ही बंदी बना लिया!", "Agle bhaag mein: Meghnad ne devraj *Indra* ko hi *bandi* bana liya!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, megh=3, indra=2, baan=3, andhera=1, rath=3, pushpak=2, dhanush=3, samudra=0, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .2), (82.4, .14), (110, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [220, 233, 262, 294, 311, 370, 392]; r = random.Random(38)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .15 if h == 3 else .22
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
        if n == "hook": au.add(f, s + .15, boom(1.2), .5); [wh(s + .3 + i * .5, .15, .25) for i in range(3)]
        if n == "megh": au.add(f, s + .4, boom(1.0), .5); [au.add(f, s + .3 + i * .5, thump(), .3) for i in range(int(D * 2) - 1)]
        if n == "indra": au.add(f, s + .3, thump(), .5)
        if n == "baan": [wh(s + .3 + i * .45, .14, .25) for i in range(int(D / .45) - 1)]; au.add(f, s + D * .5, boom(1.2), .4)
        if n == "andhera": au.add(f, s + D * .5, boom(1.4), .45); chime(s + D * .55, .12)
        if n == "rath": [au.add(f, s + .2 + i * .35, thump(70, .3, 12), .25) for i in range(int(D / .35) - 1)]; au.add(f, s + D * .62 + .9, boom(1.3), .6)
        if n == "pushpak": wh(s + .2, .2, .9); au.add(f, s + D * .55, boom(1.0), .4)
        if n == "dhanush": au.add(f, s + D * .38, boom(.9), .5); [wh(s + D * .38 + i * .4, .14, .25) for i in range(int(D * .6 / .4))]
        if n == "samudra": chime(s + .6, .14); au.add(f, s + D * .6, au.band(au.noise(1.5), 100, 1200) * np.hanning(int(1.5 * SR)), .35)
        if n == "end": au.add(f, s + .5, boom(1.0), .45); chime(s + 1.4, .2)
if __name__ == "__main__": run("bhaag038", LINES, SH, ("RAMAYAN  |  BHAAG 38", "INDRA VS RAVAN"), mus, fx)
