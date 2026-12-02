"""Test sheet for sitting on the throne: bhaag001's s_swagat (Ram sits, rises, steps down) and seated() for a few kings.
    python engine/seatcheck.py            -> state/seatcheck.jpg (kept in the repo so it can be looked at after a GitHub run)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bhaag001 as b, lab, skia
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def still(fn):
    s = skia.Surface(lab.W, lab.H); c = s.getCanvas(); c.clear(skia.ColorBLACK); fn(c)
    return Image.fromarray(s.toarray(colorType=skia.kRGBA_8888_ColorType)).convert("RGB").resize((360, 640))
def king(who, arms):
    def f(c):
        b.cam(c, 1.02, 540, 1090); b.bg(c, "sabha", b.p_sabha); b.seated(c, who, 5.0, arms=arms, talk=.4 if arms == "talk" else 0); b.vig(c)
    return f
fr = [still(lambda c, t=t: b.s_swagat(c, t, 3.5, {}, 20 + t)) for t in (0, .8, 1.6, 2.3, 2.42, 3.3)]
fr += [still(king("ravan", "talk")), still(king("dashrath", "abhay"))]
sheet = Image.new("RGB", (360 * 4, 640 * 2))
for i, im in enumerate(fr): sheet.paste(im, ((i % 4) * 360, (i // 4) * 640))
out = os.path.join(ROOT, "state", "seatcheck.jpg"); sheet.save(out, quality=85); print("saved", out)
