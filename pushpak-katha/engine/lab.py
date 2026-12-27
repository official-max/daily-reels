"""Shared engine for the 2D samples: voices + word timings, captions, progress bar, sound, encoding. Drawing is Skia."""
import os, re, sys, math, json, asyncio, subprocess, random, wave
import numpy as np, skia
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); OUT = os.path.join(ROOT, "out"); os.makedirs(OUT, exist_ok=True)
import audio as au
import lookfx                       # water, lamp light, bloom, colour grade per shot (look.py fills it)
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); W, H, FPS, SR = 1080, 1920, 30, 44100
BLACK, BOLD = os.path.join(ROOT, "fonts", "Poppins-Black.ttf"), os.path.join(ROOT, "fonts", "Poppins-Bold.ttf")
M, S = "hi-IN-MadhurNeural", "hi-IN-SwaraNeural"

# ---------------- drawing helpers
def col(c, a=1.0): return skia.Color(int(c[0]), int(c[1]), int(c[2]), int(255 * max(0, min(1, a))))
def mix(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))
def fill(c, a=1.0, blur=0):
    p = skia.Paint(Color=col(c, a), AntiAlias=True)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p
def line(c, w, a=1.0): return skia.Paint(Color=col(c, a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
def vgrad(c, stops, y0=0, y1=H):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [col(s[1]) for s in stops], [s[0] for s in stops]))
    c.drawRect(skia.Rect.MakeLTRB(0, y0, W, y1), p)
def glow(c, x, y, r, rgb, a=1.0):
    p = skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(rgb, a), col(rgb, 0)])); c.drawCircle(x, y, r, p)
def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if close: p.close()
    return p
def smooth(pts, close=True):
    """Closed (or open) smooth curve through the midpoints of pts."""
    p = skia.Path(); n = len(pts); mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    if close:
        p.moveTo(*mid(pts[-1], pts[0]))
        for i in range(n): p.quadTo(*pts[i], *mid(pts[i], pts[(i + 1) % n]))
        p.close()
    else:
        p.moveTo(*pts[0])
        for i in range(1, n - 1): p.quadTo(*pts[i], *(mid(pts[i], pts[i + 1]) if i < n - 2 else pts[-1]))
    return p
def oval(x, y, rx, ry=None):
    ry = rx if ry is None else ry; p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)); return p
INK = (48, 30, 40)
def cel(c, path, rgb, shade=.2, ink=INK, w=7, off=(-12, -12)):
    """Flat cartoon shape: shadow side, lit side, dark outline."""
    c.save(); c.clipPath(path, True); c.drawPaint(fill(mix(rgb, (60, 20, 90), shade))); c.translate(*off); c.drawPath(path, fill(rgb)); c.restore()
    if w: c.drawPath(path, line(ink, w))
def limb(c, pts, w, rgb, ink=INK):
    p = smooth(pts, False); c.drawPath(p, line(ink, w + 13)); c.drawPath(p, line(rgb, w))

# ---------------- voice
async def _speak(lines, d):
    import edge_tts
    for i, ln in enumerate(lines):
        js = f"{d}/{i}.json"; key = [ln["hi"], ln["v"]]
        if os.path.exists(js) and json.load(open(js, encoding="utf-8"))["key"] == [ln["hi"], list(ln["v"])]: continue
        for k in range(4):
            try:
                data, ws = b"", []
                async for x in edge_tts.Communicate(ln["hi"], ln["v"][0], rate=ln["v"][1], pitch=ln["v"][2], boundary="WordBoundary").stream():
                    if x["type"] == "audio": data += x["data"]
                    else: ws.append((x["offset"] / 1e7, (x["offset"] + x["duration"]) / 1e7))
                break
            except Exception:
                if k == 3: raise
                await asyncio.sleep(6)
        open(f"{d}/{i}.mp3", "wb").write(data); json.dump(dict(key=key, words=ws), open(js, "w", encoding="utf-8"))

def build(name, lines):
    """lines: dict(hi, ro, v=(voice, rate, pitch), who, shot, pad). Returns the timeline and voices."""
    d = os.path.join(OUT, "tmp_" + name); os.makedirs(d, exist_ok=True); asyncio.run(_speak(lines, d)); t = .15; out, voices = [], []
    for i, ln in enumerate(lines):
        raw = subprocess.run([FF, "-v", "quiet", "-i", f"{d}/{i}.mp3", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).astype(float); tm = json.load(open(f"{d}/{i}.json", encoding="utf-8"))["words"]; end = tm[-1][1]; x = x[:int((end + .25) * SR)]
        toks = ln["ro"].split(); n = len(tm)
        if n != len(toks):
            print("words differ", i, n, len(toks)); st = [w[0] for w in tm] + [end]
            tm = [(float(np.interp(q / len(toks) * n, range(n + 1), st)), float(np.interp((q + 1) / len(toks) * n, range(n + 1), st))) for q in range(len(toks))]
        env = au.lip_env(x); pre = ln.get("pre", 0); t += pre
        out.append(dict(ln, start=t - pre if i else 0.0, voice=t, vend=t + end, words=[(t + a, t + b, w) for (a, b), w in zip(tm, toks)], env=env))
        voices.append((t, x)); t += end + ln.get("pad", .3)
        out[-1]["end"] = t
    return dict(lines=out, total=t, name=name), voices

# ---------------- captions and frame
def captions(fr, tl, T, y0=1455, hlc=(255, 214, 60)):
    for li, ln in enumerate(tl["lines"]):
        ws = ln["words"]
        if not ((0 if li == 0 else ws[0][0] - .05) <= T <= ws[-1][1] + .2): continue   # line 1 shows from frame 0
        gs, cur = [], []
        for w in ws:
            cur.append(w)
            if len(cur) == 4 or (w[2].strip("*")[-1] in ",.?!" and len(cur) > 1) or sum(len(x[2]) for x in cur) > 18: gs.append(cur); cur = []
        if cur: gs.append(cur)
        g = [g for g in gs if g[0][0] - .05 <= T or g is gs[0]][-1]; pop = min(1, max(0, T - g[0][0] + .05) / .12)
        size = int(84 * (.8 + .2 * pop)); f = ImageFont.truetype(BLACK, size); d = ImageDraw.Draw(fr, "RGBA"); rows, cw, sp = [[]], 0, f.getlength(" ")
        for a, b, w in g:
            s = w.replace("*", "").strip(",."); ww = f.getlength(s)
            if rows[-1] and cw + ww > 900: rows.append([]); cw = 0
            rows[-1].append((a, s, ww, "*" in w)); cw += ww + sp
        y = y0; now = [w[0] for w in g if w[0] <= T + .02]
        for r in rows:
            x = (W - sum(q[2] for q in r) - sp * (len(r) - 1)) / 2
            for a, s, ww, hl in r:
                on = now and a == now[-1]
                if on: d.rounded_rectangle([x - 14, y - 2, x + ww + 14, y + size * 1.28], 20, fill=hlc if hl else (225, 35, 55))
                d.text((x, y), s, font=f, fill=(20, 14, 30) if on and hl else hlc if hl else (255, 255, 255), stroke_width=0 if on and hl else 8, stroke_fill=(20, 14, 26)); x += ww + sp
            y += size * 1.35

def header(fr, T):
    """Small label at the top for the whole video, so a viewer always knows the series, the part and the story:
    [RAMAYAN] [BHAAG 12] / short title. From TITLE = ("RAMAYAN  |  BHAAG 12", "RAVAN KA TAP")."""
    m = re.search(r"(BHAAG|PART|EPISODE)\s*(\d+)", TITLE[0]); show = TITLE[0].split("|")[0].strip() if m else TITLE[0].strip()
    pill = f"BHAAG {m.group(2)}" if m else ""; a = min(1., T / .3); al = int(255 * a); d = ImageDraw.Draw(fr, "RGBA")
    f1 = ImageFont.truetype(BLACK, 54); s2 = 50
    while s2 > 30 and ImageFont.truetype(BLACK, s2).getlength(TITLE[1]) > W - 200: s2 -= 2
    f2 = ImageFont.truetype(BLACK, s2); wa = f1.getlength(show); gap = 22 if pill else 0; wp = f1.getlength(pill) + 44 if pill else 0
    row = wa + gap + wp; x0 = (W - row) / 2; y = 142; bw = max(row, f2.getlength(TITLE[1])) / 2 + 36
    d.rounded_rectangle([W / 2 - bw, y - 14, W / 2 + bw, y + 150], 28, fill=(20, 14, 26, int(150 * a)))
    d.text((x0, y), show, font=f1, fill=(255, 214, 60, al), stroke_width=4, stroke_fill=(20, 14, 26, al))
    if pill:
        px = x0 + wa + gap; d.rounded_rectangle([px, y - 4, px + wp, y + 68], 22, fill=(225, 35, 55, al)); d.text((px + 22, y), pill, font=f1, fill=(255, 255, 255, al))
    d.text((W / 2, y + 86), TITLE[1], font=f2, fill=(255, 255, 255, al), anchor="ma", stroke_width=4, stroke_fill=(20, 14, 26, al))

def hook_text(name):
    """The curiosity question of this part, shown big on the first frame: yt_title of scripts/NNN.json without
    ' | Ramayan Bhaag N #shorts' (e.g. 'RAVAN KI APNI BEHEN KO KAUN UTHA LE GAYA?')."""
    m = re.search(r"(\d+)$", name or "")
    try: t = json.load(open(os.path.join(ROOT, "scripts", f"{int(m.group(1)):03d}.json"), encoding="utf-8")).get("yt_title", "")
    except (OSError, ValueError, AttributeError): return ""
    return re.sub(r"#\w+", "", t.split("|")[0]).strip().upper()

def hook_card(fr, T):
    """First seconds (frame 0 = what the feed shows): the hook question BIG at the top over a dark fade, with
    [RAMAYAN] [BHAAG N]; it stays while line 1 is spoken, then the small header() takes over. True while shown."""
    ln = TL["lines"][0]; t1 = ln["vend"] + .35
    if not HOOK or T > t1 + .3: return False
    a = 1.0 if T <= t1 else 1 - (T - t1) / .3; al = int(255 * a)
    top = Image.new("RGBA", (W, 620)); dt = ImageDraw.Draw(top)
    for y in range(620): dt.line([(0, y), (W, y)], fill=(12, 6, 18, int(225 * a * (1 - (y / 620) ** 1.6))))
    fr.paste(top, (0, 0), top); d = ImageDraw.Draw(fr, "RGBA")
    m = re.search(r"(BHAAG|PART|EPISODE)\s*(\d+)", TITLE[0]); show = TITLE[0].split("|")[0].strip()
    pill = f"{show}  |  BHAAG {m.group(2)}" if m else show; f1 = ImageFont.truetype(BLACK, 40); pw = f1.getlength(pill) / 2 + 30
    d.rounded_rectangle([W / 2 - pw, 136, W / 2 + pw, 196], 30, fill=(225, 35, 55, al)); d.text((W / 2, 166), pill, font=f1, fill=(255, 255, 255, al), anchor="mm")
    words = HOOK.split()
    for size in range(104, 58, -4):                       # biggest size that fits in 3 lines
        f = ImageFont.truetype(BLACK, size); rows = [[]]
        for w in words:
            if rows[-1] and f.getlength(" ".join(rows[-1] + [w])) > W - 110: rows.append([])
            rows[-1].append(w)
        if len(rows) <= 3: break
    pop = 1 + .06 * math.sin(min(1, T / .5) * math.pi) * (T > 0)    # full size on frame 0, small pulse after
    f = ImageFont.truetype(BLACK, int(size * pop)); y = 222
    for i, r in enumerate(rows):
        d.text((W / 2, y), " ".join(r), font=f, fill=(255, 214, 60, al) if i == len(rows) - 1 else (255, 255, 255, al), anchor="ma",
               stroke_width=max(6, size // 11), stroke_fill=(16, 8, 22, al)); y += int(size * 1.12)
    return True

# ---------------- film look (2026-12-16, user: "more like a real cartoon"): applied to every scene picture, under the text
_VIG = None
def polish(fr, u, inward=True):
    """Slow camera move over one shot (u = 0..1 through it, push-in or pull-out), soft glow on bright parts,
    richer colour, gentle contrast, warm light and a vignette."""
    global _VIG
    e = u * u * (3 - 2 * u); z = 1 + .045 * (e if inward else 1 - e)
    if z > 1.001:
        w, h = W / z, H / z; x0 = (W - w) / 2; y0 = (H - h) * .42
        fr = fr.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))
    if _VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H * .45) / (H * .6)) ** 2)
        _VIG = (1 - .3 * np.clip((r - .55) / .6, 0, 1) ** 1.4)[..., None]
    a = np.asarray(fr, np.float32) / 255
    b = np.asarray(fr.resize((W // 8, H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR), np.float32) / 255
    a = 1 - (1 - a) * (1 - np.clip((b - .6) * 1.6, 0, 1) * .35)              # glow (screen blend of the bright parts)
    l = (a @ np.array([.299, .587, .114], np.float32))[..., None]
    a = l + (a - l) * 1.12                                                    # saturation
    a = np.clip(a, 0, 1); a = a + (a * a * (3 - 2 * a) - a) * .3              # soft S-curve contrast
    a = a * np.array([1.03, 1.0, .95], np.float32) * _VIG                     # warm light, vignette
    return Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))

class Talk(float):
    """Mouth opening of this frame; .g = speech energy smoothed over ~0.4 s (for hand gestures and nods, rig.body)."""
    g = 0.

def frame(T):
    tl = TL; lines = tl["lines"]; i = next((k for k, l in enumerate(lines) if T < l["end"]), len(lines) - 1); ln = lines[i]
    talk = Talk(0.0)
    if ln["voice"] <= T < ln["vend"]:
        k = int((T - ln["voice"]) * FPS); ev = ln["env"]; talk = Talk(ev[k] if k < len(ev) else 0)
        win = ev[max(0, k - 6):k + 7]; talk.g = sum(win) / len(win) if win else 0.   # smooth speech energy, drives gestures
    def shot(l, TT):
        s = skia.Surface(W, H); c = s.getCanvas(); c.clear(skia.ColorBLACK); lookfx.begin(TT)
        SHOTS[l["shot"]](c, TT - l["start"], l["end"] - l["start"], {l["who"]: talk if l is ln else 0}, TT)
        return lookfx.post(Image.fromarray(s.toarray(colorType=skia.kRGBA_8888_ColorType)).convert("RGB"))
    fr = shot(ln, T); k = T - ln["start"]
    if i and k < .22 and lines[i - 1]["shot"] != ln["shot"]:
        fr = Image.blend(shot(lines[i - 1], T), fr, k / .22)
    a, b = i, i                                                   # this shot = consecutive lines with the same scene
    while a and lines[a - 1]["shot"] == ln["shot"]: a -= 1
    while b + 1 < len(lines) and lines[b + 1]["shot"] == ln["shot"]: b += 1
    s0, s1 = lines[a]["start"], lines[b]["end"]; seg = sum(1 for q in range(1, a + 1) if lines[q]["shot"] != lines[q - 1]["shot"])
    fr = polish(fr, min(1, max(0, (T - s0) / max(.5, s1 - s0))), seg % 2 == 0)
    d = ImageDraw.Draw(fr, "RGBA")
    d.rounded_rectangle([60, 110, W - 60, 120], 5, fill=(255, 255, 255, 70)); d.rounded_rectangle([60, 110, 60 + max(10, (W - 120) * T / tl["total"]), 120], 5, fill=(255, 205, 30, 255))
    if not hook_card(fr, T): header(fr, T)
    captions(fr, tl, T)
    e0 = tl["lines"][-1]["vend"] + .3
    if T > e0 and tl["total"] - e0 > 1.2:                      # end card
        al = int(255 * min(1, (T - e0) / .25)); d = ImageDraw.Draw(fr, "RGBA"); d.text((W / 2, 1330), "Aisi aur kahaniyon ke liye", font=ImageFont.truetype(BOLD, 56), fill=(255, 255, 255, al), anchor="ma", stroke_width=7, stroke_fill=(20, 14, 26, al))
        d.rounded_rectangle([260, 1430, 820, 1560], 65, fill=(225, 35, 55, al), outline=(255, 255, 255, al), width=6); d.text((W / 2, 1446), "SUBSCRIBE", font=ImageFont.truetype(BLACK, 70), fill=(255, 255, 255, al), anchor="ma")
    if T > tl["total"] - .3: fr = Image.blend(fr, Image.new("RGB", (W, H)), min(1, (T - tl["total"] + .3) / .3))
    return fr

def sound(tl, voices, path, music, fxs):
    n = int((tl["total"] + .3) * SR); voice, fx = np.zeros(n), np.zeros(n); bed = music(n, tl)
    au.add(fx, 0.0, au.hook_hit(), .45)                         # nagada + chime on the very first frame
    for t0, x in voices: au.add(voice, t0, x / (np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)) + 1e-9) * .13)
    fxs(fx, tl); a = np.abs(voice); w = int(.25 * SR); cs = np.cumsum(np.r_[0, a]); env = np.zeros(n); env[w // 2:w // 2 + n - w + 1] = (cs[w:] - cs[:-w]) / w
    bed *= (1 - .5 * np.clip(env / .05, 0, 1)) * np.clip((tl["total"] - np.arange(n) / SR) / .8, 0, 1)
    m = voice + bed * .16 + fx * .5; m /= max(1, np.abs(m).max() / .97)
    with wave.open(path, "wb") as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(np.repeat((m * 32767).astype(np.int16)[:, None], 2, 1).tobytes())

def init(tl, shots, title):
    global TL, SHOTS, TITLE, HOOK
    TL, SHOTS, TITLE, HOOK = tl, shots, title, hook_text(tl.get("name"))
def raw(fi): return frame(fi / FPS).tobytes()

def main(name, lines, shots, title, music, fxs):
    tl, voices = build(name, lines); init(tl, shots, title); print(name, round(tl["total"], 1), "s")
    frame(0.0).save(os.path.join(OUT, f"poster_{name}.jpg"), quality=92)      # first frame = YouTube thumbnail
    if "preview" in sys.argv:
        sh = Image.new("RGB", (240 * 8, 427 * 4))
        for i in range(32): sh.paste(frame(tl["total"] * (i + .5) / 32).resize((240, 427)), ((i % 8) * 240, (i // 8) * 427))
        sh.save(os.path.join(OUT, f"preview_{name}.jpg"), quality=88); return
    wav = os.path.join(OUT, f"tmp_{name}", "mix.wav"); sound(tl, voices, wav, music, fxs)
    p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium",
                          "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", os.path.join(OUT, f"sample_{name}.mp4")], stdin=subprocess.PIPE)
    with Pool(min(8, os.cpu_count()), initializer=init, initargs=(tl, shots, title)) as pool:
        for b in pool.imap(raw, range(int(tl["total"] * FPS)), chunksize=6): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
