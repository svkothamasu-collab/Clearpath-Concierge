"""Build a quiz (index.html) + flashcards (cards.html) from a spec, using the user's regular page format.
usage: python3 tools/build.py specs/x.py out/x"""
import sys, json, re, os, base64, io, runpy
from PIL import Image
spec_path, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
S = runpy.run_path(spec_path)
for v in S.get("TRIQ", {}).values():
    if "third" in v: v["photos"] = v["third"]
J = lambda v: json.dumps(v, ensure_ascii=False)
EXT = bool(os.environ.get("EXT"))
def enc(p, key=None):
    if EXT:
        os.makedirs(f"{out}/img", exist_ok=True); im = Image.open(p).convert("RGB")
        if im.width > 1200: im = im.resize((1200, round(im.height * 1200 / im.width)))
        im.save(f"{out}/img/{key}.jpg", "JPEG", quality=80); return f"img/{key}.jpg"
    return enc_inline(p)
def enc_inline(p):
    im = Image.open(p); im = im.convert("RGB") if im.mode not in ("RGB",) else im
    if im.width > 1400: im = im.resize((1400, round(im.height * 1400 / im.width)))
    b = io.BytesIO(); im.save(b, "JPEG", quality=82); return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
def setline(s, name, val):
    pat = re.compile(r"^const " + name + r" = .*$", re.M); assert pat.search(s), name
    return pat.sub(lambda m: f"const {name} = {val};", s, count=1)
def qsraw(s, qs):
    a = s.index("const QS_RAW = ["); b = s.index("\n];\n", a) + 4
    return s[:a] + "const QS_RAW = " + J(qs) + ";\n" + s[b:]
def common(s, qs, imgs, label, secs):
    s = re.sub(r"<title>.*?</title>", f"<title>{S['TITLE']} {label}</title>", s, count=1)
    s = re.sub(r'<div class="kicker">[^<]*', f'<div class="kicker">{S["KICKER"]}' + (" · Flashcards" if label == "Flashcards" else ""), s, count=1)
    s = re.sub(r"<h1>[^<]*</h1>", f"<h1>{S['H1']}</h1>", s, count=1)
    s = qsraw(s, qs)
    s = setline(s, "SECTIONS", J(secs))
    s = setline(s, "IMGS", J(imgs))
    s = setline(s, "DISEASES", J(S.get("DISEASES") or ["no-disease-highlight-placeholder"]))
    s = setline(s, "AREA", J({x: S.get("AREA", {}).get(x, x) for x in secs}))
    s = s.replace("const solo = SECTIONS.slice(0, 5)", f"const solo = SECTIONS.slice(0, {S.get('SOLO', 0)})")
    s = s.replace("neu5j", S["KEY"])
    s = "\n".join(l for l in s.split("\n") if not re.search(r"flagsCleared2|reset[123]\"|One-time reset", l))
    return s
def tri_ans(q):
    T = S.get("TRIQ", {}).get(q[1]);
    return q
os.makedirs(out, exist_ok=True)
QS, FC = S["QS"], S["FC"]
used = lambda maps, extra=(): {k for m in maps for k in m.values()} | set(extra)
IM = S.get("IMGS", {})
# quiz
qk = used([S.get("QIMG", {}), S.get("AIMG", {})])
s = common(open(os.path.join(os.path.dirname(__file__), "../tpl/index.html")).read(), QS, {k: enc(IM[k], k) for k in qk}, "Quiz", S["SECTIONS"])
for n in ("PAIRQ", "ONECOL"): s = setline(s, n, f"new Set({J(S.get(n, []))})")
for n, d in (("SPLIT_EXTRA", []), ("TWO_COL", []), ("EXTRA", {}), ("TABLEQ", {}), ("QIMG", {}), ("AIMG", {}), ("TRIQ", {}), ("CHAIN", {}), ("NUMQ", [])): s = setline(s, n, J(S.get(n, d)))
open(f"{out}/index.html", "w").write(s)
# flashcards
ck = used([S.get("CQIMG", {}), S.get("CAIMG", {})])
c = common(open(os.path.join(os.path.dirname(__file__), "../tpl/cards.html")).read(), FC, {k: enc(IM[k], k) for k in ck}, "Flashcards", S.get("CSECTIONS") or list(dict.fromkeys(x[0] for x in FC)))
c = setline(c, "QIMG", J(S.get("CQIMG", {}))); c = setline(c, "AIMG", J(S.get("CAIMG", {})))
open(f"{out}/cards.html", "w").write(c)
print(out, len(QS), "questions,", len(FC), "flashcards,", len(qk), "+", len(ck), "images,", os.path.getsize(f"{out}/index.html") // 1024, "/", os.path.getsize(f"{out}/cards.html") // 1024, "KB")
