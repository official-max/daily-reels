"""Ramayan bhaag 32 (Uttar kaand, sarg 23f, second half): Ravan and the Mahapurush. In the cave Ravan sees three crores
of dancing beings, all like the Mahapurush; he is afraid but lives by Brahma's boon. On a white, costly couch the
Mahapurush lies asleep, wrapped in flames; Lakshmi sits by him and fans him. Ravan, alone without his counsellors,
reaches out for her hand. The sleeping one laughs and by his power burns Ravan, who falls like an uprooted tree.
"Rise, foremost of the rakshasas, you shall not die today." Ravan asks who he is: "What have you to do with me,
Dashagriva? You shall be slain ere long." Ravan, palms joined: by Brahma's boon he is immortal and does not fear him,
and would welcome death only at his hands. Ravan sees the three worlds in his body. Ram asks Agastya who he was:
the illustrious Kapila; he did not look on Ravan in wrath, so Ravan was not burned to ashes. After a long time Ravan
comes to his senses and returns to his counsellors.
Script: scripts/032.md. Ravan, Ram, Agastya, Prahasta, Mahapurush from cast/ramayan.json; Lakshmi is a new design in
the cast file; the woman of the teaser is a one-time figure. 60 fps.
    python engine/bhaag032.py preview   -> out/preview_bhaag032.jpg
    python engine/bhaag032.py           -> out/sample_bhaag032.mp4
"""
import lab, rig
from rig import *
from lab import main as run, SR, M, S, au
from hanuman import cam, vig, stand, thump, boom, clang, GY
import factory as fa
from bhaag001 import petals, throne, seated, p_sabha
from front import front
from bhaag006 import wgrad
import bhaag024                       # registers the whole cast file (and ravanbow)
from bhaag023 import deck, flash
from bhaag024 import fade, fy
from bhaag031 import p_andar, p_gufa, agni, couch, kirne, dust, bl, mp, ravan_fall, MP
lab.FPS = 60; rig.SOFT = True
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
R = skia.Rect.MakeLTRB

# ---------------- cast
def pankha(c, a, b):
    """A round palm-leaf fan on a gold handle, held in the hand."""
    u, n = fa._ax(a, b); P = lambda q, w: (a[0] + u[0] * q + n[0] * w, a[1] + u[1] * q + n[1] * w)
    c.drawLine(*P(-30, 0), *P(120, 0), line(INK, 14)); c.drawLine(*P(-30, 0), *P(120, 0), line((230, 180, 60), 8))
    shape(c, smooth([P(110, 0), P(150, -70), P(230, -86), P(290, -40), P(300, 0), P(290, 40), P(230, 86), P(150, 70)]), (250, 236, 200), 5)
    for w in (-50, 0, 50): c.drawLine(*P(130, 0), *P(280, w), line((220, 160, 60), 4))
fa.WEAPONS["pankha"] = pankha
CASTF = fa.load(); BY = {s["name"]: s for s in CASTF}
for n in ("Ravan", "Ram", "Agastya", "Prahasta", "Mahapurush", "Lakshmi"): rig.CAST[n.lower()] = fa.make(BY[n])
rig.CAST["lakshmi_f"] = fa.make(dict(BY["Lakshmi"], weapon="pankha"))      # same design, holding the fan
STRI = "stri32"; rig.CAST[STRI] = fa.make(dict(name="Stri 32", kind="human", sex="f", age="young", skin="wheat", hair="braid",
    crown="none", tilak="bindi", eyes="kind", top="blouse", lower="saree", cloth=[70, 60, 150], edge=[240, 230, 210], jewel=[200, 200, 210], weapon="none"))

# ---------------- places, painted once (new: the inner chamber of the couch, the three worlds, the night sky of the
# teaser; the cave hall and the cave mouth of bhaag 31 come back because the story is there again; Ram's court too)
def p_shaiyya(c):
    """The inner chamber: warm gold light, dark red rock arches, a polished floor."""
    r = random.Random(3201); wgrad(c, [(0, (30, 10, 20)), (.45, (120, 50, 40)), (.7, (220, 140, 70)), (1, (90, 50, 40))], -320, H + 320)
    for x in (-60, 300, 780, 1140): c.drawPath(smooth([(x - 160, 1320), (x - 150, 600), (x, 380), (x + 150, 600), (x + 160, 1320)], False), line((60, 24, 30), 40))
    glow(c, 540, 900, 600, (255, 220, 150), .35)
    c.drawRect(R(-320, 1300, W + 320, H + 320), fill((150, 96, 70)))
    for i in range(7): y = 1320 + i * 60; c.drawLine(-320, y, W + 320, y, line((190, 130, 90), 3, .45))
    for i in range(30): c.drawCircle(r.uniform(-300, W + 300), r.uniform(100, 1200), r.uniform(2, 4), fill((255, 220, 150), r.uniform(.2, .6)))
def p_trilok(c):
    """The three worlds: heaven of gold clouds above, green earth with rivers in the middle, the deep waters below."""
    r = random.Random(3202); wgrad(c, [(0, (250, 200, 120)), (.3, (255, 236, 190)), (.42, (130, 190, 230)), (.5, (110, 170, 90)), (.66, (70, 130, 70)), (.7, (30, 80, 130)), (1, (10, 20, 60))], -320, H + 320)
    for i in range(12):
        x, y, k = r.uniform(-200, W + 200), r.uniform(-200, 380), r.uniform(.7, 1.3)
        for q in range(-2, 3): c.drawCircle(x + q * 70 * k, y - (2 - abs(q)) * 22 * k, 90 * k, fill((255, 250, 230), .8))
    for i in range(8):
        x = -250 + i * 200 + r.uniform(-40, 40); c.drawPath(smooth([(x - 180, 1300), (x - 40, 1100 - r.uniform(0, 120)), (x + 180, 1300)]), fill((80, 140, 80) if i % 2 else (100, 160, 90)))
    c.drawPath(smooth([(-320, 1270), (200, 1240), (500, 1280), (900, 1240), (W + 320, 1270)], False), line((140, 200, 240), 14, .8))
    for i in range(60): c.drawCircle(r.uniform(-300, W + 300), r.uniform(1450, H + 300), r.uniform(2, 5), fill((160, 200, 255), r.uniform(.3, .8)))
def p_raat(c):
    """The teaser: a dark red night sky over a river bank."""
    r = random.Random(3203); wgrad(c, [(0, (10, 6, 30)), (.5, (80, 20, 50)), (.68, (200, 80, 60)), (.7, (40, 20, 40)), (1, (20, 12, 30))], -320, H + 320)
    for i in range(80): c.drawCircle(r.uniform(-300, W + 300), r.uniform(-300, 1100), r.uniform(1.5, 3.5), fill((255, 240, 230), r.uniform(.3, .8)))
    c.drawRect(R(-320, 1340, W + 320, H + 320), fill((50, 30, 40)))

# ---------------- things
def bed(c, x, y, k, T, a=1., laugh=0., talk=0.):
    """The couch with the Mahapurush asleep on it (the flames behind)."""
    agni(c, x, y - 220 * k, 330 * k, T, a)
    couch(c, x, y, k)
    lie(c, x, y, k, T, talk=talk, mood="happy" if laugh else "n", arm=laugh)
def lie(c, x, y, k, T, talk=0., mood="n", arm=0.):
    """The Mahapurush lying straight on the couch of couch(x, y, k), head on the pillow (left); arm 0 rests along the
    body, arm 1 is raised (laughing, speaking)."""
    stand(c, MP, "stand", x + 60 * k, T, k, 1, y + 110 * k, weapon=False, shadow=False, mood=mood, talk=talk,
          rot=-88, head=-20, a1u=-10 + 50 * arm, a1f=0 + 70 * arm, a2u=-10, a2f=5, f1x=10, f2x=-10)
def jwala(c, x, y, T, a, k=1.):
    """Flames rising round a person's feet and body (never over the face): tongues from the floor."""
    if a <= .01: return
    for i in range(11):
        q = (i - 5) / 5; h = (180 + 120 * (1 - abs(q)) + 40 * sin(T * 9 + i * 1.7)) * k * a; xx = x + q * 170 * k
        c.drawPath(smooth([(xx - 40 * k, y), (xx - 10 * k, y - h * .6), (xx + 5 * k * sin(T * 6 + i), y - h), (xx + 30 * k, y - h * .5), (xx + 40 * k, y)]), fill((255, 110 + 50 * (i % 3), 40), .85 * a))
def lakshmi(c, x, T, s, d=-1, y=GY, fan=True, **k):
    w = sin(T * 3.2)
    if fan: stand(c, "lakshmi_f", "stand", x, T, s, d, y, mood="n", a1u=120 + 35 * w, a1f=150 + 25 * w, a2u=20, a2f=60, **k)
    else: stand(c, "lakshmi", "namaste", x, T, s, d, y, mood="n", **k)

# ---------------- shots: c, t (time in shot), D (shot length), tk (talk per speaker), T (time in video)
def s_hook(c, t, D, tk, T):
    e = 1.5; sx, sy = punchcam(t, [(e, .8)], amp=14); c.translate(sx, sy)
    u = ss(t / D); z = 1.15 - .05 * u; cam(c, z, 520, fy(z, GY + 40) - 60); bg(c, "shaiyya", p_shaiyya, -20 * u)
    bed(c, 720, GY - 30, .8, T, laugh=1 if t > e - .4 else 0, talk=.5 if t > e - .4 else 0)
    if t < e: stand(c, "ravan", "point", 260 + 40 * ss(t / e), T, 1.0, 1, GY + 40, weapon=False, mood="angry", a1u=70, a1f=80)
    else: ravan_fall(c, 300 - 20 * ss((t - e) / .7), T, 1.0, ss((t - e) / .6), GY + 40)
    jwala(c, 300, GY + 40, T, ss((t - e + .5) / .4) * (1 - ss((t - e - .9) / .6)), 1.1)
    if t > e: dust(c, 290, GY + 40, t - e, seed=3221)
    flash(c, t, e, .4, (255, 230, 170)); vig(c)
def s_naach(c, t, D, tk, T):
    u = ss(t / D); z = 1.05 + .1 * u; cam(c, z, 540, 1000); bg(c, "andar", p_andar, -40 * u)
    glow(c, 640, 900, 520, (255, 170, 70), .5)
    PO = ("hero", "leap", "point", "namaste", "talk")
    for row, (y, s, n) in enumerate(((1130, .3, 7), (1230, .38, 5))):
        for i in range(n):
            x = 300 + (i + .5) * (780 / n) + 20 * sin(T * 3 + i); ph = T * 1.6 + i * .9 + row
            a, b = PO[int(ph) % 5], PO[(int(ph) + 1) % 5]
            stand(c, MP, "stand", x, T + i, s, 1 if int(ph * .5 + i) % 2 else -1, y - 40 * abs(sin(ph * pi)), weapon=False, mood="happy", shadow=False, **bl(a, b, ss(ph % 1)))
    sh = 6 * sin(T * 30) * (1 - ss((t - D * .6) / .5))
    stand(c, "ravan", "block" if t < D * .6 else "guard", 260 + sh, T, 1.05, 1, GY + 60, weapon=True, mood="sad" if t < D * .6 else "n", head=-6)
    kirne(c, T, 14, 3222, 280, 1080, 600, 1300); vig(c)
def s_shaiyya(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .35 * u; cam(c, z, 600, fy(z, GY + 40) - 120 * (1 - u)); bg(c, "shaiyya", p_shaiyya, 20 * u)
    bed(c, 620, GY - 30, 1.0, T, a=ss(t / .7))
    petals(c, T, 8, 3223); vig(c)
def s_lakshmi(c, t, D, tk, T):
    u = ss(t / D); z = 1.15 + .06 * u; cam(c, z, 620, fy(z, GY + 40) - 150); bg(c, "shaiyya", p_shaiyya, -20 * u)
    agni(c, 740, GY - 260, 300, T, .8)
    lakshmi(c, 400, T, 1.1, 1, GY + 10)
    couch(c, 740, GY - 20, .9); lie(c, 740, GY - 20, .9, T)
    petals(c, T, 14, 3224); vig(c)
def s_haath(c, t, D, tk, T):
    u = ss(t / D); z = 1.08 + .06 * u; cam(c, z, 580, fy(z, GY + 40) - 150); bg(c, "shaiyya", p_shaiyya, 20 * u)
    agni(c, 600, GY - 280, 300, T, .7)
    lakshmi(c, 260, T, 1.0, 1, GY + 10)
    couch(c, 600, GY - 20, .85); lie(c, 600, GY - 20, .85, T)
    k = ss((t - .6) / 1.4)
    stand(c, "ravan", "stand", 900 - 70 * k, T, 1.05, -1, GY + 40, weapon=False, mood="n", **bl("stand", "point", k))
    vig(c)
def s_hansi(c, t, D, tk, T):
    e = D * .62; sx, sy = punchcam(t, [(e, .8)], amp=16); c.translate(sx, sy)
    u = ss(t / D); z = 1.15 + .05 * u; cam(c, z, 640, fy(z, GY + 40) - 120); bg(c, "shaiyya", p_shaiyya, -20 * u)
    lg = ss((t - .3) / .4)
    bed(c, 820, GY - 30, .85, T, a=1 - .7 * ss((t - .6) / .6), laugh=lg, talk=.6 * lg * abs(sin(T * 7)))
    if t < e: stand(c, "ravan", "hit", 260, T, 1.05, 1, GY + 40, weapon=False, mood="angry", head=-14 + 6 * sin(T * 20))
    else: ravan_fall(c, 260 - 40 * ss((t - e) / .7), T, 1.05, ss((t - e) / .6), GY + 40)
    jwala(c, 250, GY + 40, T, ss((t - .6) / .6) * (1 - ss((t - e - .3) / .7)), 1.1)
    if t > e: dust(c, 260, GY + 40, t - e, seed=3225)
    vig(c)
def mp_close(c, t, D, tk, T, x0=620):
    u = ss(t / D); z = 1.7 + .08 * u; cam(c, z, x0 - 60, GY - 230); bg(c, "shaiyya", p_shaiyya, 10 * u)
    agni(c, x0 - 160, GY - 200, 300, T, .45)
    couch(c, x0 + 160, GY - 20, 1.0)
    lie(c, x0 + 160, GY - 20, 1.0, T, talk=tk.get("MP", 0), mood="n", arm=.6 + .2 * sin(T * 2))
    vig(c)
def s_utho(c, t, D, tk, T): mp_close(c, t, D, tk, T)
def s_uttar(c, t, D, tk, T): mp_close(c, t, D, tk, T, 600)
def s_kaun(c, t, D, tk, T):
    u = ss(t / D); z = 1.4 + .06 * u; cam(c, z, 520, fy(z, GY + 40) - 120); bg(c, "shaiyya", p_shaiyya, -20 * u)
    k = ss(t / .9)
    stand(c, "ravan", "stand", 520, T, 1.1, 1, GY + 40, weapon=False, mood="sad" if t < .8 else "angry", talk=tk.get("RV", 0), **bl("crouch", "talk", k))
    kirne(c, T, 10, 3226, 100, 980, 400, 1300, .6); vig(c)
def s_amar(c, t, D, tk, T):
    u = ss(t / D); z = 1.45 + .06 * u; cam(c, z, 540, fy(z, GY + 40) - 120); bg(c, "shaiyya", p_shaiyya, 20 * u)
    stand(c, "ravan", "namaste" if t < D * .5 else "hero", 540, T, 1.1, 1, GY + 40, weapon=False, mood="n", talk=tk.get("RV", 0), head=4 * sin(T * 1.5))
    kirne(c, T, 10, 3227, 100, 980, 400, 1300, .6); vig(c)
def s_trilok(c, t, D, tk, T):
    u = ss(t / D); z = 1.0 + .08 * u; cam(c, z, 540, 960); bg(c, "trilok", p_trilok, -30 * u)
    agni(c, 540, 880, 380, T, ss(t / .6) * .8)
    front(c, MP, 560, 1430, 1.2, T, sit=0, arms="abhay", shadow=False)
    stand(c, "ravan", "namaste", 170 + 30 * u, T, .6, 1, 1430, weapon=False, mood="n")
    vig(c)
def s_ram(c, t, D, tk, T):
    u = ss(t / D); z = 1.45 + .06 * u; cam(c, z, 540, 900); bg(c, "sabha", p_sabha, 0)
    seated(c, "ram", T, 540, .94, arms="talk", talk=tk.get("RA", 0))
    petals(c, T, 16, 3228); vig(c)
def s_kapil(c, t, D, tk, T):
    u = ss(t / D); z = 1.35 + .06 * u; cam(c, z, 640, fy(z, GY + 10) - 150); bg(c, "sabha", p_sabha, -30 * u)
    seated(c, "ram", T, 540, .94, arms="namaste" if t > D * .5 else "knees")
    stand(c, "agastya", "talk", 860, T, 1.15, -1, GY + 10, talk=tk.get("AG", 0), weapon=True, a1u=60 + 15 * sin(T * 2), a1f=120)
    vig(c)
def s_laut(c, t, D, tk, T):
    u = ss(t / D); z = 1.2 + .05 * u; cam(c, z, 560, fy(z, GY + 40) - 140); bg(c, "gufa", p_gufa, -20 * u)
    k = ss(t / D)
    stand(c, "ravan", "run" if (T * 2) % 1 < .5 else "stand", 420 + 160 * k, T, 1.0, 1, GY + 40, weapon=False, mood="sad", head=10)
    stand(c, "prahasta", "namaste" if t > D * .5 else "stand", 900, T, .95, -1, GY + 40, weapon=False, mood="n")
    vig(c)
def s_end(c, t, D, tk, T):
    u = ss(t / D); z = 1.05 + .08 * u; cam(c, z, 560, 1060); bg(c, "raat", p_raat, -30 * u)
    deck(c, 380 - 140 * u, 1180 - 40 * u, .55, T, "hero", 0, 1, mood="angry", head=-6)
    stand(c, STRI, "point" if t > .8 else "stand", 780, T, 1.05, -1, GY + 40, weapon=False, mood="angry" if t > .8 else "sad", a1u=150, a1f=160)
    vig(c)

N, RV, MPV, RA, AG = (S, "+2%", "+0Hz"), (M, "+2%", "-22Hz"), (M, "-6%", "-4Hz"), (M, "+0%", "+4Hz"), (M, "-8%", "-14Hz")
def L(shot, w, v, hi, ro, **k): return dict(shot=shot, who=w, v=v, hi=hi, ro=ro, **k)
LINES = [
 L("hook", "N", N, "सोते हुए महापुरुष बस हँसे, और रावण उखड़े पेड़ की तरह धरती पर गिर पड़ा!", "Sote hue Mahapurush bas *hanse*, aur Ravan ukhde *ped ki tarah* dharti par gir pada!", pad=.2),
 L("naach", "N", N, "गुफ़ा में तीन करोड़ तेजस्वी जीव नाच रहे थे। रावण काँप उठा, पर ब्रह्मा जी के वरदान से बचा रहा।", "Gufa mein *teen karod* tejasvi jeev naach rahe the. Ravan *kaanp* utha, par Brahma ji ke vardaan se bacha raha.", pad=.2),
 L("shaiyya", "N", N, "आगे एक सफ़ेद, कीमती शय्या पर, अग्नि से घिरे वही महापुरुष सो रहे थे।", "Aage ek safed, keemti *shaiyya* par, *agni* se ghire wahi Mahapurush so rahe the.", pad=.2),
 L("lakshmi", "N", N, "पास में दिव्य मालाओं से सजी देवी लक्ष्मी उन्हें पंखा झल रही थीं।", "Paas mein divya maalaon se saji *Devi Lakshmi* unhe *pankha* jhal rahi thin.", pad=.2),
 L("haath", "N", N, "मंत्रियों के बिना अकेले रावण की बुद्धि भ्रष्ट हो गई, और उसने देवी का हाथ पकड़ना चाहा।", "Mantriyon ke bina akele Ravan ki *buddhi bhrasht* ho gayi, aur usne Devi ka haath pakadna chaha.", pad=.2),
 L("hansi", "N", N, "तभी सोते हुए महापुरुष हँसे, और अपने तेज से रावण को जलाने लगे। रावण धड़ाम से गिरा!", "Tabhi sote hue Mahapurush hanse, aur apne *tej* se Ravan ko jalaane lage. Ravan *dhadaam* se gira!", pad=.2),
 L("utho", "MP", MPV, "उठो राक्षसराज! आज तुम्हारी मृत्यु नहीं होगी।", "Utho Rakshasraaj! Aaj tumhari *mrityu* nahi hogi.", pad=.2),
 L("kaun", "RV", RV, "बताओ, तुम कौन हो?", "Batao, tum *kaun* ho?", pad=.2),
 L("uttar", "MP", MPV, "मुझसे तुम्हें क्या काम, दशग्रीव? तुम जल्द ही मारे जाओगे।", "Mujhse tumhe kya kaam, Dashgreev? Tum *jald hi* maare jaoge.", pad=.2),
 L("amar", "RV", RV, "ब्रह्मा जी के वरदान से मैं अमर हूँ, मुझे डर नहीं! पर मरूँ, तो तुम्हारे ही हाथों मरूँ।", "Brahma ji ke vardaan se main *amar* hoon, mujhe dar nahi! Par maroon, toh *tumhare hi haathon* maroon.", pad=.2),
 L("trilok", "N", N, "तब रावण ने उनके शरीर में तीनों लोक और उनके सारे जीव देखे।", "Tab Ravan ne unke sharir mein *teenon lok* aur unke saare jeev dekhe.", pad=.2),
 L("ram", "RA", RA, "मुनिवर, द्वीप पर वह महापुरुष कौन थे?", "Munivar, dweep par woh Mahapurush *kaun* the?", pad=.2),
 L("kapil", "AG", AG, "राघव, वह भगवान कपिल थे! उन्होंने क्रोध से नहीं देखा, इसलिए रावण भस्म नहीं हुआ।", "Raghav, woh *Bhagvaan Kapil* the! Unhone krodh se nahi dekha, isliye Ravan *bhasm* nahi hua.", pad=.2),
 L("laut", "N", N, "बहुत देर बाद होश में आकर, रावण अपने मंत्रियों के पास लौट आया।", "Bahut der baad *hosh* mein aakar, Ravan apne *mantriyon* ke paas laut aaya.", pad=.3),
 L("end", "N", N, "अगले भाग में: दुखी स्त्रियों ने रावण को ऐसा श्राप दिया, जो आगे चलकर सच हुआ!", "Agle bhaag mein: dukhi striyon ne Ravan ko aisa *shrap* diya, jo aage chalkar *sach* hua!", pad=3.6),
]
SH = {k[2:]: v for k, v in list(globals().items()) if k.startswith("s_")}
HEAT = dict(hook=3, naach=2, shaiyya=0, lakshmi=0, haath=1, hansi=3, utho=1, kaun=2, uttar=1, amar=2, trilok=0, ram=1, kapil=1, laut=1, end=2)

def mus(n, tl):
    b = np.zeros(n); q = np.arange(n) / SR
    for f, a in ((49, .2), (73.5, .14), (98, .1)): b += a * np.sin(2 * pi * f * q + .4 * np.sin(2 * pi * .2 * q)) * (1 + .3 * np.sin(2 * pi * .13 * q + f))
    sc = [247, 277, 330, 370, 415, 494]; r = random.Random(32)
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
        if n == "hook": wh(s + 1.1, .3, .4); au.add(f, s + 1.5, boom(1.0), .45)
        if n == "naach": chime(s + .3, .2)
        if n == "shaiyya": au.add(f, s + .3, au.bell(523, 2.5), .25)
        if n == "lakshmi": chime(s + .4, .22)
        if n == "hansi": wh(s + .6, .25, 1.0); au.add(f, s + D * .62, boom(1.2), .5)
        if n == "amar": au.add(f, s + .3, boom(.8), .25)
        if n == "trilok": chime(s + .4, .2); chime(s + 2.0, .18)
        if n == "kapil": au.add(f, s + .5, au.bell(440, 3.0), .3)
        if n == "end": wh(s + .2, .3, 1.5); au.add(f, s + 1.0, boom(.9), .3)
if __name__ == "__main__": run("bhaag032", LINES, SH, ("RAMAYAN  |  BHAAG 32", "MAHAPURUSH KA RAHASYA"), mus, fx)
