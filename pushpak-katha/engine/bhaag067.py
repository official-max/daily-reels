"""Ramayan bhaag 67 (Baal kaand, sarg 16): Vishnu resolves to take King Dasaratha as his father and vanishes. From
Dasaratha's sacrificial fire, with a sound like a drum, rises a great Being of limitless splendour, clad in red, hairy
as a lion, tall as a mountain peak, shining like fire, carrying in both hands a golden vessel with a silver cover,
filled with payasa. "O King, I come from Prajapati ... accept this payasa prepared by the gods, it will bring you sons;
let your consorts eat it." The king receives it, raises it to his forehead and rejoices like a poor man who finds
wealth; the Being vanishes. In the inner apartments he gives half to Kaushalya, a share to Sumitra, an eighth to
Kaikeyi and, after reflection, the rest to Sumitra. The queens eat it and become pregnant; the king is filled with joy.
(The fraction for Sumitra's first share is unclear in the translation, so the script only says "ek hissa".)
Script: scripts/067.md. Dashrath, Vishnu, Hanuman, Sugriv, Vali from the cast (unchanged); Kaushalya, Sumitra, Kaikeyi
are new cast designs (they come back). The Being from the fire is nameless (one-off spec). 60 fps.
    python engine/bhaag067.py preview   -> out/preview_bhaag067.jpg
    python engine/bhaag067.py           -> out/sample_bhaag067.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, walk, thump, boom, GY
import factory as fa
from front import front, turn
from bhaag001 import petals, lamp, pillar, arch
from bhaag006 import wgrad, cloudbank
from bhaag024 import fade
from bhaag034 import hy
from bhaag056 import hand
from bhaag057 import kund
from bhaag065 import p_vedi
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Dashrath", "Kaushalya", "Sumitra", "Kaikeyi", "Hanuman", "Sugriv", "Vali"): rig.CAST[n.lower()] = fa.make(BY[n])
PURUSH = dict(name="purush", kind="human", age="adult", build="huge", skin=[246, 170, 96], hair="wild", hair_rgb=[170, 70, 24], beard="short",
              crown="tall", tilak="u", eyes="calm", top="uttariya", lower="dhoti", cloth=[206, 30, 34], edge=[255, 204, 70], jewel=[255, 226, 110],
              weapon="none", pose="stand", size=1.1)
rig.CAST["purush"] = fa.make(PURUSH); rig.CAST["purush"]["weapon"] = None
for n in ("dashrath", "kaushalya", "sumitra", "kaikeyi"): rig.CAST[n]["weapon"] = None

# ---------------- places, painted once
def p_jwala(c):
    """Close to the fire: a sky of smoke and flame-light, golden sparks, the dark rim of the sacrificial ground."""
    r = random.Random(6711); wgrad(c, [(0, (70, 20, 30)), (.35, (180, 60, 30)), (.6, (255, 150, 60)), (1, (120, 40, 30))], -320, H + 320)
    cloudbank(c, r, 12, 100, 900, (90, 40, 40), .55, 1.0, 2.0)
    for i in range(14): q = -pi / 2 + (i - 6.5) * .16; c.drawPath(poly([(540, 1300), (540 + cos(q - .03) * 1700, 1300 + sin(q - .03) * 1700), (540 + cos(q + .03) * 1700, 1300 + sin(q + .03) * 1700)]), fill((255, 220, 150), .06))
    c.drawRect(R(-320, 1320, W + 320, H + 320), fill((90, 40, 30)))
    for i in range(60): c.drawCircle(r.uniform(-300, 1380), r.uniform(-200, 1300), r.uniform(3, 7), fill((255, 210, 90), r.uniform(.3, .8)))
def p_antah(c):
    """Dashrath's inner apartments by moonlight: blue-green walls, a big round window with the autumn moon,
    gold-edged arches, silk curtains, brass lamps, a patterned floor."""
    r = random.Random(6712); wgrad(c, [(0, (20, 50, 70)), (.55, (40, 110, 120)), (1, (70, 130, 130))], -320, H + 320)
    c.drawCircle(540, 640, 300, fill((250, 210, 110))); c.drawCircle(540, 640, 280, fill((20, 30, 70)))
    for i in range(40): c.drawCircle(540 + r.uniform(-250, 250), 640 + r.uniform(-250, 250), r.uniform(2, 4), fill((255, 250, 230), .7))
    glow(c, 620, 560, 200, (220, 230, 255), .5); c.drawCircle(620, 560, 70, fill((250, 248, 236)))
    for x in (-150, 1230): pillar(c, x, 260, 1260, 60, (30, 90, 90), (240, 200, 90))
    for x0, d in ((-200, 1), (1280, -1)):
        for i in range(4): c.drawPath(smooth([(x0 + d * i * 70, 260), (x0 + d * (i * 70 + 50), 800), (x0 + d * i * 70, 1260)], False), line((240, 200, 90) if i % 2 else (150, 30, 70), 44, .85))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((200, 180, 150)))
    for i in range(9):
        y = 1300 + i * 90; c.drawLine(-320, y, W + 320, y, line((170, 140, 110), 3))
        for j in range(12): c.drawCircle(-260 + j * 140 + (i % 2) * 70, y + 45, 10, fill((150, 40, 70), .5))
    for x in (170, 910): lamp(c, x, 600)
def p_vanbhoomi(c):
    """A bright mountain forest of the vanars: green hills, tall trees, a waterfall, morning light."""
    from hanuman import sky, mountains, tree
    r = random.Random(6713); sky(c, (110, 190, 236), (236, 250, 226)); glow(c, 540, 420, 500, (255, 250, 220), .5)
    mountains(c, r, 1000, 420, (140, 176, 200), (250, 252, 255)); mountains(c, r, 1180, 260, (90, 150, 110), None)
    c.drawRect(R(780, 600, 840, 1240), fill((220, 240, 255), .8))
    for x, h in ((-120, 760), (1200, 800), (160, 520), (960, 560)): tree(c, x, 1300, h, r, (60, 130, 70))
    c.drawRect(R(-320, 1260, W + 320, H + 320), fill((90, 150, 70)))
    for i in range(50): x, y = r.uniform(-300, 1380), r.uniform(1270, 2200); c.drawPath(poly([(x, y), (x + 8, y - 40), (x + 16, y)]), fill((60, 120, 50)))

# ---------------- things
G = GY + 40
def paatra(c, x, y, k=1., T=0.):
    """The golden vessel with a silver cover (y = its bottom)."""
    shape(c, smooth([(x - 60 * k, y), (x - 90 * k, y - 60 * k), (x - 70 * k, y - 120 * k), (x - 40 * k, y - 136 * k), (x + 40 * k, y - 136 * k), (x + 70 * k, y - 120 * k), (x + 90 * k, y - 60 * k), (x + 60 * k, y)]), (250, 190, 50), 5)
    c.drawLine(x - 82 * k, y - 70 * k, x + 82 * k, y - 70 * k, line((200, 120, 40), 6 * k))
    for i in range(3): c.drawCircle(x + (i - 1) * 40 * k, y - 100 * k, 7 * k, fill(((220, 30, 60), (40, 160, 230), (40, 190, 100))[i]))
    shape(c, smooth([(x - 56 * k, y - 136 * k), (x - 30 * k, y - 180 * k), (x + 30 * k, y - 180 * k), (x + 56 * k, y - 136 * k)]), (226, 230, 240), 4)
    c.drawPath(smooth([(x - 30 * k, y - 164 * k), (x, y - 176 * k), (x + 26 * k, y - 166 * k)], False), line((255, 255, 255), 5 * k, .8))
    c.drawCircle(x, y - 190 * k, 14 * k, fill((236, 240, 250)))
    for i in range(4):      # a few sparkles drifting up from the lid
        q = (T * .6 + i * .25) % 1; c.drawCircle(x + 50 * k * sin(i * 2.1 + T), y - 200 * k - 160 * k * q, 6 * k * (1 - q), fill((255, 240, 170), .8 * (1 - q)))
def held(y, s, sit=0.):
    """Screen y of the joined hands (namaste) of a front-view figure standing on ground y."""
    return y + (-(282 + (150 - 282) * sit) + 40) * s
def sparks(c, T, n=24, seed=1, x0=-200, x1=1280, y0=600, y1=1500):
    r = random.Random(seed)
    for i in range(n):
        x = r.uniform(x0, x1); sp = r.uniform(.3, .7); q = (T * sp + r.random()) % 1; y = y1 - (y1 - y0) * q
        c.drawCircle(x + 20 * sin(T * 2 + i), y, r.uniform(3, 7), fill((255, 200, 80), .9 * sin(pi * q)))

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    """Dashrath, big, facing us, holding up the shining golden vessel; the yagya pillars behind (face under the hook)."""
    u = ss(t / D); z = 1.46 + .1 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 880, 660)); bg(c, "vedi", p_vedi, 30 * u, -20 * u)
    sparks(c, T, 18, 6721)
    front(c, "dashrath", 540, y0, 1.0, T, sit=0, arms="namaste", mood="happy", shadow=False)
    lift = 110 + 6 * sin(T * 2)
    glow(c, 540, held(y0, 1.0) - 40 - lift, 170 + 15 * sin(T * 3), (255, 230, 150), .4)
    paatra(c, 540, held(y0, 1.0) + 40 - lift, .95, T)
    vig(c)
def s_aag(c, t, D, tk, T):
    """The yagya fire bursts with a drum-like roar; Dashrath steps back; the Being begins to rise out of the flames."""
    sx, sy = punchcam(t, [(.35, .5)], amp=12); c.translate(sx, sy)
    u = ss(t / D); z = 1.08 + .06 * u; cam(c, z, 600, hy(z, G - 1000, 300)); bg(c, "vedi", p_vedi, -20 * u)
    up = ss((t - .8) / (D - .9))
    c.save(); c.clipRect(R(-400, -400, 1500, G - 30))
    front(c, "purush", 700, G + 60 + 700 * (1 - up), 1.22, T, sit=0, arms="namaste", mood="n", shadow=False)
    paatra(c, 700, held(G + 60 + 700 * (1 - up), 1.22) + 40, 1.1, T)
    c.restore()
    kund(c, 700, G + 100, T, 1.0, .3 + .7 * ss((t - .3) / .3))
    back = ss((t - .4) / .6)
    stand(c, "dashrath", "stand", 330 - 40 * back, T, 1.0, 1, G + 90, weapon=False, mood="sad" if back < .9 else "n", lean=-10 * back, head=-12 * back, a1u=40 + 50 * back, a1f=90 + 50 * back)
    sparks(c, T, 26, 6722, 400, 1000, 500, 1300); vig(c)
def s_purush(c, t, D, tk, T):
    """The Being, huge and shining, facing us: red robe, lion's mane, the golden vessel in both hands."""
    u = ss(t / D); z = 1.28 + .14 * u; y0 = G + 80; cam(c, z, 540, hy(z, y0 - 1000, 420 + 40 * (1 - u))); bg(c, "jwala", p_jwala, 20 * u, -30 * u)
    front(c, "purush", 540, y0, 1.18, T, sit=0, arms="namaste", mood="happy", shadow=False)
    paatra(c, 540, held(y0, 1.18) + 46, 1.12, T)
    for i in range(9):     # flames licking at his feet
        x = 80 + i * 115; h = 260 + 90 * sin(T * 8 + i * 1.3)
        c.drawPath(smooth([(x - 70, y0 + 60), (x + 10 * sin(T * 6 + i), y0 + 60 - h), (x + 70, y0 + 60)]), fill((255, 110, 30), .9))
        c.drawPath(smooth([(x - 36, y0 + 60), (x + 6 * sin(T * 6 + i), y0 + 60 - h * .6), (x + 36, y0 + 60)]), fill((255, 226, 100), .95))
    sparks(c, T, 30, 6723); vig(c)
def s_vachan(c, t, D, tk, T):
    """The Being, close, speaks to the king and holds the vessel out a little: 'I come from Prajapati ...'."""
    u = ss(t / D); z = 1.6 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 1000, 520)); bg(c, "jwala", p_jwala, -30 * u)
    nod = 6 * sin(T * 1.7)
    front(c, "purush", 540 + nod * .5, y0, 1.12, T, sit=0, arms="namaste", talk=tk.get("PU", 0), mood="happy", shadow=False)
    off = 40 * ss((t - D * .55) / .6)
    glow(c, 540, held(y0, 1.12) - 60 - off, 200 * ss((t - D * .55) / .6) + 10, (255, 236, 160), .45)
    paatra(c, 540 + nod * .5, held(y0, 1.12) + 50 - off, 1.08, T)
    sparks(c, T, 16, 6724); vig(c)
def s_maatha(c, t, D, tk, T):
    """Side view: Dashrath takes the vessel, raises it to his forehead in joy; the Being fades away into the light."""
    u = ss(t / D); z = 1.24 + .06 * u; cam(c, z, 560, hy(z, G - 1010, 330)); bg(c, "vedi", p_vedi, 40 - 40 * u)
    go = ss((t - D * .55) / (D * .35))
    fade(c, 1 - go, lambda: stand(c, "purush", "stand", 800, T, 1.12, -1, G + 60, weapon=False, mood="happy", a1u=70 - 30 * ss(t / 1.0), a1f=100, head=8, shadow=False))
    if go > 0: glow(c, 800, G - 520, 360 * sin(pi * go), (255, 236, 170), .5)
    give = ss(t / 1.0); rise = ss((t - 1.3) / .8)
    k = dict(a1u=60 + 70 * rise, a1f=100 + 80 * rise, a2u=50 + 70 * rise, a2f=100 + 80 * rise, head=-4 - 10 * rise, lean=4)
    stand(c, "dashrath", "stand", 320, T, 1.06, 1, G + 70, weapon=False, mood="happy", **k)
    hx, hy_ = hand("dashrath", "stand", 320, G + 70, 1.06, 1, T, **k)
    px, py = (680 + (hx - 680) * give, G - 380 + (hy_ - (G - 380)) * give)
    paatra(c, px + 10, py + 40, .7, T)
    petals(c, T, 6 + int(10 * rise), 6731); vig(c)
def s_kaushalya(c, t, D, tk, T):
    """The inner apartments: Dashrath gives half the payasa to Kaushalya; she bows and takes it with joy."""
    u = ss(t / D); z = 1.26 + .06 * u; cam(c, z, 560, hy(z, G - 900, 330)); bg(c, "antah", p_antah, -30 * u)
    give = ss((t - .6) / 1.2)
    kd = dict(a1u=60 + 20 * give, a1f=100 - 10 * give, head=-4, lean=4)
    stand(c, "dashrath", "stand", 330, T, 1.06, 1, G + 70, weapon=False, talk=.3 * abs(sin(T * 4)) * (1 - give), mood="happy", **kd)
    hx, hy_ = hand("dashrath", "stand", 330, G + 70, 1.06, 1, T, **kd)
    kk = dict(a1u=40 + 40 * give, a1f=130 - 30 * give, head=10 - 6 * give, lean=8 - 4 * give) if give < 1 else dict(a1u=42, a1f=140, a2u=38, a2f=138, head=12, lean=10)
    stand(c, "kaushalya", "stand" if give < 1 else "namaste", 790, T, 1.04, -1, G + 70, weapon=False, mood="happy", **kk)
    paatra(c, hx + 30, hy_ + 30, .62, T)
    if give > .6: glow(c, 640, G - 400, 120 * give, (255, 240, 190), .3)
    petals(c, T, 8, 6741); vig(c)
def s_kaikeyi(c, t, D, tk, T):
    """An eighth to Kaikeyi, who steps away pleased; then Sumitra comes in and, after a pause, gets all the rest."""
    u = ss(t / D); z = 1.24 + .05 * u; cam(c, z, 560, hy(z, G - 900, 330)); bg(c, "antah", p_antah, 20 - 40 * u)
    t_out, t_in = D * .4, D * .58
    walk(c, "kaikeyi", 780, 1320, t, t_out, t_out + 1.0, 1.0, None, G + 70, A=46, mood="happy")
    walk(c, "sumitra", 1360, 780, t, t_in, t_in + 1.1, 1.0, None, G + 70, A=46, mood="happy")
    think = ss((t - D * .7) / .4) * (1 - ss((t - D * .86) / .3))     # the king pauses, thinks, then gives the rest
    kd = dict(a1u=70 - 20 * think, a1f=100 - 20 * think, head=-4 + 14 * think, lean=4)
    stand(c, "dashrath", "stand", 330, T, 1.06, 1, G + 70, weapon=False, mood="happy", **kd)
    hx, hy_ = hand("dashrath", "stand", 330, G + 70, 1.06, 1, T, **kd)
    paatra(c, hx + 30, hy_ + 30, .62, T)
    petals(c, T, 8, 6742); vig(c)
def s_anand(c, t, D, tk, T):
    """Payoff: the three queens, facing us, radiant like moonbeams; then Dashrath, close, full of joy."""
    if t < D * .55:
        u = ss(t / (D * .55)); z = 1.1 + .08 * u; cam(c, z, 540, hy(z, G - 860, 420)); bg(c, "antah", p_antah, -20 * u)
        glow(c, 540, G - 500, 520 + 30 * sin(T * 2), (255, 244, 200), .4)
        for who, x, ph in (("sumitra", 230, 0.), ("kaikeyi", 850, .7), ("kaushalya", 540, 1.4)):
            front(c, who, x, G + (40 if who == "kaushalya" else 0), .86 if who == "kaushalya" else .8, T + ph, sit=0,
                  arms=("rest", "namaste", ss((t - .3 - ph * .3) / .5)), mood="happy", shadow=False)
        petals(c, T, 14, 6751)
    else:
        q = t - D * .55; u = ss(q / (D * .45)); z = 1.55 + .08 * u; y0 = G + 30; cam(c, z, 540, hy(z, y0 - 880, 540)); bg(c, "antah", p_antah, 40 * u)
        front(c, "dashrath", 540, y0, 1.0, T, sit=0, arms=("rest", "abhay", ss(q / .5)), mood="happy", shadow=False)
        petals(c, T, 18, 6752)
    vig(c)
def s_end(c, t, D, tk, T):
    """Teaser (sarg 17): in a bright forest Hanuman, Sugriv and Vali stand tall, born of the gods to help Vishnu."""
    u = ss(t / D); z = 1.12 + .08 * u; cam(c, z, 540, hy(z, G - 900, 420)); bg(c, "vanbhoomi", p_vanbhoomi, -30 * u)
    glow(c, 540, G - 520, 480 * ss(t / 1.0), (255, 246, 200), .35)
    for who, x, s, ph in (("sugriv", 220, .82, .5), ("vali", 860, .86, 1.0), ("hanuman", 540, .96, 0.)):
        a = ss((t - ph * .6) / .5)
        fade(c, a, lambda who=who, x=x, s=s, ph=ph: front(c, who, x, G + (50 if who == "hanuman" else 0), s, T + ph, sit=0, arms=("rest", "namaste" if who == "hanuman" else "abhay", ss((t - .8 - ph) / .5)), mood="happy", shadow=False))
    petals(c, T, 10, 6761); vig(c)

N = (S, "+2%", "+0Hz"); PU = (M, "-8%", "-18Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", (S, "+8%", "+6Hz"), "एक खीर, तीन रानियाँ। राजा ने सबसे बड़ा हिस्सा किसे दिया?", "Ek *kheer*, teen raniyan. Raja ne sabse *bada hissa* kise diya?", pad=.12),
 L("aag", "N", (S, "+12%", "+2Hz"), "दशरथ के यज्ञ की आग से, नगाड़े जैसी गर्जना के साथ, एक विशाल पुरुष निकला!", "Dashrath ke *yagya* ki aag se, nagaade jaisi garjana ke saath, ek *vishaal purush* nikla!", pad=.12),
 L("purush", "N", (S, "-8%", "+0Hz"), "लाल वस्त्र, शेर जैसे बाल, आग जैसा तेज, और हाथों में सोने का पात्र।", "Laal vastra, sher jaise baal, aag jaisa *tej*, aur haathon mein *sone ka paatra*.", pad=.12),
 L("vachan", "PU", PU, "राजन, मुझे प्रजापति ने भेजा है। देवताओं की यह खीर रानियों को खिलाओ, पुत्र होंगे!", "Rajan, mujhe *Prajapati* ne bheja hai. Devtaon ki yeh kheer raniyon ko khilao, *putra* honge!", pad=.15, pre=.3),
 L("maatha", "N", (S, "+0%", "+2Hz"), "राजा ने पात्र माथे से लगाया, जैसे गरीब को धन मिला हो। और वह पुरुष अंतर्धान हो गया।", "Raja ne paatra *maathe* se lagaaya, jaise garib ko dhan mila ho. Aur woh purush *antardhaan* ho gaya.", pad=.12),
 L("kaushalya", "N", (S, "-4%", "+0Hz"), "महल में राजा ने आधी खीर कौशल्या को दी, और एक हिस्सा सुमित्रा को।", "Mahal mein raja ne *aadhi kheer* Kaushalya ko di, aur ek hissa Sumitra ko.", pad=.12, pre=.4),
 L("kaikeyi", "N", (S, "+4%", "+4Hz"), "आठवाँ हिस्सा कैकेयी को। फिर कुछ सोचकर, बची हुई खीर भी सुमित्रा को दे दी!", "Aathvaan hissa *Kaikeyi* ko. Phir kuch sochkar, bachi hui kheer bhi *Sumitra* ko de di!", pad=.15),
 L("anand", "N", (S, "-8%", "+2Hz"), "खीर खाकर तीनों रानियाँ गर्भवती हुईं, और राजा आनंद से भर गए।", "Kheer khaakar teeno raniyan *garbhvati* huin, aur raja *anand* se bhar gaye.", pad=.2),
 L("end", "N", (S, "+10%", "+4Hz"), "अगले भाग में: विष्णु की सहायता के लिए देवताओं ने जन्मे वानर वीर!", "Agle bhaag mein: Vishnu ki sahayata ke liye devtaon ne janme *vanar veer*!", pad=3.6, pre=.2),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, aag=3, purush=2, vachan=1, maatha=2, kaushalya=1, kaikeyi=2, anand=2, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((55, .16), (82.4, .12), (110, .08)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .15 * q + f))
    sc = [220, 262, 294, 330, 392, 440]; r = random.Random(67)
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
    fire = lambda t, g=.12, d=1.5: au.add(f, t, au.band(au.noise(d), 200, 1500) * np.hanning(int(d * SR)), g)
    for l in tl["lines"]:
        s, D, n = l["start"], l["end"] - l["start"], l["shot"]; s > 0 and wh(s - .2, .1, .5)
        if n == "hook": au.add(f, s + .2, au.bell(784, 2.4), .18)
        if n == "aag":
            for k in range(4): au.add(f, s + .3 + k * .14, boom(.6), .3)     # the drum-like roar of the fire
            fire(s + .3, .2, 2.0)
        if n == "purush": fire(s, .12, 2.5); au.add(f, s + .3, au.bell(523, 2.4), .14)
        if n == "maatha":
            au.add(f, s + 1.4, au.bell(660, 2.0), .16)
            for k in range(5): au.add(f, s + D * .55 + k * .2, au.bell(1046 + k * 110, .8), .06)
        if n == "kaushalya": au.add(f, s + .6, au.bell(587, 1.8), .12)
        if n == "kaikeyi": au.add(f, s + .3, au.bell(659, 1.5), .1); au.add(f, s + D * .85, au.bell(880, 1.8), .14)
        if n == "anand": au.add(f, s, boom(1.0), .2); au.add(f, s + .4, au.bell(784, 2.8), .18)
        if n == "end": au.add(f, s + .3, au.bell(440, 3.0), .2); au.add(f, s + .4, boom(1.0), .25)
if __name__ == "__main__": run("bhaag067", LINES, SH, ("RAMAYAN  |  BHAAG 67", "DEVTAON KI KHEER"), mus, fx)
