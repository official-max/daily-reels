"""Ramayan bhaag 49 (Uttar kaand, sarg 36, second half): filled with power by the boons and with the temerity natural to
him, Hanuman was like the overflowing ocean. He began to make trouble in the hermitages of the great Rishis, scattering
the spoons, jars, sacrificial fires and heaps of bark, overturning and shattering them. Knowing whence his power came,
the Rishis bore with him; despite the warnings of his sire Kesharin he exceeded all bounds. Then the Rishis of the line
of Bhrigu and Angiras, indignant but not giving rein to their full anger, cursed him: "Since, in the knowledge of your
power, you harass us, you shall be unaware of it for a long time; when it is remembered by you, you shall wield it."
The knowledge of his powers was taken from him, and he ranged the forests in a placid mood. When the quarrel between
Bali and Sugriva arose, Hanuman, because of the curse, was unaware of his powers, and Sugriva did not call them to mind.
(Next, sarg 37b: the birth of Vali and Sugriv.)
Script: scripts/049.md. Bal Hanuman, Hanuman, Sugriv, Vali from cast/ramayan.json (unchanged). Rishis: fa.auto. 60 fps.
    python engine/bhaag049.py preview   -> out/preview_bhaag049.jpg
    python engine/bhaag049.py           -> out/sample_bhaag049.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front, turn
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag046 import leaves, winds
from bhaag048 import kalash
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Hanuman", "Sugriv", "Vali"): rig.CAST[n.lower()] = fa.make(BY[n])
BAL = fa.make(BY["Bal Hanuman"]); BAL["hs"] = 1.5; BAL["bulk"] = .84      # a child: big head on a small body (as in bhaag 46-48)
rig.CAST["bal"] = BAL
RISHI = fa.make(fa.auto("rishi", 4901, CASTF, "rishi49a")); RISHI["weapon"] = None; rig.CAST["rishi"] = RISHI
RISHI2 = fa.make(fa.auto("rishi", 4902, CASTF + [RISHI["spec"]], "rishi49b")); RISHI2["weapon"] = None; rig.CAST["rishi2"] = RISHI2

# ---------------- places, painted once (all new)
def p_tej(c):
    """Golden light over the hills: rays from behind (hook)."""
    r = random.Random(4901); wgrad(c, [(0, (120, 60, 90)), (.45, (250, 160, 90)), (.8, (255, 220, 150)), (1, (240, 200, 140))], -320, H + 320)
    for i in range(14):
        a = -pi / 2 + (i - 6.5) * .2; c.drawPath(poly([(540, 1100), (540 + cos(a - .05) * 2400, 1100 + sin(a - .05) * 2400), (540 + cos(a + .05) * 2400, 1100 + sin(a + .05) * 2400)]), fill((255, 240, 200), .18))
    mountains(c, r, 1250, 260, (170, 110, 100), False); mountains(c, r, 1380, 180, (130, 86, 80), False)
    c.drawRect(R(-320, 1440, W + 320, H + 320), fill((150, 100, 80)))
def p_saagar(c):
    """The sea shore: blue sea to the horizon, sand in front, palms at the sides."""
    r = random.Random(4902); wgrad(c, [(0, (60, 130, 210)), (.5, (170, 215, 245)), (1, (220, 240, 250))], -320, 1000)
    cloudbank(c, r, 8, 200, 600, (255, 255, 255), .7, .8, 1.4)
    wgrad(c, [(0, (40, 110, 170)), (1, (70, 160, 200))], 1000, 1420); c.drawRect(R(-320, 1000, W + 320, 1006), fill((230, 245, 255), .8))
    c.drawRect(R(-320, 1420, W + 320, H + 320), fill((236, 210, 160)))
    for x, d in ((-120, 1), (1200, -1)):
        c.drawPath(smooth([(x, 1500), (x + 30 * d, 1100), (x + 90 * d, 760)], False), line((120, 84, 50), 36))
        for q in range(6): a = q / 6 * pi * 1.2 - .1; c.drawPath(smooth([(x + 90 * d, 760), (x + 90 * d + cos(a) * 150 * d, 730 - sin(a) * 90), (x + 90 * d + cos(a) * 260 * d, 790 - sin(a) * 40)], False), line((50, 130, 70), 26))
def p_aashram(c):
    """A rishis' ashram: grass hut, bark cloth on a line, a yagya altar, a tulsi pot."""
    r = random.Random(4903); wgrad(c, [(0, (120, 180, 210)), (.6, (220, 228, 196)), (1, (180, 160, 120))], -320, H + 320)
    mountains(c, r, 1050, 200, (130, 170, 150), False)
    for x in (-160, 1240):
        c.drawLine(x, 1420, x, 620, line((100, 70, 50), 50))
        for q in range(5): c.drawCircle(x + (q - 2) * 80, 600 - (2 - abs(q - 2)) * 50, 140, fill((70, 140, 76)))
    shape(c, poly([(560, 1080), (800, 860), (1040, 1080)]), (200, 160, 90), 6); c.drawRect(R(600, 1080, 1000, 1420), fill((176, 136, 92)))
    c.drawRect(R(760, 1230, 860, 1420), fill((70, 50, 40)))
    c.drawLine(40, 1000, 520, 1020, line((90, 70, 50), 4))
    for i in range(4): c.drawRect(R(70 + i * 110, 1004 + i * 4, 150 + i * 110, 1130 + i * 4), fill((160, 110, 70)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((180, 156, 114)))
    for i in range(10): shape(c, oval(r.uniform(-300, 1380), r.uniform(1460, 2200), r.uniform(40, 100), r.uniform(12, 26)), (160, 136, 96), 3)
def p_vedi(c):
    """Close by the yagya altar: warm smoky air, a brick altar in the middle (fire drawn live)."""
    r = random.Random(4904); wgrad(c, [(0, (150, 120, 110)), (.6, (230, 200, 160)), (1, (170, 130, 100))], -320, H + 320)
    for x in (-60, 1140): c.drawLine(x, 1420, x, 500, line((110, 80, 60), 60))
    c.drawPath(smooth([(-320, 900), (200, 860), (540, 900), (900, 850), (1400, 900), (1400, 1420), (-320, 1420)]), fill((150, 170, 120)))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((190, 160, 120)))
    for i in range(3): shape(c, poly([(380 - i * 30, 1300 + i * 40), (700 + i * 30, 1300 + i * 40), (700 + i * 30, 1340 + i * 40), (380 - i * 30, 1340 + i * 40)]), (180, 90, 60), 4)
def p_van(c):
    """A calm deep forest: soft green light, tall trunks, light rays."""
    r = random.Random(4905); wgrad(c, [(0, (150, 200, 170)), (.6, (200, 230, 190)), (1, (110, 150, 100))], -320, H + 320)
    for i in range(9):
        x = r.uniform(-300, 1380); c.drawLine(x, 1420, x, -320, line(mix((90, 110, 80), (120, 140, 100), r.random()), r.uniform(40, 80)))
    for i in range(18): c.drawCircle(r.uniform(-300, 1380), r.uniform(-200, 500), r.uniform(120, 220), fill(mix((70, 130, 80), (100, 160, 90), r.random()), .9))
    for i in range(5): x = r.uniform(0, 1080); c.drawPath(poly([(x, -320), (x + 80, -320), (x + 340, 1420), (x + 180, 1420)]), fill((255, 255, 220), .12))
    c.drawRect(R(-320, 1400, W + 320, H + 320), fill((96, 140, 80)))
    for i in range(12): shape(c, oval(r.uniform(-300, 1380), r.uniform(1440, 2200), r.uniform(50, 110), r.uniform(16, 30)), (80, 126, 70), 3)
def p_kishk(c):
    """Rocky hills of the vanars under an evening sky."""
    r = random.Random(4906); wgrad(c, [(0, (70, 80, 150)), (.55, (240, 170, 120)), (1, (200, 140, 100))], -320, H + 320)
    mountains(c, r, 1100, 320, (150, 110, 100), False); mountains(c, r, 1260, 220, (120, 90, 84), False)
    shape(c, smooth([(-320, 1460), (200, 1380), (540, 1400), (900, 1370), (1400, 1450), (1400, H + 320), (-320, H + 320)]), (160, 120, 96), 6)
    for i in range(10): shape(c, oval(r.uniform(-300, 1380), r.uniform(1480, 2200), r.uniform(50, 130), r.uniform(20, 44)), (130, 100, 84), 4)

# ---------------- things
G = GY + 40
def B_(c, n, x, T, s, d, y, **k):
    """The child Hanuman (side view)."""
    k.setdefault("weapon", False); return stand(c, "bal", n, x, T, s, d, y, **k)
def fire(c, x, y, T, k=1., a=1.):
    """Yagya flames on the altar (live)."""
    for i in range(5):
        q = (i - 2) * 34 * k; h = (150 + 50 * sin(T * 9 + i * 1.7)) * k * (1 - abs(i - 2) * .18)
        c.drawPath(smooth([(x + q - 34 * k, y), (x + q - 16 * k, y - h * .5), (x + q + 6 * sin(T * 7 + i) * k, y - h), (x + q + 22 * k, y - h * .45), (x + q + 34 * k, y)]), fill(mix((255, 120, 40), (255, 220, 90), i % 2), .9 * a))
def sparks(c, x, y, T, t, n=18, a=1.):
    r = random.Random(4907)
    for i in range(n):
        k = (t * .8 + r.random()) % 1; ang = r.uniform(-2.6, -.5)
        c.drawCircle(x + cos(ang) * 420 * k, y + sin(ang) * 420 * k + 300 * k * k, 7 * (1 - k) + 2, fill((255, 200, 80), a * (1 - k)))
def bark(c, x, y, rot, s=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); shape(c, poly([(-40, -60), (40, -60), (40, 60), (-40, 60)]), (160, 110, 70), 4)
    for q in (-20, 0, 20): c.drawLine(q, -50, q, 50, line((120, 80, 50), 3))
    c.restore()
def sruva(c, x, y, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.drawLine(0, 0, 0, 130, line((150, 100, 60), 10)); shape(c, oval(0, 0, 26, 18), (170, 120, 70), 4); c.restore()
def waves(c, T, y=1420, a=.9):
    for i in range(4):
        yy = y - 30 * i - 10 * sin(T * 1.6 + i); c.drawPath(smooth([(x, yy + 14 * sin(x / 90 + T * 3 + i)) for x in range(-340, 1420, 120)], False), line((240, 250, 255), 10 - 2 * i, a * (1 - i * .2)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """The child Hanuman big in the golden light, in a proud hero pose: the strongest child of the world."""
    u = ss(t / D); z = 1.08 + .1 * u; cam(c, z, 540, hy(z, G - 860, 640)); bg(c, "tej", p_tej, 0, -40 * u)
    glow(c, 540, G - 300, 380 + 30 * sin(T * 2), (255, 230, 150), .45)
    leaves(c, T, 10, 4901)
    B_(c, "hero", 540, T, 1.2, 1, G + 30, mood="happy", head=-8 + 4 * sin(T * 2.4), a1u=100 + 8 * sin(T * 3), a1f=0, a2u=20, a2f=70, lean=-4 + 3 * sin(T * 1.6))
    vig(c)
def s_josh(c, t, D, tk, T):
    """On the sea shore the child leaps along with the waves, full of energy like the overflowing ocean."""
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 560, hy(z, G - 980, 560)); bg(c, "saagar", p_saagar, -60 * u)
    waves(c, T)
    ph = (t * 1.3) % 1; hop = sin(pi * ph)
    x = 260 + 520 * (t / D)
    B_(c, "leap" if hop > .2 else "crouch", x, T, 1.2, 1, G + 40 - 170 * hop, j=80 + 80 * hop, rot=-10 * hop, mood="happy", head=-12, a1u=120 if hop > .2 else -30, a1f=130 if hop > .2 else 0, a2u=100, a2f=120, shadow=hop < .2)
    if hop < .25: dust(c, x, G + 40, ph * 2, 8, 180, (230, 210, 170), 49)
    vig(c)
def s_upadrav(c, t, D, tk, T):
    """In the ashram: the child jumps in, kicks over the water pot, bark cloth and a sacrificial spoon fly."""
    u = ss(t / D); z = 1.1 + .06 * u; cam(c, z, 560, hy(z, G - 920, 540)); bg(c, "aashram", p_aashram, -40 * u)
    kick = ss((t - .7) / .5); k2 = ss((t - 1.9) / .6)
    kalash(c, 600 + 260 * kick, G + 30 - 160 * sin(pi * kick), 160 * kick, 1.5)
    kalash(c, 470, G + 40, 0, 1.4) if k2 <= 0 else kalash(c, 470 - 300 * k2, G + 40 - 200 * sin(pi * k2), -200 * k2, 1.4)
    for i in range(3):
        q = ss((t - .9 - i * .25) / .9); bark(c, 760 + 120 * i + 200 * q, G - 20 - 360 * sin(pi * q) * (1 - .2 * i), 300 * q * (1 if i % 2 else -1), 1.1)
    sruva(c, 880 - 160 * kick, G - 60 - 300 * sin(pi * kick), 400 * kick)
    if t < 1.9: B_(c, "leap" if 0 < kick < 1 else "stand", 300 + 140 * ss(t / 1.2), T, 1.15, 1, G + 40 - 120 * sin(pi * kick), j=60, mood="happy", head=-10 + 6 * sin(T * 5), a1u=90, a1f=120)
    else: B_(c, "leap", 440 - 40 * k2, T, 1.15, -1, G + 40 - 100 * sin(pi * k2), j=60, mood="happy", head=-14, a1u=130, a1f=150, a2u=100, a2f=120)
    vig(c)
def s_seema(c, t, D, tk, T):
    """A rishi bears it calmly, shaking his head; then by the yagya altar the child bounds about, sparks fly."""
    cut = D * .45
    if t < cut:
        u = ss(t / cut); z = 1.45 + .06 * u; cam(c, z, 520, hy(z, G - 700, 640)); bg(c, "aashram", p_aashram, -260 - 30 * u)
        stand(c, "rishi", "stand", 440, T, 1.15, 1, G + 20, mood="sad", head=6 * sin(T * 4.5), a1u=60 + 10 * sin(T * 2), a1f=100)
        B_(c, "leap", 860 + 30 * sin(T * 6), T, .9, -1, G + 20 - 90 * abs(sin(T * 5)), j=60, mood="happy", head=-10, a1u=130, a1f=150, shadow=False)
    else:
        t2 = t - cut; u = ss(t2 / (D - cut)); z = 1.12 + .08 * u; sx, sy = punchcam(t2, [(.4, .6)], 10); c.translate(sx, sy)
        cam(c, z, 560, hy(z, G - 940, 560)); bg(c, "vedi", p_vedi, -30 * u)
        fire(c, 540, G - 120, T, 1.2); sparks(c, 540, G - 220, T, t2, 20)
        hop = abs(sin(T * 4.4))
        B_(c, "leap", 330 + 40 * sin(T * 2), T, 1.15, 1, G + 40 - 120 * hop, j=60 + 60 * hop, mood="happy", head=-12, a1u=140, a1f=160, a2u=110, a2f=130, shadow=False)
        kalash(c, 860 + 60 * ss(t2 / .6), G + 30 - 40 * sin(pi * ss(t2 / .6)), 90 * ss(t2 / .6), 1.3)
    vig(c)
def s_krodh(c, t, D, tk, T):
    """Two rishis of the lines of Bhrigu and Angiras rise up in anger; the child stops and stares."""
    u = ss(t / D); z = 1.0 + .05 * u; cam(c, z, 520, hy(z, G - 700, 620)); bg(c, "aashram", p_aashram, -120 - 30 * u)
    rise = ss((t - .4) / .8)
    glow(c, 280, G - 280, 360, (255, 170, 90), .35 * rise)
    for who, x in (("rishi2", 150), ("rishi", 410)):
        if rise < .5: stand(c, who, "kneel", x, T, 1.08, 1, G + 20, mood="n", head=10, a1u=42, a1f=140, a2u=38, a2f=138)
        else: stand(c, who, "stand", x, T, 1.08, 1, G + 20, mood="angry", head=-4, a1u=40 + 40 * rise, a1f=90, lean=4)
    freeze = ss((t - 1.0) / .3)
    B_(c, "stand", 900 + 40 * freeze, T, 1.0, -1, G + 30 - 30 * abs(sin(T * 6)) * (1 - freeze), mood="sad" if freeze > .5 else "happy", head=-6, a1u=40 + 60 * freeze, a1f=80 + 60 * freeze, lean=-8 * freeze)
    vig(c)
def s_shrap(c, t, D, tk, T):
    """Close on the rishi, hand raised: 'You will forget your strength for a long time!'"""
    u = ss(t / D); z = 1.55 + .08 * u; cam(c, z, 520, hy(z, G - 720, 640)); bg(c, "aashram", p_aashram, -300 - 30 * u)
    tu = ss((t - .1) / .3)
    turn(c, 420, tu, lambda: front(c, "rishi", 420, G + 20, 1.12, T, sit=0, arms="rest", mood="angry", shadow=False),
         lambda: stand(c, "rishi", "talk", 420, T, 1.12, 1, G + 20, talk=tk.get("RI", 0), mood="angry", head=-2, a1u=60, a1f=118))
    vig(c)
def s_shaant(c, t, D, tk, T):
    """The rishi's anger softens, abhay hand; the child kneels with bowed head, the light leaves him."""
    u = ss(t / D); z = 1.15 + .06 * u; cam(c, z, 560, hy(z, G - 700, 620)); bg(c, "aashram", p_aashram, -180 - 30 * u)
    fade = 1 - ss((t - 1.2) / 1.6)
    glow(c, 830, G - 150, 260, (255, 220, 130), .55 * fade)
    front(c, "rishi", 330, G + 20, 1.12, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .6)), talk=tk.get("RI", 0), mood="n", shadow=False)
    B_(c, "kneel", 830, T, 1.05, -1, G + 40, mood="sad", head=18 + 8 * ss(t / 1.5) + 3 * sin(T * 1.5), a1u=42, a1f=140, a2u=38, a2f=138, lean=10)
    vig(c)
def s_bhool(c, t, D, tk, T):
    """Payoff: the child, calm now, walks slowly through a quiet forest; leaves fall."""
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 560, hy(z, G - 920, 520)); bg(c, "van", p_van, -50 * u)
    leaves(c, T, 12, 4902)
    walk(c, "bal", 170, 640, t, .3, D - .3, 1.15, 1, G + 40, mood="n", head=6 + 4 * sin(T * .9))
    vig(c)
def s_sugriv(c, t, D, tk, T):
    """Years later: grown Hanuman beside Sugriv; Sugriv looks back in fear, Hanuman stands quiet, unaware of his strength."""
    u = ss(t / D); z = 1.18 + .06 * u; cam(c, z, 560, hy(z, G - 760, 600)); bg(c, "kishk", p_kishk, -40 * u)
    look = ss((t - .8) / .4) * (1 - ss((t - 2.6) / .4))
    stand(c, "sugriv", "stand", 290 - 20 * look, T, 1.1, 1 if look < .5 else -1, G + 20, weapon=False, mood="sad", head=-6 * look + 3 * sin(T * 1.4), a1u=30 + 40 * look, a1f=60 + 60 * look, lean=-6 * look)
    stand(c, "hanuman", "stand", 850, T, 1.12, -1, G + 20, weapon=False, mood="n", head=10 + 4 * sin(T * 1.1), a1u=30 + 8 * sin(T * 1.6), a1f=80)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser: on the rocky hills stand the two vanar brothers Vali and Sugriv."""
    u = ss(t / D); z = 1.12 + .06 * u; cam(c, z, 560, hy(z, G - 780, 620)); bg(c, "kishk", p_kishk, -200 - 40 * u)
    stand(c, "vali", "hero", 330, T, 1.12, 1, G + 20, weapon=False, mood="n", head=-4 + 3 * sin(T * 1.2), a1u=130 + 10 * sin(T * 2), a1f=160)
    stand(c, "sugriv", "namaste", 820, T, 1.06, -1, G + 20, weapon=False, mood="happy", head=4 + 3 * sin(T * 1.5))
    vig(c)

N = (S, "+2%", "+0Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+4Hz"), "सोचो, सबसे बलवान बालक अपनी ही शक्ति भूल जाए... ऐसा क्यों हुआ?", "Socho, sabse balwaan baalak apni hi *shakti* bhool jaaye... aisa *kyon* hua?", pad=.12),
 L("josh", "N", (S, "+10%", "+4Hz"), "वरदान पाकर नन्हे हनुमान उमड़ते सागर जैसे जोश से भर गए!", "Vardaan paakar nanhe *Hanuman* umadte *saagar* jaise josh se bhar gaye!", pad=.12),
 L("upadrav", "N", (S, "+12%", "+2Hz"), "वह ऋषियों के आश्रम में घुसे, और कलश, यज्ञ की सामग्री सब उलट-पलट कर दी!", "Woh rishiyon ke *aashram* mein ghuse, aur kalash, yagya ki saamagri sab *ulat-palat* kar di!", pad=.12),
 L("seema", "N", (S, "+4%", "+0Hz"), "ऋषि सहते रहे, पिता केसरी ने भी रोका, पर हनुमान ने सारी सीमा तोड़ दी!", "Rishi sehte rahe, pita *Kesari* ne bhi roka, par Hanuman ne saari *seema* tod di!", pad=.12),
 L("krodh", "N", (S, "-6%", "-4Hz"), "तब भृगु और अंगिरा वंश के ऋषि क्रोध से उठ खड़े हुए।", "Tab *Bhrigu* aur *Angira* vansh ke rishi *krodh* se uth khade hue.", pad=.12, pre=.4),
 L("shrap", "RI", (M, "-4%", "-15Hz"), "जिस बल के भरोसे तुम हमें सताते हो, उसे तुम बहुत समय तक भूल जाओगे!", "Jis bal ke bharose tum humein satate ho, use tum bahut samay tak *bhool* jaoge!", pad=.12),
 L("shaant", "RI", (M, "-10%", "-15Hz"), "पर जब वह तुम्हें याद आएगा, तब वह शक्ति फिर पूरी जाग उठेगी!", "Par jab woh tumhe *yaad* aayega, tab woh shakti phir poori *jaag* uthegi!", pad=.12, pre=.3),
 L("bhool", "N", (S, "-10%", "-2Hz"), "उसी पल हनुमान अपना बल भूल गए, और शांत होकर वनों में घूमने लगे।", "Usi pal Hanuman apna *bal* bhool gaye, aur *shaant* hokar vanon mein ghoomne lage.", pad=.15, pre=.3),
 L("sugriv", "N", (S, "-2%", "+0Hz"), "इसी श्राप से, वाली और सुग्रीव के झगड़े में भी हनुमान को अपना बल याद न आया।", "Isi shrap se, Vali aur *Sugriv* ke jhagde mein bhi Hanuman ko apna *bal* yaad na aaya.", pad=.2),
 L("end", "N", (S, "+8%", "+4Hz"), "अगले भाग में: कैसे हुआ वानर-राज वाली और सुग्रीव का जन्म?", "Agle bhaag mein: kaise hua vanar-raj *Vali* aur *Sugriv* ka janm?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, josh=3, upadrav=3, seema=2, krodh=1, shrap=2, shaant=1, bhool=0, sugriv=1, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((65.4, .2), (98, .14), (130.8, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .17 * q + f))
    sc = [262, 294, 330, 392, 440, 523]; r = random.Random(49)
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
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .1, boom(.8), .5); au.add(f, s + .4, au.bell(660, 2.4), .2)
        if n == "josh": wh(s + .2, .3, 1.6); wh(s + 1.6, .3, 1.6)
        if n == "upadrav": au.add(f, s + .8, thump(), .6); au.add(f, s + 2.0, thump(), .5)
        if n == "seema": au.add(f, s + D * .45 + .4, boom(.5), .4)
        if n == "krodh": au.add(f, s + .5, boom(.9), .5)
        if n == "shrap": au.add(f, s + .2, au.bell(220, 2.6), .25)
        if n == "shaant": au.add(f, s + .4, au.bell(880, 2.4), .2)
        if n == "bhool": au.add(f, s + .2, au.bell(523, 3.0), .15)
        if n == "end": au.add(f, s + .3, boom(.5), .3)
if __name__ == "__main__": run("bhaag049", LINES, SH, ("RAMAYAN  |  BHAAG 49", "HANUMAN KO SHRAP"), mus, fx)
