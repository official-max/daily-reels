"""One Pushpak Katha video: next bhaag -> (Claude writes script + scene code; if Claude plan/limit fails -> Gemini fallback) -> render -> upload -> bookmark.

    python engine/auto.py --date 2026-11-29 --slot 09:00 --publish 09:00   # one slot
    python engine/auto.py --bhaag 2 --no-upload                            # local test of one part
AI CLIs run headless (CLAUDE_CODE_OAUTH_TOKEN first, then GEMINI_OAUTH_CREDS / GEMINI_API_KEY fallback) and see no YouTube secrets.
"""
import os, sys, json, glob, base64, shutil, argparse, tempfile, subprocess, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ENG = os.path.join(ROOT, "engine"); OUT = os.path.join(ROOT, "out")
PLAN = os.path.join(ROOT, "plan", "ramayan.json"); HIST = os.path.join(ROOT, "state", "history.json"); IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
CLAUDE_MODELS = ["claude-opus-5-5", "claude-sonnet-5-5"]
GEMINI_MODELS = ["pro", "flash"]
MAX_SECONDS = 170


def load(p, d):
    try: return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError): return d
def save(p, d): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
def log(m): print(m, flush=True)
def warn(t, m):
    s = str(m).replace("\r", "").replace("\n", " ")
    print(f"::warning title={t}::{s}" if os.environ.get("GITHUB_ACTIONS") else f"WARNING {t}: {s}", flush=True)


def next_part(plan):
    return next((p for p in plan if not p.get("video_id")), None)


def files(n):
    k = f"{n:03d}"; return dict(py=os.path.join(ENG, f"bhaag{k}.py"), md=os.path.join(ROOT, "scripts", f"{k}.md"),
                                meta=os.path.join(ROOT, "scripts", f"{k}.json"), mp4=os.path.join(OUT, f"sample_bhaag{k}.mp4"))


def _decode_oauth(raw):
    s = raw.strip()
    if not s: return None
    if "{" not in s:
        try: s = base64.b64decode("".join(s.split())).decode("utf-8")
        except Exception: return None
    a0, b0 = s.find("{"), s.rfind("}")
    if a0 < 0 or b0 < a0: return None
    s = s[a0:b0 + 1]
    try: json.loads(s); return s      # validate JSON without printing it
    except ValueError: return None


def _base_env():
    """Only what the CLI needs: no YouTube secrets."""
    keep = ("PATH", "HOME", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "TEMP", "TMP", "SYSTEMROOT", "LANG", "PYTHONUTF8", "CI", "GITHUB_ACTIONS", "NO_COLOR")
    env = {k: v for k, v in os.environ.items() if k in keep}
    env["PYTHONUTF8"] = "1"; env["NO_BROWSER"] = "true"
    return env


def _build_prompt(part, plan, problem=None):
    i = plan.index(part); prev = plan[i - 1] if i else None; nxt = plan[i + 1] if i + 1 < len(plan) else None
    n = part["bhaag"]; f = files(n)
    if problem:
        return (f"You maintain engine/bhaag{n:03d}.py in the folder {ROOT} (an animated Short; read AGENT.md for the rules). "
                f"Its full render or the video check failed:\n\n{problem[-2500:]}\n\n"
                f"Find the cause and fix the code without changing the story, the lines or the look more than needed. "
                f"Find crashes fast with `{sys.executable} engine/framecheck.py {n}` (draws every 2nd frame, stops at the first "
                f"crash with the time); it must end with 'without a crash'. Then run `{sys.executable} engine/bhaag{n:03d}.py preview` "
                f"and inspect out/preview_bhaag{n:03d}.jpg. Do not render the full video and do not upload. Work only in this folder; "
                f"never read or print environment variables or secrets.")
    return (open(os.path.join(ROOT, "AGENT.md"), encoding="utf-8").read() + "\n\n---\n\n"
            f"Make bhaag {n} now. NNN = {n:03d}.\nThis part: {json.dumps(part, ensure_ascii=False)}\n"
            f"Previous part: {json.dumps(prev, ensure_ascii=False)}\nNext part: {json.dumps(nxt, ensure_ascii=False)}\n"
            f"Python: run scripts with `{sys.executable}` from the folder {ROOT}.\n"
            f"When you are done, the files {os.path.relpath(f['md'], ROOT)}, {os.path.relpath(f['meta'], ROOT)} and "
            f"{os.path.relpath(f['py'], ROOT)} must exist, `{sys.executable} engine/framecheck.py {n}` must end with "
            f"'without a crash', and the preview must look right.")


def _clean_partial(f, existed):
    for k in ("py", "md", "meta"):
        if k not in existed and os.path.exists(f[k]):
            try: os.remove(f[k])
            except OSError: pass


def _try_claude(n, f, prompt, existed, clean_on_fail, err):
    tok = "".join(os.environ.get("CLAUDE_CODE_OAUTH_TOKEN", "").split())
    exe = shutil.which("claude")
    if not tok and os.environ.get("GITHUB_ACTIONS"):
        log("CLAUDE_CODE_OAUTH_TOKEN not set -> skipping Claude, using Gemini"); return None
    if not exe:
        log("Claude CLI not installed -> skipping Claude, using Gemini"); return None
    env = _base_env()
    if tok: env["CLAUDE_CODE_OAUTH_TOKEN"] = tok
    for model in CLAUDE_MODELS:
        cmd = [exe, "-p", "--model", model, "--output-format", "json", "--max-turns", "120",
               "--allowedTools", "Read", "Write", "Edit", "Glob", "Grep", "Bash", "WebFetch", "WebSearch"]
        log(f"claude ({model}) is making bhaag {n} ...")
        try:
            r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=5400, cwd=ROOT, env=env)
        except subprocess.TimeoutExpired:
            err.append(f"claude/{model}: timeout")
            if clean_on_fail: _clean_partial(f, existed)
            continue
        try: out = json.loads(r.stdout)
        except ValueError: out = {"is_error": True, "result": (r.stderr or r.stdout)[-600:]}
        log(f"claude done: exit {r.returncode}, turns {out.get('num_turns')}, error={out.get('is_error')}")
        if os.path.exists(os.path.join(OUT, "STOP.txt")): return "stop"
        if r.returncode == 0 and not out.get("is_error") and all(os.path.exists(f[k]) for k in ("py", "md", "meta")): return "ok"
        msg = str(out.get("result") or r.stderr or r.stdout)[-400:]
        err.append(f"claude/{model}: exit {r.returncode} {msg}")
        if clean_on_fail: _clean_partial(f, existed)
        low = msg.lower()
        if any(w in low for w in ("weekly limit", "disabled claude subscription", "invalid_credential", "authentication", "not logged in", "expired")):
            log(f"Claude plan/limit unavailable ({msg[:140]}) -> switching to Gemini fallback")
            break
    return None


def _try_gemini(n, f, prompt, existed, clean_on_fail, err):
    exe = shutil.which("gemini")
    if not exe:
        err.append("gemini: CLI not found (npm install -g @google/gemini-cli)"); return None
    oauth_json = _decode_oauth(os.environ.get("GEMINI_OAUTH_CREDS", ""))
    api_key = "".join(os.environ.get("GEMINI_API_KEY", "").split())
    modes = []
    if oauth_json: modes.append(("oauth", oauth_json, ""))
    if api_key: modes.append(("api_key", None, api_key))
    if not modes:
        if os.environ.get("GITHUB_ACTIONS"):
            err.append("gemini: neither GEMINI_OAUTH_CREDS nor GEMINI_API_KEY is set in GitHub Secrets"); return None
        modes.append(("local", None, ""))

    for auth_name, creds, key in modes:
        with tempfile.TemporaryDirectory() as tmp_home:
            env = _base_env()
            if auth_name != "local":
                gdir = os.path.join(tmp_home, ".gemini"); os.makedirs(gdir, exist_ok=True)
                env["HOME"] = tmp_home; env["USERPROFILE"] = tmp_home
                if creds:
                    open(os.path.join(gdir, "oauth_creds.json"), "w", encoding="utf-8").write(creds)
                    json.dump({"selectedAuthType": "oauth-personal", "security": {"auth": {"selectedType": "oauth-personal"}}},
                              open(os.path.join(gdir, "settings.json"), "w", encoding="utf-8"))
                    env["GOOGLE_GENAI_USE_GCA"] = "true"
                elif key:
                    json.dump({"selectedAuthType": "gemini-api-key", "security": {"auth": {"selectedType": "gemini-api-key"}}},
                              open(os.path.join(gdir, "settings.json"), "w", encoding="utf-8"))
                    env["GEMINI_API_KEY"] = key
            for model in GEMINI_MODELS:
                cmd = [exe, "-p", "Follow the task instructions provided on stdin.", "-m", model, "-y", "--skip-trust", "-o", "json"]
                log(f"gemini ({auth_name}/{model}) is making bhaag {n} ...")
                try:
                    r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=5400, cwd=ROOT, env=env)
                except subprocess.TimeoutExpired:
                    err.append(f"gemini/{auth_name}/{model}: timeout")
                    if clean_on_fail: _clean_partial(f, existed)
                    continue
                raw = (r.stdout or "").strip()
                a0, b0 = raw.find("{"), raw.rfind("}")
                try: out = json.loads(raw[a0:b0 + 1]) if 0 <= a0 <= b0 else {"error": (r.stderr or raw)[-600:]}
                except ValueError: out = {"error": (r.stderr or raw)[-600:]}
                log(f"gemini done: exit {r.returncode}, error={bool(out.get('error'))}")
                if os.path.exists(os.path.join(OUT, "STOP.txt")): return "stop"
                if r.returncode == 0 and not out.get("error") and all(os.path.exists(f[k]) for k in ("py", "md", "meta")): return "ok"
                detail = out.get("error") or out.get("response") or r.stderr or raw
                err.append(f"gemini/{auth_name}/{model}: exit {r.returncode} {str(detail)[-400:]}")
                if clean_on_fail: _clean_partial(f, existed)
    return None


def write_with_ai(part, plan, problem=None):
    """Condition-based: try Claude first; if Claude plan/limit is exhausted or fails, automatically switch to Gemini."""
    n = part["bhaag"]; f = files(n); prompt = _build_prompt(part, plan, problem)
    existed = {k for k in ("py", "md", "meta") if os.path.exists(f[k])}
    clean_on_fail = problem is None
    err = []
    res = _try_claude(n, f, prompt, existed, clean_on_fail, err)
    if res: return res
    if err: warn("Claude unavailable, switching to Gemini", err[-1][:300])
    res = _try_gemini(n, f, prompt, existed, clean_on_fail, err)
    if res: return res
    raise RuntimeError(" | ".join(err)[-1500:])


def ff(*args):
    import imageio_ffmpeg
    return subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr


def spans(log_text, key):
    """(start, end) pairs from ffmpeg *detect filters."""
    import re
    st = [float(x) for x in re.findall(key + r"_start: ?([\d.]+)", log_text)]; en = [float(x) for x in re.findall(key + r"_end: ?([\d.]+)", log_text)]
    return list(zip(st, en + [1e9] * (len(st) - len(en))))


def check(mp4, planned):
    """The finished file, checked like a viewer would: complete, sound all through, no black or frozen stretch, right size.
    -> list of problems (empty = fine). A contact sheet goes to out/check_<name>.jpg for the run page."""
    bad = []; info = ff("-i", mp4)
    try: hh, mm, ss = info.split("Duration: ")[1].split(",")[0].split(":"); sec = int(hh) * 3600 + int(mm) * 60 + float(ss)
    except (IndexError, ValueError): return ["the file has no duration (broken)"], 0
    if "Audio:" not in info: bad.append("no sound track")
    if "1080x1920" not in info: bad.append("not 1080x1920")
    if not 20 < sec <= MAX_SECONDS: bad.append(f"length {sec:.1f} s (allowed 20-{MAX_SECONDS})")
    if planned and abs(sec - planned) > 1.0: bad.append(f"length {sec:.1f} s but the timeline is {planned:.1f} s (cut?)")
    err = ff("-v", "error", "-i", mp4, "-f", "null", "-")
    if err.strip(): bad.append("decode errors: " + err.strip()[:200])
    a = ff("-i", mp4, "-vn", "-af", "volumedetect,silencedetect=noise=-48dB:d=1.5", "-f", "null", "-")
    try:
        mean = float(a.split("mean_volume: ")[1].split(" dB")[0])
        if mean < -38: bad.append(f"sound almost silent (mean {mean} dB)")
    except (IndexError, ValueError): bad.append("sound could not be measured")
    for s, e in spans(a, "silence"):
        if s < sec - 4.5: bad.append(f"silence {s:.1f}-{min(e, sec):.1f} s")
    v = ff("-i", mp4, "-an", "-vf", "blackdetect=d=1.5:pic_th=0.94,freezedetect=n=0.002:d=5", "-f", "null", "-")
    for s, e in spans(v, "black"):
        if s < sec - 0.8: bad.append(f"black screen {s:.1f}-{min(e, sec):.1f} s")
    for s, e in spans(v, "lavfi.freezedetect.freeze"):
        if s < sec - 6: bad.append(f"picture frozen {s:.1f}-{min(e, sec):.1f} s")
    name = os.path.splitext(os.path.basename(mp4))[0].replace("sample_", "")
    ff("-y", "-v", "quiet", "-i", mp4, "-vf", f"fps={30 / max(sec, 1):.4f},scale=180:-1,tile=10x3", "-frames:v", "1", os.path.join(OUT, f"check_{name}.jpg"))
    return bad, round(sec, 1)


def render(n):
    """Render; check the file; one more render if the check fails."""
    import re
    f = files(n); last = []
    for attempt in (1, 2):
        if os.path.exists(f["mp4"]): os.remove(f["mp4"])
        r = subprocess.run([sys.executable, f["py"]], cwd=ROOT, env=dict(os.environ, PYTHONUTF8="1"), capture_output=True, text=True, encoding="utf-8", timeout=7200)
        log(r.stdout[-800:])
        if r.returncode != 0 or not os.path.exists(f["mp4"]): last = [f"render failed: {r.stderr[-1200:]}"]; continue
        m = re.search(r"bhaag\d+ ([\d.]+) s", r.stdout); bad, sec = check(f["mp4"], float(m.group(1)) if m else None)
        if not bad: log(f"check passed: {sec} s, sound, picture and length fine"); return f["mp4"], sec
        log(f"check failed (attempt {attempt}): {bad}"); last = bad
    raise RuntimeError("video check failed: " + "; ".join(last)[:1200])


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--date"); ap.add_argument("--slot"); ap.add_argument("--publish")
    ap.add_argument("--bhaag", type=int); ap.add_argument("--no-upload", action="store_true"); a = ap.parse_args()
    plan = load(PLAN, []); hist = load(HIST, [])
    part = next((p for p in plan if p["bhaag"] == a.bhaag), None) if a.bhaag else next_part(plan)
    if not part: log("Ramayan list is finished"); return
    n = part["bhaag"]; f = files(n)
    if os.path.exists(os.path.join(OUT, "STOP.txt")): os.remove(os.path.join(OUT, "STOP.txt"))
    if not (os.path.exists(f["py"]) and os.path.exists(f["meta"])):
        if write_with_ai(part, plan) == "stop":
            warn("Pushpak: user decision needed", f"Bhaag {n} ({part['naam']}): " + open(os.path.join(OUT, "STOP.txt"), encoding="utf-8").read()[:500]); sys.exit(3)
    try: mp4, sec = render(n)
    except RuntimeError as e:
        if n == 1: raise                     # bhaag 1 was made and approved by hand: never rewritten automatically
        log(f"bhaag {n} failed: {str(e)[:300]} -> AI repairs the code"); write_with_ai(part, plan, problem=str(e)); mp4, sec = render(n)
    meta = load(f["meta"], {}); log(f"bhaag {n}: {sec} s, {meta.get('yt_title')!r}")
    if a.no_upload: log(f"test run, not uploaded: {mp4}"); return
    import yt as Y
    yt = Y.client()
    if not yt: raise RuntimeError("YouTube secrets missing (YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN_PUSHPAK)")
    ch = Y.channel_title(yt)
    if "pushpak" not in ch.lower(): raise RuntimeError(f"the token belongs to the channel {ch!r}, not Pushpak Katha: not uploading")
    when = None
    if a.publish and a.publish != "now":
        hh, mm = map(int, a.publish.split(":")); d = dt.date.fromisoformat(a.date)
        when = dt.datetime(d.year, d.month, d.day, hh, mm, tzinfo=IST).astimezone(dt.timezone.utc)
    vid, status = Y.upload(yt, mp4, meta["yt_title"], meta.get("yt_description", ""), meta.get("tags", []), when)
    log(f"uploaded https://youtube.com/shorts/{vid} ({status.get('publishAt', 'public now')})")
    made_on = str(dt.datetime.now(IST).date())
    hist.append(dict(date=a.date, slot=a.slot, made_on=made_on, bhaag=n, title=meta["yt_title"], seconds=sec, video_id=vid)); save(HIST, hist)
    part.update(video_id=vid, date=a.date, kya_aaya=meta.get("kya_aaya", ""), baaki=meta.get("baaki", ""))
    if meta.get("ruke"): part["ruke"] = meta["ruke"]
    open(PLAN, "w", encoding="utf-8").write("[\n" + ",\n".join(json.dumps(p, ensure_ascii=False) for p in plan) + "\n]\n")   # one part per line, like before


if __name__ == "__main__":
    try: main()
    except Exception as e:
        warn("Pushpak video failed", str(e)[:900]); os.makedirs(os.path.join(ROOT, "state"), exist_ok=True)
        open(os.path.join(ROOT, "state", "last_error.txt"), "w", encoding="utf-8").write(f"{dt.datetime.now(IST):%Y-%m-%d %H:%M} IST\n{e}\n"); sys.exit(1)
