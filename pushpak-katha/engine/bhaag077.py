"""Ramayan bhaag 77 (Baal kaand, sarg 26): Ram accepts Vishvamitra's command and twangs his bow; the forest shakes and
Tadka runs at the sound in rage. Ram to Lakshman: "it is not proper to take a woman's life; I will only stop her from
moving." Tadka raises a cloud of dust and rains rocks by magic; the brothers wound her (the chapter: hands, nose and
ears; told here only as "ghayal", family-safe); she takes many forms, vanishes and rains rocks from hiding.
Vishvamitra: "Enough mercy, evening is near and at dusk rakshasas are hard to subdue; slay her now." He points out
the hidden yakshini; Ram looses arrows that follow sound; she comes roaring, Ram's arrow pierces her heart and she
falls. Indra and the gods cry "Well done, Ram!", ask Vishvamitra to give Ram the weapons of Krishashva; the forest,
freed from the curse, blooms like Chitraratha's garden.
Script: scripts/077.md. Ram, Lakshman, Vishvamitra, Tadka, Indra from the cast (unchanged). No new characters.
    python engine/bhaag077.py preview   -> out/preview_bhaag077.jpg
    python engine/bhaag077.py           -> out/sample_bhaag077.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree, live
import factory as fa
from front import front, turn
from bhaag001 import petals
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag073 import flash
from bhaag075 import p_van, leaves, birds, eyes_dark, fade_bg
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Ram", "Lakshman", "Tadka", "Indra"):
    rig.CAST[n.lower()] = fa.make(BY[n])

# ---------------- places, painted once
def p_saanjh(c):
    """Tadka's forest as evening falls: a blood-orange sky low behind the black twisted trunks, long purple mist."""
    r = random.Random(7711); wgrad(c, [(0, (40, 20, 50)), (.45, (200, 80, 50)), (.62, (250, 160, 70)), (1, (40, 26, 30))], -320, H + 320)
    c.drawCircle(780, 1050, 130, fill((255, 200, 120), .9))
    for i in range(14):
        x = -320 + i * 125 + r.uniform(-30, 30); h = r.uniform(700, 1150); w = 26
        c.drawPath(poly([(x - w, 1320), (x - w * .4, 1320 - h), (x + w * .4, 1320 - h), (x + w, 1320)]), fill((30, 16, 26)))
        for j in range(4):
            y = 1320 - h * r.uniform(.4, .95); d = r.choice([-1, 1])
            c.drawPath(smooth([(x, y), (x + d * 90, y - 70), (x + d * 170, y - 40), (x + d * 210, y - 90)], False), line((30, 16, 26), 10 - j * 2))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((36, 22, 28)))
    for i in range(12): c.drawOval(R(-400 + i * 140, 1250 + 20 * (i % 3), -400 + i * 140 + 420, 1330 + 20 * (i % 3)), fill((150, 80, 120), .16))
def p_khila(c):
    """The same forest freed from the curse: green trees full of champa, ashoka and mango blossoms, soft gold light."""
    r = random.Random(7712); wgrad(c, [(0, (120, 170, 230)), (.5, (255, 228, 190)), (1, (190, 210, 130))], -320, H + 320)
    cloudbank(c, r, 5, 220, 600, (255, 250, 240), .55, .7, 1.3)
    for i in range(16): tree(c, -320 + i * 110 + r.uniform(-20, 20), 1300, r.uniform(380, 560), r, r.choice([(80, 150, 70), (60, 130, 60), (100, 160, 70)]))
    for i in range(160): x, y = r.uniform(-300, 1380), r.uniform(600, 1200); c.drawCircle(x, y, r.uniform(7, 13), fill(r.choice([(255, 200, 60), (250, 120, 90), (255, 240, 200), (240, 90, 60)]), .9))
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((120, 170, 80)))
    for i in range(60): x, y = r.uniform(-300, 1380), r.uniform(1320, 2200); c.drawCircle(x, y, r.uniform(6, 11), fill(r.choice([(255, 210, 80), (250, 140, 160), (255, 255, 255)])))

# ---------------- things
G = GY + 40
AIM = dict(a1u=90, a1f=90, a2u=80, a2f=170)          # bow arm straight forward, string hand pulled back to the cheek
def tip(x, y, s, d=1): return x + d * 228 * s, y - 478 * s    # where the arrow leaves the bow (side view, AIM pose)
def arrow(c, x0, y0, x1, y1, u, gold=False):
    """An arrow flying from x0, y0 to x1, y1 (u = 0..1), with a short light trail."""
    if not 0 <= u <= 1: return
    x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; L = math.hypot(x1 - x0, y1 - y0) or 1; ux, uy = (x1 - x0) / L, (y1 - y0) / L
    c.drawLine(x - ux * 320, y - uy * 320, x - ux * 150, y - uy * 150, line((255, 230, 160) if gold else (230, 230, 255), 10, .35))
    c.drawLine(x - ux * 150, y - uy * 150, x, y, line(INK, 11)); c.drawLine(x - ux * 150, y - uy * 150, x, y, line((200, 150, 90), 6))
    c.drawPath(poly([(x - uy * 16, y + ux * 16), (x + ux * 40, y + uy * 40), (x + uy * 16, y - ux * 16)]), fill((230, 230, 240)))
    for k in (-1, 1): c.drawLine(x - ux * 150, y - uy * 150, x - ux * 180 + k * uy * 18, y - uy * 180 - k * ux * 18, line((220, 60, 50), 6))
def rockrain(c, T, a, x0, x1, n, seed, y1=1500):
    """Magic rocks falling from the sky (never on a face: they land on the ground between people)."""
    if a <= 0: return
    r = random.Random(seed)
    for i in range(n):
        q = (T * r.uniform(.6, .9) + r.random()) % 1; x = r.uniform(x0, x1) - 120 * q; y = -200 + (y1 + 200) * q * q; s = r.uniform(26, 46)
        c.save(); c.translate(x, y); c.rotate(T * 90 + i * 40)
        c.drawPath(poly([(-s, 0), (-s * .3, -s * .9), (s * .8, -s * .5), (s, s * .3), (0, s * .9)]), fill((90, 74, 70), a)); c.restore()
        c.drawLine(x + 30, y - 120, x + 6, y - 20, line((200, 180, 160), 6, .25 * a))
def dustcloud(c, T, a, x, y, w, seed, rgb=(150, 120, 90)):
    """A thick rolling cloud of dust raised by magic."""
    if a <= 0: return
    r = random.Random(seed)
    for i in range(26):
        px = x + r.uniform(-w, w) + 40 * sin(T * r.uniform(.6, 1.2) + i); py = y - r.uniform(0, w * 1.1) + 20 * sin(T * .8 + i)
        c.drawCircle(px, py, r.uniform(90, 180), fill(mix(rgb, (70, 50, 50), r.uniform(0, .4)), .22 * a))
def ring(c, x, y, t, rgb=(255, 230, 170)):
    """The sound of the bow-string spreading out (one ring around the bow, fading)."""
    for k in range(3):
        u = (t - k * .18) / .9
        if 0 <= u <= 1: c.drawCircle(x, y, 60 + 700 * u, line(rgb, 18 * (1 - u) + 2, .7 * (1 - u)))
def fade(c, a, draw):
    if a <= 0: return
    if a >= 1: draw(); return
    c.saveLayerAlpha(None, int(255 * a)); draw(); c.restore()
def sparks(c, T, x, y, n, a, seed, rgb=(255, 230, 150), r0=260):
    """Small sparks circling around a person (never on the face)."""
    r = random.Random(seed)
    for i in range(n):
        q = T * r.uniform(.4, .8) + r.random() * 6.3; rr = r0 * r.uniform(.8, 1.2)
        c.drawCircle(x + cos(q) * rr, y + sin(q) * rr * .9, r.uniform(4, 9), fill(rgb, a * (.5 + .5 * sin(T * 3 + i))))
def roar_arms(k, T): return dict(lean=6 + 6 * k, a1u=30 + (100 + 10 * sin(T * 5)) * k, a1f=60 + 110 * k, a2u=30 + 85 * k, a2f=60 + 90 * k)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Tadka, huge, facing us in the dark forest, flickering in and out of sight by magic; rocks rain behind her."""
    sx, sy = punchcam(t, [(1.2, .6)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.5 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 960, 600)); bg(c, "van", p_van, 30 * u)
    c.drawPaint(fill((90, 10, 30), .22)); rockrain(c, T, .8, -100, 1200, 8, 7701, G - 80)
    dustcloud(c, T, .5, 540, y0 - 200, 560, 7702); glow(c, 540, y0 - 520, 560, (230, 60, 30), .45)
    a = .5 + .5 * (.5 + .5 * sin(T * 4.2)) ** 1.5 if t > .8 else 1.
    fade(c, a, lambda: front(c, "tadka", 540 + 18 * sin(T * 1.7), y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .2) / .5)),
                             talk=.5 * abs(sin(T * 5)) * ss((t - .4) / .3), mood="angry", shadow=False))
    leaves(c, T, 16, .8, 7703); vig(c)
def s_tankaar(c, t, D, tk, T):
    """Ram, close, twangs his bow: the sound spreads, birds flee; cut: huge Tadka roars and runs towards the sound."""
    cut = D * .5
    if t < cut:
        u = ss(t / cut); z = 1.4 + .1 * u; y0 = G + 20; cam(c, z, 520, hy(z, y0 - 900, 640)); bg(c, "van", p_van, -30 * u, 10)
        eyes_dark(c, T, .6, 7711, 4); k = ss((t - .2) / .4); pl = ss((t - .7) / .1) - ss((t - .8) / .2)
        v = {q: POSE["hero"][q] + (AIM[q] - POSE["hero"][q]) * k for q in AIM}; v["a2f"] -= 30 * pl
        stand(c, "ram", "hero", 380, T, 1.05, 1, y0, weapon=True, mood="angry", **v)
        bx, by = tip(380, y0, 1.05); ring(c, bx - 20, by, t - .8); birds(c, T, max(0, t - .8), .9, 7712, 9)
    else:
        q = t - cut; sx, sy = punchcam(q, [(.3, .6), (.9, .5)], amp=14); c.translate(sx, sy)
        u = ss(q / (D - cut)); z = 1.12 + .08 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 1000, 560)); bg(c, "van", p_van, 30 * u, 6 * sin(T * 9))
        c.drawPaint(fill((90, 10, 10), .2)); x = 780 - 300 * ss(q / (D - cut)); bob = abs(sin(T * 8)) * 16
        stand(c, "tadka", "run", x, T, 1.12, -1, y0 - bob, weapon=False, mood="angry", a1u=60 + 50 * sin(T * 8), a1f=120)
        leaves(c, T, 20, .9, 7713); birds(c, T, q + 1, .8, 7714, 6)
    vig(c)
def s_stri(c, t, D, tk, T):
    """Ram turns to Lakshman: 'She is a woman, it is not right to kill her; I will only stop her.' Lakshman listens, nods."""
    u = ss(t / D); z = 1.06 + .08 * u; y0 = G + 20; cam(c, z, 560, hy(z, y0 - 900, 600)); bg(c, "van", p_van, -20 * u, 10)
    eyes_dark(c, T, .5, 7721, 4)
    stand(c, "lakshman", "stand", 880, T, 1.0, -1, y0, weapon=True, mood="angry" if t < D * .4 else "n",
          head=4 + 7 * ss((t - D * .55) / .3) * (.5 + .5 * sin(T * 3)))
    turn(c, 300, ss((t - .2) / .3),
         lambda: front(c, "ram", 300, y0, 1.02, T, sit=0, arms="rest", mood="angry", shadow=False),
         lambda: stand(c, "ram", "talk", 300, T, 1.02, 1, y0, weapon=True, talk=tk.get("RM", 0), mood="n", a1u=50, a1f=110))
    leaves(c, T, 10, .7, 7722); vig(c)
def s_maya(c, t, D, tk, T):
    """Tadka's magic: a thick cloud of dust rolls in, rocks rain down; the brothers stand on guard, bows up."""
    sx, sy = punchcam(t, [(.5, .5), (1.4, .7), (2.3, .5)], amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.0 + .06 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 1000, 560)); bg(c, "van", p_van, 20 * u)
    k = ss(t / 1.2); c.drawPaint(fill((120, 90, 60), .25 * k))
    fade(c, .5 * (1 - k * .6), lambda: stand(c, "tadka", "roar", 860, T, 1.1, -1, y0 - 20, weapon=False, mood="angry", **roar_arms(1, T)))
    dustcloud(c, T, k, 760, y0 + 40, 600, 7731)
    stand(c, "lakshman", "block", 220, T, .98, 1, y0, weapon=True, mood="angry", head=-6 + 4 * sin(T * 3))
    stand(c, "ram", "guard", 520, T, 1.02, 1, y0, weapon=True, mood="angry", head=-8 * ss((t - .6) / .3) + 4 * sin(T * 2.4))
    rockrain(c, T, ss((t - .4) / .4), 600, 1300, 12, 7732, y0)
    vig(c)
def s_gaayab(c, t, D, tk, T):
    """Ram shoots, Tadka is struck and staggers; then she fades away into nothing, and rocks fall from empty air."""
    sx, sy = punchcam(t, [(.85, .8)], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.0 + .06 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 1000, 560)); bg(c, "van", p_van, -20 * u)
    k = ss((t - .1) / .3); stand(c, "ram", "hero", 220, T, 1.02, 1, y0, weapon=True, mood="angry",
                                **{q: POSE["hero"][q] + (AIM[q] - POSE["hero"][q]) * k * (1 - ss((t - 1.6) / .4)) for q in AIM},
                                head=-6 * sin(T * 1.6) * ss((t - 2.2) / .4))
    bx, by = tip(220, y0, 1.02); arrow(c, bx, by, 740, y0 - 520, (t - .55) / .3)
    hit = t > .85; vis = 1 - ss((t - 1.6) / .9)
    flash(c, t, .87, .4, (255, 230, 200))
    if vis > 0:
        jit = 20 * sin(T * 30) * ss((t - 1.5) / .3)
        fade(c, vis, lambda: stand(c, "tadka", "hit" if hit else "roar", 800 + jit + (40 * ss((t - .85) / .3) if hit else 0), T, 1.15, -1, y0, weapon=False,
                                  mood="angry", **({} if hit else roar_arms(1, T))))
    if t > 1.8: sparks(c, T, 800, y0 - 500, 12, .7 * (1 - ss((t - 2.6) / .6)), 7741, (190, 150, 230), 300)
    rockrain(c, T, ss((t - 2.2) / .4), 450, 1200, 10, 7742, y0)
    vig(c)
def s_saanjh(c, t, D, tk, T):
    """Evening falls. Vishvamitra, close and urgent: 'No more mercy, at dusk rakshasas grow strong. Slay her!'"""
    cut = D * .72
    sx, sy = punchcam(t, [(cut + .1, .5)], amp=10); c.translate(sx, sy)
    if t < cut:
        u = ss(t / cut); z = 1.48 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 620)); bg(c, "saanjh", p_saanjh, -20 * u, 10)
        front(c, "vishvamitra", 540 + 5 * sin(T * .8), y0, 1.04, T, sit=0, arms=("rest", "talk", ss(t / .4)), talk=tk.get("VM", 0), mood="angry", shadow=False)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.24 + .06 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "saanjh", p_saanjh, 20 * u, 10)
        stand(c, "vishvamitra", "point", 260, T, 1.02, 1, y0, weapon=False, talk=tk.get("VM", 0), mood="angry", a1u=82 + 6 * sin(T * 4))
        stand(c, "ram", "guard", 720, T, 1.0, 1, y0, weapon=True, mood="angry", head=-6 + 10 * ss((q - .3) / .3))
    leaves(c, T, 10, .7, 7751); vig(c)
def s_shabd(c, t, D, tk, T):
    """Vishvamitra points into the dark; Ram, close, listens, aims at the sound and looses arrow after arrow into the trees."""
    cut = D * .3
    if t < cut:
        u = ss(t / cut); z = 1.3 + .08 * u; y0 = G + 30; cam(c, z, 600, hy(z, y0 - 900, 640)); bg(c, "saanjh", p_saanjh, -20 * u, 10)
        stand(c, "vishvamitra", "point", 380, T, 1.04, 1, y0, weapon=False, mood="angry", a1u=84 + 4 * sin(T * 5), head=-4)
        dustcloud(c, T, .7, 950, y0 - 100, 300, 7761, (90, 60, 90))
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.42 + .1 * u; y0 = G + 20; cam(c, z, 520, hy(z, y0 - 900, 640)); bg(c, "saanjh", p_saanjh, 20 * u, 10)
        k = ss(q / .4); v = {a: POSE["hero"][a] + (AIM[a] - POSE["hero"][a]) * k for a in AIM}
        n = int(max(0, q - .9) / .7); ph = (max(0, q - .9) % .7); v["a2f"] -= 30 * (ss(ph / .08) - ss((ph - .1) / .2)) * (q > .9)
        glow(c, 380, y0 - 480, 460, (255, 210, 140), .3 * k)
        stand(c, "ram", "hero", 380, T, 1.05, 1, y0, weapon=True, mood="n" if q < .9 else "angry", head=4 * sin(T * 1.3), **v)
        bx, by = tip(380, y0, 1.05)
        for i in range(4): arrow(c, bx, by, 1500, by - 60 + i * 50, ((q - .9 - i * .7) / .35), gold=True)
        dustcloud(c, T, .6, 1000, y0 - 100, 260, 7762, (90, 60, 90))
    vig(c)
def s_vadh(c, t, D, tk, T):
    """The payoff: Tadka bursts out roaring and charges; Ram's arrow strikes her (a flash, no wound shown); she falls."""
    hit = D * .42
    sx, sy = punchcam(t, [(hit, 1.0), (hit + 1.0, .8)], amp=18); c.translate(sx, sy)
    u = ss(t / D); z = 1.0 + .08 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 1000, 560)); bg(c, "saanjh", p_saanjh, 20 * u)
    stand(c, "ram", "hero", 200, T, 1.02, 1, y0, weapon=True, mood="angry", **{a: AIM[a] - (AIM[a] - POSE["hero"][a]) * ss((t - hit - .6) / .5) for a in AIM})
    bx, by = tip(200, y0, 1.02); x = 1000 - 300 * ss(t / hit)
    arrow(c, bx, by, x - 80, by + 40, (t - hit + .22) / .22, gold=True)
    flash(c, t, hit, .55, (255, 240, 210))
    if t < hit:
        bob = abs(sin(T * 8)) * 16; fade(c, ss(t / .3), lambda: stand(c, "tadka", "run", x, T, 1.15, -1, y0 - bob, weapon=False, mood="angry", a1u=120, a1f=150, a2u=100, a2f=150))
    else:
        f = ss((t - hit - .3) / .7); v = {q: POSE["hit"][q] + (POSE["down"][q] - POSE["hit"][q]) * f for q in BASE if q != "x"}
        stand(c, "tadka", "hit", x + 60 * ss((t - hit) / .8), T, 1.15, -1, y0, weapon=False, mood="sad", **v)
        dust(c, x - 100, y0, t - hit - 1.0, 16, 420, (90, 70, 70), 7771)
    vig(c)
def s_devta(c, t, D, tk, T):
    """Indra, in golden clouds, joins his hands in praise of Ram; cut: the forest blooms, Vishvamitra blesses a bowing Ram."""
    cut = D * .38
    if t < cut:
        u = ss(t / cut); z = 1.3 + .08 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "khila", p_khila, -20 * u, -200)
        c.drawPaint(fill((255, 220, 150), .35)); glow(c, 540, y0 - 480, 520, (255, 220, 140), .5 * ss(t / .5))
        front(c, "indra", 540, y0 + 8 * sin(T * 1.5), 1.04, T, sit=0, arms=("rest", "namaste", ss((t - .2) / .5)), mood="happy", shadow=False)
        cloudbank(c, random.Random(7781), 7, y0 - 40, y0 + 120, (255, 244, 220), .95, .9, 1.3)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.1 + .08 * u; y0 = G + 40; cam(c, z, 540, hy(z, y0 - 1000, 640)); bg(c, "saanjh", p_saanjh, -20 * u)
        k = ss((q - .1) / 1.6); fade_bg(c, k, "khila", p_khila, -20 * u)
        stand(c, "ram", "namaste", 300, T, 1.0, 1, y0, weapon=False, mood="happy", head=12 + 4 * sin(T * 1.4), lean=8 + 4 * ss((q - 1.5) / .5))
        stand(c, "vishvamitra", "talk", 760, T, 1.02, -1, y0, weapon=False, mood="happy", a1u=60 + 20 * ss((q - 1.2) / .5), a1f=110 + 10 * sin(T * 2))
        petals(c, T, int(40 * k), 7782)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 27): in the blossoming forest Vishvamitra raises his hand; glowing divine weapons circle a bowing Ram."""
    u = ss(t / D); z = 1.12 + .06 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 900, 640)); bg(c, "khila", p_khila, -30 * u)
    stand(c, "vishvamitra", "point", 800, T, 1.04, -1, y0, weapon=False, mood="happy", a1u=110 + 10 * sin(T * 2), a1f=120)
    k = ss((t - .3) / .8); r = random.Random(7791)
    for i in range(6):
        q = T * .8 + i * pi / 3; x = 300 + cos(q) * 330; y = y0 - 560 + sin(q) * 240
        c.save(); c.translate(x, y); c.rotate(40 + i * 25)
        c.drawLine(0, -70, 0, 70, line((255, 220, 120), 12, .9 * k)); c.drawPath(poly([(-16, -70), (0, -110), (16, -70)]), fill((255, 245, 210), k)); c.restore()
    stand(c, "ram", "namaste", 300, T, 1.02, 1, y0, weapon=False, mood="happy", head=12 + 4 * sin(T * 1.4))
    petals(c, T, 24, 7792); vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-4%", "-18Hz"); RM = (M, "+0%", "+4Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+14%", "+6Hz"), "जो दुश्मन दिखे ही नहीं, उसे राम कैसे मारते?", "Jo *dushman* dikhe hi nahi, use Ram *kaise* maarte?", pad=.12),
 L("tankaar", "N", (S, "+10%", "+0Hz"), "राम ने धनुष की टंकार की, तो क्रोध से भरी विशाल ताड़का गरजती हुई दौड़ी!", "Ram ne dhanush ki *tankaar* ki, to krodh se bhari vishaal *Tadka* garajti hui daudi!", pad=.15),
 L("stri", "RM", (M, "-4%", "+4Hz"), "लक्ष्मण, स्त्री के प्राण लेना उचित नहीं। मैं बस इसकी गति रोक दूँगा।", "Lakshman, *stri* ke praan lena uchit nahi. Main bas iski *gati* rok doonga.", pad=.15),
 L("maya", "N", (S, "+12%", "-2Hz"), "पर ताड़का ने माया से धूल का बादल उठाया, और पत्थरों की बारिश कर दी!", "Par Tadka ne *maaya* se dhool ka baadal uthaya, aur *pattharon ki baarish* kar di!", pad=.15),
 L("gaayab", "N", (S, "+8%", "+0Hz"), "घायल होकर ताड़का माया से गायब हो गई, और छिपकर पत्थर बरसाने लगी।", "*Ghayal* hokar Tadka maaya se *gaayab* ho gayi, aur chhipkar patthar barsaane lagi.", pad=.15),
 L("saanjh", "VM", (M, "+8%", "-22Hz"), "राम, अब दया नहीं! शाम को राक्षस और बलवान हो जाते हैं। इसे मारो!", "Ram, ab *daya* nahi! Shaam ko rakshas aur *balwan* ho jaate hain. Ise maaro!", pad=.15),
 L("shabd", "N", (S, "-4%", "-2Hz"), "मुनि ने जगह बताई, और राम ने शब्दवेधी बाण छोड़े, जो आवाज़ पर निशाना लगाते हैं!", "Muni ne jagah batayi, aur Ram ne *shabdvedhi baan* chhode, jo *awaaz* par nishana lagaate hain!", pad=.15, pre=.45),
 L("vadh", "N", (S, "+8%", "-4Hz"), "ताड़का गरजती हुई सामने आई, और राम का बाण उसके हृदय में लगा। वह गिर पड़ी!", "Tadka garajti hui saamne aayi, aur Ram ka baan uske *hriday* mein laga. Woh *gir padi*!", pad=.25),
 L("devta", "N", (S, "-8%", "+2Hz"), "इंद्र और देवता बोले, साधु राम! और शाप से मुक्त वन फूलों से खिल उठा।", "Indra aur devta bole, '*Saadhu, Ram!*' Aur shrap se mukt van *phoolon* se khil utha.", pad=.2),
 L("end", "N", (S, "+6%", "+6Hz"), "अगले भाग में: विश्वामित्र राम को देंगे दिव्य अस्त्र!", "Agle bhaag mein: Vishwamitra Ram ko denge *divya astra*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, tankaar=2, stri=1, maya=2, gaayab=2, saanjh=2, shabd=1, vadh=2, devta=0, end=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((49, .13), (73.4, .09), (98, .07)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [196, 220, 233, 294, 311, 392]; r = random.Random(77)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .22
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .5 if k % 8 == 0 else .38)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 480 * x) * np.exp(-x * 50), .16)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    rush = lambda t, g, d: au.add(f, t, au.band(au.noise(d), 120, 1800) * np.hanning(int(d * SR)), g)
    twang = lambda t, g: au.add(f, t, np.sin(2 * pi * 220 * au.tarr(1.2) * (1 + .02 * np.exp(-au.tarr(1.2) * 8))) * np.exp(-au.tarr(1.2) * 3.5), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .3, au.bell(330, 2.4), .14); au.add(f, s + 1.2, boom(1.2), .3)
        if n == "tankaar": twang(s + .8, .35); au.add(f, s + D * .5 + .3, boom(1.4), .38); rush(s + D * .5, .25, D * .45)
        if n == "stri": wh(s + .3, .12, .4)
        if n == "maya": rush(s + .2, .35, D * .9); [au.add(f, s + x, boom(.8), .25) for x in (.5, 1.4, 2.3)]
        if n == "gaayab": twang(s + .5, .25); wh(s + .55, .3, .3); au.add(f, s + .85, boom(1.0), .32); au.add(f, s + 1.7, au.bell(880, 2.0), .1)
        if n == "saanjh": au.add(f, s + .2, au.bell(262, 2.6), .12); au.add(f, s + D * .72 + .1, boom(1.0), .26)
        if n == "shabd":
            for i in range(4): x = s + D * .3 + .9 + i * .7; twang(x - .02, .2); wh(x, .28, .3)
        if n == "vadh": rush(s + .1, .3, D * .4); wh(s + D * .42 - .22, .35, .3); au.add(f, s + D * .42, boom(1.6), .5); au.add(f, s + D * .42 + 1.0, boom(1.2), .36)
        if n == "devta": au.add(f, s + .3, au.bell(523, 3.0), .16); au.add(f, s + 1.4, au.bell(659, 3.0), .14); au.add(f, s + 2.6, au.bell(784, 3.0), .12)
        if n == "end": au.add(f, s + .3, au.bell(659, 2.6), .14); wh(s + .8, .15, .5)
if __name__ == "__main__": run("bhaag077", LINES, SH, ("RAMAYAN  |  BHAAG 77", "TADKA VADH"), mus, fx)
