"""Ramayan bhaag 87 (Baal kaand, sarg 36): Ram asks Vishvamitra more about the Ganga. Vishvamitra: Mahadeva was wedded to
Parvati (Uma). The devas, anxious, went to Brahma: "who will be able to endure the power of the offspring of these two
mighty beings?" They took refuge with Mahadeva: "for the welfare of the three worlds, retain your energy within your
body." Mahadeva: "be it so; but should it overflow, who shall receive it?" The devas: "let the earth receive it." It fell
on the earth; when the earth could bear no more, the devas asked Vayu and Agni to combine with it, and a white mountain
was created and a heavenly forest as resplendent as the sun; from it the glorious Kartikeya was born. The gods and
rishis rejoiced and worshipped Shiva and Uma, but Uma was filled with wrath; taking water in her palm she cursed the
devas: "you have prevented me from bearing a son; may your wives be without progeny." She cursed the earth too: "you
shall never remain in one form." Mahadeva went to a northern peak of the Himalaya and practised austerity with Uma.
Family-safe telling: only "tej" (divine energy), as in the script.
Script: scripts/087.md. Vishvamitra, Shiva, Parvati (= Uma), Brahma, Indra, Agni, Vayu, Ganga from the cast (unchanged);
Kartikeya is new in the cast (he comes back in sarg 37).
    python engine/bhaag087.py preview   -> out/preview_bhaag087.jpg
    python engine/bhaag087.py           -> out/sample_bhaag087.mp4
"""
import lab, rig, look
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY, tree
import factory as fa
from front import front
from bhaag006 import wgrad, cloudbank
from bhaag034 import hy
from bhaag073 import flash
from bhaag082 import rock
from bhaag085 import p_himgiri, faded
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Vishvamitra", "Shiva", "Parvati", "Brahma", "Indra", "Agni", "Vayu", "Kartikeya", "Ganga"):
    rig.CAST[n.lower()] = fa.make(BY[n])

# ---------------- places, painted once
G = GY + 40
def p_kailash(c):
    """Mount Kailash: a deep blue sky, the great four-sided snow peak behind, dark pines, a snowy courtyard of white
    stone in front."""
    r = random.Random(8711); wgrad(c, [(0, (40, 70, 150)), (.4, (130, 170, 230)), (.62, (220, 236, 250)), (1, (190, 200, 220))], -320, H + 320)
    mountains(c, r, 1080, 300, (120, 130, 170), (240, 246, 255), 8)
    c.drawPath(poly([(140, 1100), (540, 240), (940, 1100)]), fill((150, 160, 196)))
    c.drawPath(poly([(540, 240), (940, 1100), (640, 1100)]), fill((110, 120, 160)))
    c.drawPath(poly([(350, 720), (540, 240), (740, 740), (640, 680), (540, 760), (440, 690)]), fill((250, 252, 255)))
    glow(c, 540, 300, 260, (255, 255, 255), .35)
    for i in range(16):
        x = -300 + i * 112 + r.uniform(-20, 20); h = r.uniform(260, 420); k = mix((40, 80, 70), (30, 60, 60), r.random())
        c.drawPath(poly([(x, 1240 - h), (x - 70, 1240), (x + 70, 1240)]), fill(k)); c.drawPath(poly([(x, 1240 - h), (x - 30, 1240 - h * .55), (x + 10, 1240 - h * .6)]), fill((236, 244, 252)))
    c.drawRect(R(-320, 1230, W + 320, H + 320), fill((232, 238, 246)))
    for y in (1300, 1420, 1580, 1800): c.drawLine(-320, y, W + 320, y, line((190, 200, 220), 3, .6))
    for i in range(30): x, y = r.uniform(-300, 1380), r.uniform(1250, 2200); c.drawOval(R(x - 40, y - 8, x + 40, y + 8), fill((210, 220, 236)))
def p_brahmalok(c):
    """Brahma's world: a rose-gold sky, rings of soft clouds, a lake of light below."""
    r = random.Random(8712); wgrad(c, [(0, (150, 90, 160)), (.35, (250, 180, 160)), (.6, (255, 226, 170)), (1, (250, 200, 150))], -320, H + 320)
    glow(c, 700, 700, 600, (255, 246, 210), .5)
    cloudbank(c, r, 6, 300, 800, (255, 240, 236), .5, .8, 1.4)
    cloudbank(c, r, 14, 1350, 2100, (255, 246, 240), .95, 1.0, 1.8)
def p_dharti(c):
    """The wide earth seen from high above: seas at the horizon, mountain ranges, forests and green plains."""
    r = random.Random(8713); wgrad(c, [(0, (60, 100, 170)), (.35, (180, 210, 236)), (1, (90, 120, 70))], -320, H + 320)
    c.drawRect(R(-320, 700, W + 320, 760), fill((70, 130, 190)))
    mountains(c, r, 980, 260, (110, 120, 140), (240, 244, 250), 9)
    c.drawRect(R(-320, 970, W + 320, H + 320), fill((96, 136, 70)))
    for i in range(70):
        x, y = r.uniform(-300, 1380), r.uniform(990, 2200); k = .5 + (y - 990) / 1200; c.drawCircle(x, y, r.uniform(20, 40) * k, fill(r.choice([(60, 100, 50), (70, 120, 60), (50, 90, 50)])))
    c.drawPath(smooth([(-320, 1250), (200, 1150), (600, 1350), (1000, 1200), (1400, 1400)], False), line((110, 170, 210), 30))
def p_sharvan(c):
    """The new place born of the energy: a shining white mountain, and in front a forest of golden reeds bright as the sun."""
    r = random.Random(8714); wgrad(c, [(0, (230, 140, 60)), (.4, (255, 214, 140)), (.7, (255, 236, 190)), (1, (220, 170, 80))], -320, H + 320)
    c.drawPath(smooth([(-200, 1250), (200, 700), (540, 420), (880, 700), (1280, 1250)]), fill((250, 250, 255)))
    c.drawPath(smooth([(540, 420), (880, 700), (1280, 1250), (700, 1250)]), fill((224, 226, 240)))
    c.drawRect(R(-320, 1220, W + 320, H + 320), fill((210, 160, 60)))
    for i in range(140):
        x = r.uniform(-300, 1380); y = r.uniform(1200, 2200); h = r.uniform(120, 260) * (.6 + (y - 1200) / 1000)
        c.drawLine(x, y, x + r.uniform(-20, 20), y - h, line(r.choice([(255, 200, 60), (240, 170, 40), (255, 226, 120)]), 5))
def p_swarn(c):
    """Teaser: mountains and forests turned to gold, glowing in warm light."""
    r = random.Random(8715); wgrad(c, [(0, (120, 60, 50)), (.4, (250, 170, 80)), (.6, (255, 214, 120)), (1, (180, 120, 40))], -320, H + 320)
    glow(c, 540, 800, 520, (255, 240, 180), .5)
    mountains(c, r, 1000, 480, (220, 160, 50), (255, 236, 150), 6)
    mountains(c, r, 1200, 260, (190, 130, 40), (255, 220, 110), 9)
    for i in range(14): tree(c, -320 + i * 120, 1300, r.uniform(260, 420), r, r.choice([(250, 200, 60), (240, 180, 40)]), (170, 110, 30))
    c.drawRect(R(-320, 1290, W + 320, H + 320), fill((200, 150, 50)))

# ---------------- things
def lotus(c, x, y, w=230):
    """A big pink lotus seat (for Brahma)."""
    for k in range(-3, 4):
        a = k * 22; c.save(); c.translate(x, y); c.rotate(a); c.drawPath(smooth([(0, 0), (-50, -60), (0, -170), (50, -60)]), fill(mix((255, 150, 180), (230, 90, 130), abs(k) / 3))); c.restore()
    c.drawOval(R(x - w, y - 50, x + w, y + 30), fill((70, 150, 90))); c.drawOval(R(x - w * .8, y - 70, x + w * .8, y - 10), fill((255, 190, 210)))
def beam(c, T, x, y0, y1, w, a=1.):
    """A column of golden light coming down from the sky to the earth."""
    if a <= 0: return
    c.drawPath(poly([(x - w * .4, y0), (x + w * .4, y0), (x + w, y1), (x - w, y1)]), fill((255, 230, 150), .35 * a))
    c.drawPath(poly([(x - w * .15, y0), (x + w * .15, y0), (x + w * .35, y1), (x - w * .35, y1)]), fill((255, 250, 220), .5 * a))
    for i in range(10):
        q = (T * .8 + i / 10) % 1; c.drawCircle(x + sin(i * 2.1) * w * .5 * q, y0 + (y1 - y0) * q, 8, fill((255, 250, 210), .8 * a * sin(pi * q)))
def sway(c, T, y, n, seed, a=1.):
    """Golden reeds in front swaying in the wind (foreground of the shining forest)."""
    r = random.Random(seed)
    for i in range(n):
        x = r.uniform(-200, 1300); h = r.uniform(200, 380); b = 26 * sin(T * 1.6 + x * .01)
        c.drawPath(smooth([(x, y + 40), (x + b * .4, y - h * .5), (x + b, y - h)], False), line(r.choice([(255, 196, 60), (240, 170, 40)]), 8, a))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Hook: Parvati, big, facing us on Kailash, in wrath, raising her hand; a red-gold light flares behind her (why
    did she curse the devas?)."""
    sx, sy = punchcam(t, [(.5, .5)], amp=10); c.translate(sx, sy)
    u = ss(t / D); z = 1.12 + .08 * u; y0 = G + 40; cam(c, z, 540, y0 - 590 / z); bg(c, "kailash", p_kailash, -20 * u, -60)
    c.drawPaint(fill((140, 30, 20), .22 * ss(t / .8)))
    glow(c, 540, y0 - 420, 440 + 40 * sin(T * 5), (255, 110, 60), .5)
    front(c, "parvati", 540, y0, 1.2, T, sit=0, arms=("rest", "abhay", ss((t - .3) / .5)), mood="angry", shadow=False)
    flash(c, t, .55, .3, (255, 200, 160)); vig(c)
def s_vivah(c, t, D, tk, T):
    """Kailash: Mahadev and Uma stand together as husband and wife, facing us; flowers rain from the sky; Uma joins her palms."""
    u = ss(t / D); z = 1.02 + .1 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 760, 560)); bg(c, "kailash", p_kailash, 30 * u, 0)
    front(c, "shiva", 380, y0, 1.06, T, sit=0, arms=("rest", "abhay", ss((t - .8) / .5)), mood="happy")
    front(c, "parvati", 730, y0 + 10, 1.0, T + .7, sit=0, arms=("rest", "namaste", ss((t - .3) / .5)), mood="happy")
    look.particles(c, "petal", T, 30, (-200, 0, 1280, 1700), 871); vig(c)
def s_chinta(c, t, D, tk, T):
    """Brahmalok: Brahma sits on his lotus, facing us; Indra and Agni come in, worried, and join their palms to him."""
    look.sun(a=0); u = ss(t / D); z = 1.0 + .06 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 760, 600)); bg(c, "brahmalok", p_brahmalok, -20 * u, 0)
    lotus(c, 870, y0 - 10, 220)
    front(c, "brahma", 870, y0 - 30, 1.0, T, sit=1, arms=("knees", "abhay", ss((t - D * .7) / .5)), mood="n", shadow=False)
    walk(c, "agni", -260, 160, t, 0., 1.8, .9, 1, y0 + 20, n="namaste", mood="sad", weapon=False)
    walk(c, "indra", -60, 420, t, .1, 2.0, .96, 1, y0 + 30, n="namaste", mood="sad", weapon=False)
    vig(c)
def s_vinti(c, t, D, tk, T):
    """Kailash: Mahadev stands facing us; Indra, side view, speaks to him with a bow, Agni behind him bows with joined palms."""
    u = ss(t / D); z = .96 + .05 * u; y0 = G; cam(c, z, 560, hy(z, y0 - 760, 560)); bg(c, "kailash", p_kailash, -30 * u, 0)
    front(c, "shiva", 930, y0, 1.06, T, sit=0, arms="rest", mood="n")
    bw = .5 + .5 * sin(T * 1.2)
    stand(c, "agni", "namaste", 150, T + .6, .92, 1, y0 + 10, weapon=False, mood="sad", lean=8 + 6 * bw, head=10 + 8 * bw)
    stand(c, "indra", "stand", 450, T, 1.0, 1, y0 + 20, weapon=False, mood="n", talk=tk.get("IN", 0), lean=6, head=6 + 3 * sin(T * 1.3))
    vig(c)
def s_tathastu(c, t, D, tk, T):
    """Close on Mahadev, calm: he raises his hand in blessing (be it so) and asks who will receive the energy."""
    u = ss(t / D); z = 1.42 + .1 * u; y0 = G + 20; cam(c, z, 540 + 20 * sin(u * pi), hy(z, y0 - 800, 600)); bg(c, "kailash", p_kailash, 20 * u, 20)
    glow(c, 540, y0 - 460, 420 + 20 * sin(T * 2), (220, 236, 255), .4)
    front(c, "shiva", 540, y0, 1.06, T, sit=0, arms=("rest", "abhay", ss((t - .2) / .5)), talk=tk.get("SH", 0), mood="n", shadow=False)
    vig(c)
def s_dharti(c, t, D, tk, T):
    """The energy comes down as a column of golden light onto the wide earth; Agni and Vayu come from both sides into the light."""
    look.sun(a=0); u = ss(t / D); z = 1.0 + .06 * u; y0 = G + 80; cam(c, z, 540, 1000 + 40 * u); bg(c, "dharti", p_dharti, 0, -30 * u)
    a = ss(t / .8); beam(c, T, 540, -300, y0 - 40, 220, a)
    glow(c, 540, y0 - 60, 260 + 40 * sin(T * 3) + 120 * u, (255, 230, 150), .6 * a)
    k = ss((t - D * .45) / .8)
    faded(c, k, lambda: front(c, "agni", 210 - 60 * (1 - k), y0, 1.0, T, sit=0, arms=("rest", "namaste", k), mood="happy", shadow=False))
    faded(c, k, lambda: front(c, "vayu", 870 + 60 * (1 - k), y0, 1.0, T + .5, sit=0, arms=("rest", "namaste", k), mood="happy", shadow=False))
    vig(c)
def s_janm(c, t, D, tk, T):
    """The white mountain and the forest bright as the sun; in its light the young Kartikeya appears, big, facing us."""
    look.sun(a=0); u = ss(t / D); z = 1.04 + .14 * u; y0 = G + 60; cam(c, z, 540, hy(z, y0 - 700, 620 + 40 * (1 - u))); bg(c, "sharvan", p_sharvan, -20 * u, 20 * u)
    k = ss((t - D * .45) / .9)
    glow(c, 540, y0 - 360, 380 + 40 * sin(T * 2.4), (255, 240, 180), .3 + .4 * k)
    faded(c, k, lambda: front(c, "kartikeya", 540, y0, 1.2, T, sit=0, arms=("rest", "abhay", ss((t - D * .7) / .5)), mood="happy", shadow=False))
    sway(c, T, y0 + 160, 26, 8721); flash(c, t, D * .45, .35, (255, 246, 210)); vig(c)
def s_puja(c, t, D, tk, T):
    """The devas bow with joined palms and worship Mahadev and Uma; then close on Uma: her face fills with wrath."""
    cut = D * .5
    if t < cut:
        u = ss(t / cut); z = .92; y0 = G; cam(c, z, 560 + 20 * u, hy(z, y0 - 760, 600)); bg(c, "kailash", p_kailash, 20 * u, 0)
        front(c, "shiva", 820, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss((t - .2) / .5)), mood="happy")
        front(c, "parvati", 1055, y0 + 10, .9, T + .7, sit=0, arms="rest", mood="n")
        bw = .5 + .5 * sin(T * 1.5)
        stand(c, "agni", "namaste", 110, T + .6, .9, 1, y0 + 10, weapon=False, mood="happy", lean=10 + 8 * bw, head=12 + 8 * bw)
        stand(c, "indra", "namaste", 360, T, .96, 1, y0 + 20, weapon=False, mood="happy", lean=10 + 8 * bw, head=12 + 8 * bw)
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.46 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 720, 620)); bg(c, "kailash", p_kailash, -20 * u, 20)
        c.drawPaint(fill((140, 30, 20), .25 * ss(q / .6)))
        front(c, "parvati", 540, y0, 1.08, T, sit=0, arms="rest", mood="angry" if q > .3 else "n", shadow=False)
    vig(c)
def s_shraap(c, t, D, tk, T):
    """Payoff: Uma, big, facing us, raises her hand and curses the devas, a red light flaring behind her; cut: Indra and
    Agni bow their heads in sorrow."""
    cut = D * .68
    if t < cut:
        sx, sy = punchcam(t, [(.3, .6)], amp=12); c.translate(sx, sy)
        u = ss(t / cut); z = 1.3 + .1 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 720, 600)); bg(c, "kailash", p_kailash, 10 * u, 20)
        c.drawPaint(fill((150, 30, 20), .3))
        glow(c, 540, y0 - 440, 460 + 50 * sin(T * 6), (255, 90, 40), .5)
        front(c, "parvati", 540, y0, 1.08, T, sit=0, arms=("rest", "abhay", ss((t - .2) / .4)), talk=tk.get("PV", 0), mood="angry", shadow=False)
        flash(c, t, .3, .35, (255, 190, 150))
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.08; y0 = G; cam(c, z, 540, hy(z, y0 - 720, 620)); bg(c, "kailash", p_kailash, -20 * u, 10)
        c.drawPaint(fill((110, 30, 40), .25))
        b = ss(q / .8)
        stand(c, "agni", "namaste", 220, T + .6, .96, 1, y0 + 10, weapon=False, mood="sad", lean=6 + 14 * b, head=8 + 20 * b)
        stand(c, "indra", "namaste", 720, T, 1.0, 1, y0 + 20, weapon=False, mood="sad", lean=6 + 14 * b, head=8 + 20 * b)
    vig(c)
def s_tap(c, t, D, tk, T):
    """The earth changes its colours (it will never stay in one form); then on a high northern peak of the Himalaya
    Mahadev and Uma sit side by side in yoga, facing us."""
    cut = D * .4
    if t < cut:
        look.sun(a=0); u = ss(t / cut); z = 1.0 + .08 * u; cam(c, z, 540, 1100); bg(c, "dharti", p_dharti, 0, -20 * u)
        q = (t / cut) * 3; i = int(q) % 3; k = q - int(q)
        tints = [(200, 160, 80), (240, 246, 255), (60, 120, 70)]
        c.drawRect(R(-400, 960, W + 400, H + 400), fill(mix(tints[i], tints[(i + 1) % 3], k), .45))
    else:
        q = t - cut; u = ss(q / (D - cut)); z = 1.12 + .08 * u; y0 = G; cam(c, z, 540, hy(z, y0 - 640, 640)); bg(c, "himgiri", p_himgiri, 20 * u, 10)
        flash(c, q, .03, .3, (255, 240, 230))
        glow(c, 540, y0 - 320, 460 + 20 * sin(T * 1.4), (255, 236, 220), .35)
        rock(c, 320, y0, 200, 150); rock(c, 760, y0, 200, 150)
        front(c, "shiva", 320, y0, 1.0, T, sit=1, arms="knees", mood="n", shadow=False)
        front(c, "parvati", 760, y0, .96, T + .8, sit=1, arms="namaste", mood="n", shadow=False)
    vig(c)
def s_agle(c, t, D, tk, T):
    """Teaser (sarg 37): Ganga, big, facing us, in front of mountains and forests turned to gold; motes of gold in the light."""
    look.mood("sandhya"); look.sun(a=0); u = ss(t / D); z = 1.1 + .08 * u; y0 = G + 20; cam(c, z, 540, hy(z, y0 - 760, 620)); bg(c, "swarn", p_swarn, 20 * u, 10)
    glow(c, 540, y0 - 380, 400 + 30 * sin(T * 2), (255, 230, 150), .4)
    front(c, "ganga", 540, y0, 1.1, T, sit=0, arms=("rest", "abhay", ss((t - .5) / .6)), mood="n", shadow=False)
    look.particles(c, "dust", T, 30, (-100, 200, 1180, 1500), 872); vig(c)

N = (S, "+2%", "+0Hz"); VM = (M, "-6%", "-18Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+12%", "+6Hz"), "क्या आप जानते हैं, माँ पार्वती ने देवताओं को ही श्राप क्यों दिया?", "Kya aap jaante hain, Maa *Parvati* ne devtaon ko hi *shraap* kyon diya?", pad=.1),
 L("vivah", "VM", VM, "राम, हिमवान की बेटी उमा, महादेव की पत्नी बनीं।", "Ram, Himavan ki beti *Uma*, *Mahadev* ki patni baneen.", pad=.1),
 L("chinta", "N", (S, "+6%", "+3Hz"), "पर देवता चिंतित थे: इन दोनों के पुत्र का तेज कौन सह पाएगा?", "Par devta *chintit* the: in dono ke putra ka *tej* kaun sah paayega?", pad=.1),
 L("vinti", "IN", (M, "+4%", "+2Hz"), "महादेव, तीनों लोकों के कल्याण के लिए, अपना तेज भीतर ही रखिए!", "Mahadev, teenon lokon ke *kalyan* ke liye, apna *tej* bheetar hi rakhiye!", pad=.15),
 L("tathastu", "SH", (M, "-10%", "-8Hz"), "तथास्तु। पर जो तेज बाहर आए, उसे कौन धारण करेगा?", "*Tathastu*. Par jo tej baahar aaye, use kaun *dharan* karega?", pad=.15),
 L("dharti", "N", (S, "+10%", "+2Hz"), "देवता बोले, धरती! तेज धरती पर गिरा, और अग्नि और वायु उसमें समा गए।", "Devta bole, *Dharti*! Tej dharti par gira, aur *Agni* aur *Vayu* usmein sama gaye.", pad=.1),
 L("janm", "N", (S, "-2%", "+2Hz"), "उससे बना सफ़ेद पर्वत, सूरज जैसा चमकता वन, और वहीं जन्मे कार्तिकेय!", "Usse bana *safed parvat*, suraj jaisa chamakta van, aur wahin janme *Kartikeya*!", pad=.2),
 L("puja", "N", (S, "+6%", "+0Hz"), "देवता ख़ुशी से पूजा करने लगे, पर उमा क्रोध से भर उठीं।", "Devta khushi se *pooja* karne lage, par *Uma krodh* se bhar utheen.", pad=.1),
 L("shraap", "PV", (S, "-4%", "-8Hz"), "देवताओ, तुमने मुझे माँ बनने से रोका! अब तुम्हारी पत्नियाँ भी संतानहीन रहेंगी!", "Devtao, tumne mujhe *maa* banne se roka! Ab tumhari patniyan bhi *santaanheen* rahengi!", pad=.25, pre=.4),
 L("tap", "N", (S, "-4%", "+0Hz"), "धरती को भी श्राप मिला, और महादेव उमा के साथ तप करने चले गए।", "Dharti ko bhi *shraap* mila, aur Mahadev Uma ke saath *tap* karne chale gaye.", pad=.2),
 L("agle", "N", (S, "+4%", "+6Hz"), "अगले भाग में: गंगा के तेज से पहाड़ सोने के कैसे हो गए?", "Agle bhaag mein: Ganga ke *tej* se pahaad *sone* ke kaise ho gaye?", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=2, vivah=0, chinta=1, vinti=1, tathastu=0, dharti=1, janm=2, puja=1, shraap=2, tap=0, agle=1)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55.0, .12), (82.4, .07), (110.0, .05)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 247, 262, 330, 392, 440]; r = random.Random(87)
    for l in tl["lines"]:
        h = HEAT[l["shot"]]; t = l["start"]; k = 0; st = .24
        while t < l["end"] - .05:
            if h >= 1 and k % 8 in (0, 4): au.add(b, t, thump(), .4 if k % 8 == 0 else .26)
            if h >= 2 and k % 2: x = au.tarr(.09); au.add(b, t, np.sin(2 * pi * 520 * x) * np.exp(-x * 50), .1)
            if k % (4 if h else 6) == 0: f = r.choice(sc); x = au.tarr(1.0); au.add(b, t, (np.sin(2 * pi * f * x + .5 * np.sin(2 * pi * 5 * x)) + .3 * np.sin(4 * pi * f * x)) * np.minimum(1, x / .06) * np.exp(-x * 2.6), .2)
            t += st; k += 1
    return b
def fx(f, tl):
    wh = lambda t, g=.3, d=.35: au.add(f, t, au.band(au.noise(d), 500, 5000) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .02, boom(1.0), .3)
        if n == "vivah": au.add(f, s + .3, au.bell(392, 2.4), .12)
        if n == "tathastu": au.add(f, s + .3, au.bell(330, 3.0), .12)
        if n == "dharti": wh(s + .1, .25, 1.0); au.add(f, s + D * .45, au.bell(523, 2.4), .1)
        if n == "janm": au.add(f, s + D * .45, boom(1.0), .22); au.add(f, s + D * .5, au.bell(659, 3.0), .14)
        if n == "shraap": au.add(f, s + .3, boom(1.0), .32)
        if n == "tap": au.add(f, s + D * .4, au.bell(262, 3.0), .12)
        if n == "agle": au.add(f, s + .4, au.bell(523, 3.0), .14)
if __name__ == "__main__": run("bhaag087", LINES, SH, ("RAMAYAN  |  BHAAG 87", "UMA KA SHRAAP"), mus, fx)
