"""Inline the N smallest img/*.jpg referenced by each page as data URIs (artifact file-count limit)."""
import base64, os, re, sys
out, n = sys.argv[1], int(sys.argv[2])
for page in ("index.html", "cards.html"):
    p = os.path.join(out, page); h = open(p).read()
    refs = sorted(set(re.findall(r'img/m[A-Za-z0-9]+\.jpg', h)), key=lambda r: os.path.getsize(os.path.join(out, r)))
    for r in refs[:n]:
        fp = os.path.join(out, r)
        h = h.replace(r, "data:image/jpeg;base64," + base64.b64encode(open(fp, "rb").read()).decode())
        os.remove(fp)
    open(p, "w").write(h)
    print(page, len(refs[:n]), "inlined", os.path.getsize(p) // 1000, "KB")
