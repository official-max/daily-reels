"""Ramayan bhaag 78 (Baal kaand, sarg 27): after the night in the forest Vishvamitra, smiling, tells Ram he is fully
satisfied and gives him the divine weapons by which he will subdue devas, asuras and nagas: the Danda, the discs of
Dharma, Kala and Vishnu, the weapon of Indra, Brahmashira, Agneya, Vayavya and many more. Facing east, after the
purifying rites, he gives Ram the mantras, methods unknown even to the gods. Ram repeats the mantras and the presiding
deities of the weapons appear before him with joined palms: "O prince of the house of Raghu, we are your servants and
will obey your behests." Ram blesses them: "Come and serve me when I summon you." He salutes the sage: "Let us go on."
Script: scripts/078.md. Ram, Vishvamitra from the cast (unchanged). The three astra-devtas are nameless (fa.auto).
    python engine/bhaag078.py preview   -> out/preview_bhaag078.jpg
    python engine/bhaag078.py           -> out/sample_bhaag078.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree
import factory as fa
from front import front, turn
from bhaag001 import petals
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag073 import flash
from bhaag077 import p_khila, AIM, tip, arrow, fade, sparks
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Ram"):
    rig.CAST[n.lower()] = fa.make(BY[n])
# the presiding deities of the weapons (nameless, divine: tall crowns, armour, radiant skin)
for i, (wpn, sk, cl) in enumerate((("gada", (255, 214, 150), (230, 60, 40)), ("trishul", (200, 226, 250), (40, 110, 200)), ("khadga", (250, 196, 120), (250, 190, 40)))):
    sp = fa.auto("sainik", 780 + i, CASTF, f"Astra devta {i + 1}"); sp.update(weapon=wpn, skin=list(sk), cloth=list(cl), crown="tall", top="kavach", edge=[255, 220, 110], beard="none", eyes="calm")
    rig.CAST[f"astra{i + 1}"] = fa.make(sp)

# ---------------- places, painted once
def p_bhor(c):
    """The forest at dawn, after the night: pink-gold sky through green trees, soft mist on the grass."""
    r = random.Random(7801); wgrad(c, [(0, (90, 110, 190)), (.4, (250, 170, 170)), (.6, (255, 214, 160)), (1, (120, 160, 90))], -320, H + 320)
    cloudbank(c, r, 6, 300, 700, (255, 220, 210), .5, .7, 1.3)
    for i in range(15): tree(c, -320 + i * 118 + r.uniform(-20, 20), 1300, r.uniform(420, 620), r, r.choice([(70, 120, 80), (60, 110, 76), (90, 140, 84)]))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((110, 150, 80)))
    for i in range(10): c.drawOval(R(-400 + i * 160, 1240 + 24 * (i % 3), -400 + i * 160 + 460, 1320 + 24 * (i % 3)), fill((255, 236, 220), .18))
    for i in range(40): x, y = r.uniform(-300, 1380), r.uniform(1320, 2200); c.drawCircle(x, y, r.uniform(5, 9), fill(r.choice([(255, 250, 240), (250, 200, 90)])))
def p_poorv(c):
    """Facing east: the sun just rising over a low line of hills, its golden path on the grass."""
    r = random.Random(7802); wgrad(c, [(0, (60, 70, 150)), (.45, (240, 140, 90)), (.62, (255, 210, 130)), (1, (90, 110, 60))], -320, H + 320)
    glow(c, 820, 1180, 700, (255, 230, 150), .7); c.drawCircle(820, 1190, 150, fill((255, 236, 170)))
    for k, (rgb, y) in enumerate((((150, 110, 120), 1200), ((100, 90, 90), 1260))):
        pts = [(-320, 1320)] + [(-320 + i * 110, y - r.uniform(20, 120) * (1 - k * .4)) for i in range(17)] + [(1400, 1320)]
        c.drawPath(smooth(pts), fill(rgb))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((100, 130, 70)))
    c.drawPath(poly([(760, 1290), (880, 1290), (1200, H + 320), (420, H + 320)]), fill((255, 220, 140), .3))

# ---------------- things
G = GY + 40
def chakra(c, x, y, rad_, T, rgb=(255, 210, 80), a=1., spin=1.):
    """A divine disc: a golden ring with spokes and teeth, spinning."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(T * 160 * spin)
    c.drawCircle(0, 0, rad_, line(INK, rad_ * .3, a)); c.drawCircle(0, 0, rad_, line(rgb, rad_ * .2, a))
    for k in range(8):
        q = k * pi / 4; c.drawLine(0, 0, cos(q) * rad_, sin(q) * rad_, line(mix(rgb, (255, 255, 255), .3), rad_ * .07, a))
        c.drawPath(poly([(cos(q - .12) * rad_ * 1.08, sin(q - .12) * rad_ * 1.08), (cos(q) * rad_ * 1.4, sin(q) * rad_ * 1.4), (cos(q + .12) * rad_ * 1.08, sin(q + .12) * rad_ * 1.08)]), fill(rgb, a))
    c.drawCircle(0, 0, rad_ * .2, fill((255, 250, 230), a)); c.restore()
def flame(c, x, y, s, T, a=1.):
    """The fire weapon Agneya: a tongue of flame."""
    if a <= 0: return
    for k, (rgb, w) in enumerate((((230, 70, 30), 1.), ((255, 160, 40), .7), ((255, 240, 160), .4))):
        f = 1 + .12 * sin(T * 9 + k); c.drawPath(smooth([(x - 50 * s * w, y + 40 * s), (x - 40 * s * w, y - 30 * s), (x + 8 * s * sin(T * 6), y - 130 * s * w * f), (x + 40 * s * w, y - 30 * s), (x + 50 * s * w, y + 40 * s)]), fill(rgb, a))
def wind(c, x, y, s, T, a=1.):
    """The wind weapon Vayavya: three swirling strokes."""
    if a <= 0: return
    for k in range(3):
        q = T * 4 + k * 2.1; c.drawPath(smooth([(x - 70 * s, y + (k - 1) * 34 * s), (x - 10 * s, y + (k - 1) * 34 * s - 20 * s * sin(q)), (x + 50 * s, y + (k - 1) * 34 * s), (x + 70 * s, y + (k - 1) * 34 * s - 30 * s)], False), line((220, 240, 255), 12 * s, a))
def shaft(c, x, y, s, T, a=1., rgb=(255, 230, 140)):
    """A spear-like divine weapon (Brahmashira, Indra's weapon): a shining shaft with a broad head."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(-30 + 8 * sin(T * 2))
    c.drawLine(0, 90 * s, 0, -70 * s, line(INK, 16 * s, a)); c.drawLine(0, 90 * s, 0, -70 * s, line(rgb, 9 * s, a))
    c.drawPath(poly([(-24 * s, -70 * s), (0, -150 * s), (24 * s, -70 * s)]), fill((255, 250, 230), a)); c.restore()
ICONS = [lambda c, x, y, T, a: chakra(c, x, y, 54, T, (250, 120, 60), a), lambda c, x, y, T, a: chakra(c, x, y, 54, T, (120, 120, 220), a, -1.),
         lambda c, x, y, T, a: chakra(c, x, y, 54, T, (255, 210, 80), a), lambda c, x, y, T, a: shaft(c, x, y, 1., T, a, (120, 200, 255)),
         lambda c, x, y, T, a: shaft(c, x, y, 1.1, T, a), lambda c, x, y, T, a: flame(c, x, y + 40, 1., T, a), lambda c, x, y, T, a: wind(c, x, y, 1., T, a)]
def orbit(c, T, cx, cy, rx, ry, k, n=7, t=99.):
    """Weapons appearing one by one (every 0.55 s from t = 0) and circling around a person (never on the face)."""
    for i in range(min(n, len(ICONS))):
        a = ss((t - i * .55) / .3) * k
        if a <= 0: continue
        q = T * .7 + i * 2 * pi / n; x, y = cx + cos(q) * rx, cy + sin(q) * ry
        if abs(x - cx) < rx * .5 and y < cy: x += rx * .6 if x > cx else -rx * .6    # keep the head free
        ICONS[i](c, x, y, T, a)
def devta(c, i, x, y, s, T, d, a=1., lean=0., n="namaste", **k):
    """An astra-devta: a divine warrior, joined palms (or talking), bowing a little."""
    fade(c, a, lambda: stand(c, f"astra{i}", n, x, T + i, s, d, y, weapon=False, mood="happy", lean=10 + lean, **k))
def bow_lean(t, at=0., A=10.): return A * ss((t - at) / .6) * (.7 + .3 * sin(t * 1.6))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Ram, big, facing us in the golden dawn; on both sides radiant divine warriors bow to him with joined palms."""
    u = ss(t / D); z = 1.16 + .08 * u; y0 = G + 10; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "bhor", p_bhor, 20 * u, 10)
    c.drawPaint(fill((255, 220, 150), .18)); glow(c, 540, y0 - 480, 560, (255, 220, 140), .55 + .1 * sin(T * 3))
    devta(c, 1, 175, y0 + 10, .86, T, 1, lean=bow_lean(t, .2, 14)); devta(c, 2, 905, y0 + 10, .86, T, -1, lean=bow_lean(t, .4, 14))
    front(c, "ram", 540, y0, 1.02, T, sit=0, arms=("rest", "abhay", ss((t - .6) / .5)), mood="happy", shadow=False)
    sparks(c, T, 540, y0 - 420, 14, .8, 7801, (255, 236, 170), 330); petals(c, T, 14, 7802); vig(c)
def s_subah(c, t, D, tk, T):
    """Morning after the night in the forest: Vishvamitra walks up to Ram and smiles; Ram bows."""
    u = ss(t / D); z = 1.2 + .08 * u; y0 = G + 20; cam(c, z, 560, hy(z, y0 - 900, 620)); bg(c, "bhor", p_bhor, -30 * u, 10)
    walk(c, "vishvamitra", 1100, 870, t, 0, 1.6, 1.04, -1, y0, n="talk", mood="happy", a1u=48, a1f=100)
    stand(c, "ram", "namaste", 250, T, 1.0, 1, y0, weapon=False, mood="happy", head=6 + 8 * ss((t - 1.4) / .5), lean=8 + 6 * ss((t - 1.4) / .5))
    petals(c, T, 10, 7811); vig(c)
def s_prasann(c, t, D, tk, T):
    """Vishvamitra, close, delighted: 'Ram, I am very pleased with you. Take these divine weapons!' then lifts his hand."""
    cut = D * .6
    if t < cut:
        u = ss(t / cut); z = 1.48 + .08 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "bhor", p_bhor, -20 * u, 10)
        front(c, "vishvamitra", 540 + 5 * sin(T * .8), y0, 1.04, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("VM", 0), mood="happy", shadow=False)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.22 + .06 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "bhor", p_bhor, 20 * u, 10)
        k = ss((q - .2) / .5); glow(c, 700, y0 - 760, 200 + 120 * k, (255, 230, 150), .6 * k)
        stand(c, "vishvamitra", "talk", 850, T, 1.04, -1, y0, weapon=False, talk=tk.get("VM", 0), mood="happy", a1u=50 + 70 * k, a1f=110 + 30 * k)
        stand(c, "ram", "namaste", 230, T, 1.0, 1, y0, weapon=False, mood="happy", head=10 + 4 * sin(T * 1.5) - 14 * k)
    vig(c)
def s_astra(c, t, D, tk, T):
    """The weapons, one after another: discs of Dharma, Kala and Vishnu, shining spears, fire and wind circle Ram."""
    sx, sy = punchcam(t, [(i * .55 + .2, .35) for i in range(7)], amp=8); c.translate(sx, sy)
    u = ss(t / D); z = 1.3 + .14 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 660)); bg(c, "bhor", p_bhor, 30 * u, 10)
    c.drawPaint(fill((255, 200, 120), .2)); glow(c, 540, y0 - 470, 520, (255, 220, 150), .45)
    front(c, "ram", 540, y0, 1.02, T, sit=0, arms=("rest", "namaste", ss(t / .4)), mood="happy" if t > 1.5 else "n", shadow=False)
    orbit(c, T, 540, y0 - 470, 380, 300, 1, 7, t); vig(c)
def s_mantra(c, t, D, tk, T):
    """Facing the rising sun in the east, Vishvamitra raises his hands and gives Ram the secret mantras; Ram bows, listening."""
    u = ss(t / D); z = 1.16 + .08 * u; y0 = G + 30; cam(c, z, 520, hy(z, y0 - 900, 620)); bg(c, "poorv", p_poorv, -20 * u, 10)
    k = ss((t - .3) / .8)
    stand(c, "vishvamitra", "stand", 680, T, 1.04, 1, y0, weapon=False, mood="n", a1u=40 + 100 * k + 6 * sin(T * 2), a1f=120 + 40 * k, a2u=30 + 90 * k, a2f=110 + 30 * k, head=-10 * k)
    cut = D * .5
    if t > cut:
        q = t - cut
        for i in range(6):   # golden syllables of the mantra drifting from the sage to Ram (between them, at chest height)
            p = ((q * .6 + i / 6) % 1); x = 600 - 300 * p; y = y0 - 380 - 40 * sin(p * pi) + 14 * sin(T * 3 + i)
            c.drawCircle(x, y, 10, fill((255, 230, 140), .8 * sin(p * pi)))
    stand(c, "ram", "namaste", 200, T, 1.0, 1, y0, weapon=False, mood="n", head=14 + 3 * sin(T * 1.4), lean=12)
    vig(c)
def s_pragat(c, t, D, tk, T):
    """Ram, close, repeats the mantras with eyes on the light; a flash, and the radiant astra-devtas stand before him."""
    pr = .55; hit = D * .45
    sx, sy = punchcam(t, [(hit, .7)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.42 - .2 * ss((t - hit) / 1.0); y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 640 if t < hit else 700)); bg(c, "bhor", p_bhor, -30 * u, 10)
    k = ss((t - hit) / .6); c.drawPaint(fill((255, 210, 130), .1 + .2 * k))
    glow(c, 540, y0 - 470, 420 + 200 * k, (255, 220, 150), .3 + .3 * k)
    for i, (x, d) in enumerate(((170, 1), (910, -1))):
        devta(c, i + 1, x, y0 + 14, .92, T, d, a=ss((t - hit - i * .2) / .5), lean=bow_lean(t, hit + .4, 10))
    front(c, "ram", 540, y0, 1.02, T, sit=0, arms="namaste", talk=.25 * abs(sin(T * 6)) * (1 - k), mood="n" if t < hit else "happy", shadow=False)
    flash(c, t, hit, .6, (255, 245, 220)); vig(c)
def s_sevak(c, t, D, tk, T):
    """The astra-devtas, close, bow with joined palms: 'Prince of Raghu, we are your servants; we will obey every command.'"""
    u = ss(t / D); z = 1.16 + .06 * u; y0 = G + 20; cam(c, z, 580, hy(z, y0 - 900, 640)); bg(c, "bhor", p_bhor, 30 * u, 10)
    c.drawPaint(fill((255, 220, 150), .14)); glow(c, 720, y0 - 500, 460, (255, 225, 160), .4)
    devta(c, 2, 930, y0 - 4, .9, T, -1, lean=bow_lean(t, .3, 8))
    devta(c, 1, 720, y0 + 10, 1.0, T, -1, n="talk", talk=tk.get("AD", 0), a1u=50, a1f=118, lean=4 + 6 * ss((t - D * .7) / .5))
    stand(c, "ram", "stand", 240, T, 1.0, 1, y0 + 10, weapon=False, mood="happy", a1u=24, a1f=60, head=6 * sin(T * 1.3))
    petals(c, T, 10, 7861); vig(c)
def s_yaad(c, t, D, tk, T):
    """Ram, close, blesses them: 'Come and serve me when I call you.' The devtas bow and dissolve into light around him."""
    u = ss(t / D); z = 1.26 + .06 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "bhor", p_bhor, -20 * u, 10)
    k = ss((t - D * .62) / .9)
    for i, x in ((2, 980), (1, 830)):
        devta(c, i, x, y0 + 10, .94, T, -1, a=1 - k, lean=bow_lean(t, .2, 6) + 6 * ss((t - D * .5) / .4))
    if k > 0: sparks(c, T, 300, y0 - 470, 18, .9 * min(1, k * 2) * (1 - ss((t - D + .4) / .4)), 7871, (255, 236, 170), 420 - 120 * k)
    stand(c, "ram", "talk", 300, T, 1.04, 1, y0, weapon=False, talk=tk.get("RM", 0), mood="happy", a1u=56 + 14 * ss((t - .3) / .4), a1f=100)
    vig(c)
def s_chalo(c, t, D, tk, T):
    """Ram bows to the sage ('Let us go on, Gurudev'), and the two walk on through the blooming forest."""
    u = ss(t / D); z = 1.14 + .04 * u; y0 = G + 30; cam(c, z, 540 + 140 * ss((t - 1.6) / (D - 1.6)), hy(z, y0 - 900, 640)); bg(c, "khila", p_khila, -40 * u, -100)
    w0 = 1.6
    if t < w0:
        stand(c, "vishvamitra", "stand", 780, T, 1.04, -1, y0, weapon=False, mood="happy", a1u=30 + 30 * ss((t - .5) / .4), a1f=90, head=6)
        stand(c, "ram", "namaste", 300, T, 1.0, 1, y0, weapon=False, mood="happy", head=10 + 6 * ss(t / .4), lean=10 + 6 * ss(t / .4))
    else:
        walk(c, "vishvamitra", 780, 1080, t, w0 + .1, D, 1.04, 1, y0, mood="happy")
        walk(c, "ram", 300, 600, t, w0, D, 1.0, 1, y0, mood="happy", weapon=False)
    petals(c, T, 20, 7881); vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 28, the use of the weapons): Vishvamitra guides Ram's aim; a golden disc gathers on Ram's arrow."""
    u = ss(t / D); z = 1.2 + .06 * u; y0 = G + 30; cam(c, z, 600, hy(z, y0 - 900, 640)); bg(c, "poorv", p_poorv, -30 * u)
    k = ss((t - .2) / .5); v = {q: POSE["hero"][q] + (AIM[q] - POSE["hero"][q]) * k for q in AIM}
    stand(c, "vishvamitra", "point", 260, T, 1.02, 1, y0, weapon=False, mood="happy", a1u=80 + 6 * sin(T * 3), head=-4)
    stand(c, "ram", "hero", 570, T, 1.04, 1, y0, weapon=True, mood="n", **v)
    bx, by = tip(570, y0, 1.04); chakra(c, bx + 40, by, 30 + 20 * ss((t - .6) / .8), T, (255, 210, 80), ss((t - .5) / .5))
    petals(c, T, 16, 7891); vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz"); RM = (M, "+0%", "+4Hz"); AD = (M, "-6%", "-8Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+6Hz"), "सोचो, देवताओं के अस्त्र खुद राम के आगे हाथ जोड़कर क्यों खड़े हो गए?", "Socho, devtaon ke *astra* khud Ram ke aage *haath jodkar* kyon khade ho gaye?", pad=.12),
 L("subah", "N", (S, "+6%", "+2Hz"), "ताड़का वध की अगली सुबह, विश्वामित्र मुस्कुराकर बोले,", "Tadka vadh ki agli *subah*, *Vishwamitra* muskuraakar bole,", pad=.1),
 L("prasann", "VM", (M, "+0%", "-16Hz"), "राम, मैं तुमसे प्रसन्न हूँ! ये दिव्य अस्त्र लो। इनसे देव, असुर, नाग, सब हारेंगे!", "Ram, main tumse *prasann* hoon! Ye *divya astra* lo. Inse dev, asur, naag, sab haarenge!", pad=.15),
 L("astra", "N", (S, "+12%", "+2Hz"), "धर्म चक्र, काल चक्र, विष्णु चक्र, ब्रह्मशिर, आग्नेय, वायव्य... एक के बाद एक!", "*Dharm chakra*, Kaal chakra, Vishnu chakra, *Brahmashir*, Agneya, Vayavya... ek ke baad ek!", pad=.2),
 L("mantra", "N", (S, "-6%", "-2Hz"), "फिर मुनि ने पूर्व की ओर मुख किया, और राम को वे मंत्र दिए, जो देवता भी नहीं जानते।", "Phir muni ne *poorv* ki or mukh kiya, aur Ram ko woh *mantra* diye, jo devta bhi nahi jaante.", pad=.2),
 L("pragat", "N", (S, "-10%", "+0Hz"), "राम ने मंत्र दोहराए, और हर अस्त्र के देवता साक्षात प्रकट हो गए!", "Ram ne mantra dohraaye, aur har astra ke *devta* saakshaat *prakat* ho gaye!", pad=.2, pre=.5),
 L("sevak", "AD", AD, "रघुकुल के राजकुमार, हम आपके सेवक हैं। आपकी हर आज्ञा मानेंगे!", "Raghukul ke rajkumar, hum aapke *sevak* hain. Aapki har *aagya* maanenge!", pad=.2),
 L("yaad", "RM", (M, "-4%", "+4Hz"), "जब मैं तुम्हें याद करूँ, तब आकर मेरी सेवा करना।", "Jab main tumhe *yaad* karoon, tab aakar meri *seva* karna.", pad=.2),
 L("chalo", "N", (S, "+0%", "+2Hz"), "फिर राम ने मुनि को प्रणाम किया: चलिए गुरुदेव, आगे चलें।", "Phir Ram ne muni ko *pranaam* kiya: 'Chaliye Gurudev, *aage* chalein.'", pad=.2),
 L("end", "N", (S, "+6%", "+6Hz"), "अगले भाग में: राम सीखेंगे इन अस्त्रों का प्रयोग!", "Agle bhaag mein: Ram seekhenge in *astron* ka *prayog*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=1, subah=0, prasann=1, astra=2, mantra=0, pragat=2, sevak=1, yaad=0, chalo=0, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .12), (98, .08), (130.8, .06)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(78)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .24
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .42 if k % 8 == 0 else .3)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .12)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .2, au.bell(523, 2.6), .16); au.add(f, s + .8, au.bell(784, 2.4), .12)
        if n == "prasann": au.add(f, s + D * .6 + .2, au.bell(659, 2.4), .12)
        if n == "astra":
            for i in range(7): au.add(f, s + i * .55 + .1, au.bell(392 * 2 ** (i / 12 * 2), 1.4), .12); wh(s + i * .55, .12, .3)
        if n == "mantra": au.add(f, s + .3, au.bell(262, 3.0), .14); au.add(f, s + D * .5, au.bell(392, 3.0), .1)
        if n == "pragat": wh(s + D * .45 - .3, .25, .4); au.add(f, s + D * .45, boom(1.4), .4); au.add(f, s + D * .45 + .1, au.bell(784, 3.0), .16)
        if n == "sevak": au.add(f, s + .3, au.bell(523, 2.6), .1)
        if n == "yaad": wh(s + D * .62, .18, .9); au.add(f, s + D * .62 + .2, au.bell(1046, 2.4), .1)
        if n == "chalo": au.add(f, s + .3, au.bell(659, 2.4), .1)
        if n == "end": au.add(f, s + .3, au.bell(659, 2.6), .14); wh(s + .8, .15, .5)
if __name__ == "__main__": run("bhaag078", LINES, SH, ("RAMAYAN  |  BHAAG 78", "RAM KE DIVYA ASTRA"), mus, fx)
