"""Turn the Neurology Final Sort into quiz + flashcard specs, one per exam, keeping each card's own wording.
Practice-question cards -> quiz questions; flashcard cards -> flashcards; duplicates skipped.
usage: python3 tools/gen_sort.py <sorted.json> <notes.json> <media dir> <img out dir> <specs dir>"""
import sys, json, re, random, collections, os, html, math, runpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from io_masks_lib import groups, masked
from PIL import Image
SORTED, NOTES, MEDIA, IMG, SPECS = sys.argv[1:6]
random.seed(7)
rows = json.load(open(SORTED))
EXAMS = [("e12", "Exams 1 & 2"), ("e3", "Exam 3"), ("e4", "Exam 4"), ("e5", "Exam 5")]
TOPICS = [("Hemispheres, blood supply & strokes", ["Cerebral Hemispheres & Vascular Supply", "Strokes", "Cortical Syndromes"]),
  ("Brain environs & imaging", ["Brain Environs", "Intro to Neuroradiology"]),
  ("Brainstem & cranial nerves", ["Brainstem, CNs, & Spine", "Cranial Neuropathies", "Brainstem Syndromes"]),
  ("Spinal cord & roots", ["Spine Motor & Sensory", "Spinal Cord Syndromes", "Spinal Root Syndromes"]),
  ("Cerebellum & tremor", ["Cerebellum", "Cerebellar Disorders"]),
  ("Basal ganglia & movement disorders", ["Basal Ganglia & Ear", "Movement Disorders"]),
  ("Neurotransmitters & histology", ["Brain NTs part 1", "Brain NTs part 2", "Brain NTs part 3", "Brain NTs part 4", "Brain NTs part 5", "Brain NTs part 6", "CNS Histology"]),
  ("Limbic system, dementia & delirium", ["Limbic System", "Dementia/Delirium"]),
  ("Neuro exam, coma & seizures", ["The Neurological Exam", "Stupor & Coma", "Seizures and Epilepsy"]),
  ("Nerves, tumors & neurosurgery", ["Peripheral Nerves", "Brain Tumors", "Neurosurgery"]),
  ("Visual system & neuro-ophthalmology", ["Visual System", "Neuro-ophthalmology"]),
  ("Hypothalamus, headaches & neuroimmunology", ["Hypothalamus & Pituitary Disease", "Headaches", "Neuroimmunology"])]
EXCLUDE = {"CT & MRI Images", "Workbook", "In-class Practice Quiz"}
LEC = [l for _, ls in TOPICS for l in ls]
TOPIC = {l: t for t, ls in TOPICS for l in ls}
if os.environ.get("MERGED"): EXAMS = [("all", "")]
CZ = re.compile(r"\{\{c(\d+)::(.*?)(?:::([^}]*?))?\}\}")
def tidy(s):
    s = s.replace(" ; ", "\n").replace(";\n", "\n").strip(" ;\n")
    return re.sub(r"\n{2,}", "\n", re.sub(r"[ \t]+", " ", s)).strip()
def imgs(s): return re.findall(r"\[IMG ([^\]]+)\]", s)
def noimg(s): return re.sub(r"\s*\[IMG [^\]]+\]\s*", " ", s)
def blanks(t): return [(m.group(2).strip(" ;"), (m.group(3) or "").strip()) for m in CZ.finditer(t)]
def blanked(t, numbered=False):
    k = [0]
    def r(m):
        k[0] += 1; h = (m.group(3) or "").strip()
        return ("(" + str(k[0]) + ") " if numbered else "") + "_____" + (f" ({h})" if h else "")
    return CZ.sub(r, t)
def filled(t): return CZ.sub(lambda m: m.group(2), t)
def ansfmt(a): return tidy(a)
def enc_key(name):
    k = "m" + re.sub(r"[^A-Za-z0-9]", "", name)[:24]
    return k
for code, ex in EXAMS:
    R = [r for r in rows if r["deck"].startswith(ex) and not r.get("dup_of") and r["deck"].split(" / ", 1)[1] not in EXCLUDE]
    R.sort(key=lambda r: LEC.index(r["deck"].split(" / ", 1)[1]))
    decks = list(dict.fromkeys(r["deck"] for r in R))
    stems = {}
    toks = lambda t: set(w for w in re.findall(r"[a-z]{3,}", noimg(t).lower()))
    pool = collections.defaultdict(list)   # single-blank answers per deck, for wrong choices
    for r in R:
        b = blanks(r["text"].split("||")[0])
        if len({x[0].lower() for x in b}) == 1: pool[r["deck"]].append(ansfmt(b[0][0])); stems[ansfmt(b[0][0])] = toks(blanked(r["text"].split("||")[0]))
        elif not b and "||" in r["text"] and noimg(r["text"].split("||")[1]).strip():
            x = ansfmt(noimg(r["text"].split("||")[1])); pool[r["deck"]].append(x); stems[x] = toks(r["text"].split("||")[0])
    allpool = [x for v in pool.values() for x in v]
    QS, FC, QIMG, AIMG, CQIMG, CAIMG, IMGS, EXTRA, VISM = [], [], {}, {}, {}, {}, {}, {}, []
    seen = set()
    def uniq(t):
        u, k = t, 2
        while u in seen: u = f"{t} (card {k})"; k += 1
        seen.add(u); return u
    def addimg(name):
        p = os.path.join(MEDIA, name)
        if not os.path.exists(p) or name.endswith(".svg"): return None
        k = enc_key(name); IMGS[k] = p; return k
    def wrongs(ans, deck, stem):
        isnum = bool(re.search(r"\d", ans)); nw = len(ans.split())
        cand = [x for x in dict.fromkeys(pool[deck] + allpool) if x.lower() != ans.lower() and x.lower() not in stem.lower() and len(x) < 160]
        same = [x for x in cand if x in pool[deck]]
        last = ans.lower().split()[-1] if ans.split() else ""
        bad = lambda x: bool(re.search(r"\b(to|of|the|and|in|a|by|with)$", x.lower())) or len(x) < 2 or "{{" in x or "\n" in x
        cand = [x for x in cand if not bad(x)]
        st = toks(stem)
        def sib(x):
            o = stems.get(x); return -round(len(st & o) / max(1, len(st | o)), 1) if o else 0
        def score(x):
            return (sib(x), 0 if x in same else 1,
                    0 if (x.split() and x.lower().split()[-1] == last) else 1,
                    0 if x[:1].isupper() == ans[:1].isupper() else 1,
                    0 if bool(re.search(r"\d", x)) == isnum else 1,
                    min(3, abs(len(x.split()) - nw)), random.random())
        return sorted(cand, key=score)[:3]
    for r in sorted(R, key=lambda r: decks.index(r["deck"])):
        lec = r["deck"].split(" / ", 1)[1]; sec = TOPIC[lec]
        front, _, back = r["text"].partition("||")
        qi, ai = imgs(front), imgs(back)
        extra = tidy(noimg(back))
        b = blanks(front)
        src = f"Source: your {lec} card ({r['deck'].split(' / ')[0]})."
        if r["mode"] == "PQ" and (b or extra):
            answers = list(dict.fromkeys(x[0] for x in b))
            if not b:   # basic card: front is the question, back is the answer
                stem, ans, why = tidy(noimg(front)), extra, src
                w = wrongs(ans, r["deck"], stem); t = uniq(stem or "Identify this image."); QS.append([sec, t, ans, w, why])
            elif len(answers) == 1:
                a = ansfmt(answers[0]); stem = tidy(noimg(blanked(front)))
                tf = a.upper() in ("TRUE", "FALSE")
                w = [("FALSE" if a.upper() == "TRUE" else "TRUE")] if tf else wrongs(a, r["deck"], stem)
                t = uniq(stem); QS.append([sec, t, a, w, ((extra + "\n") if extra else "") + src])
            else:
                stem = tidy(noimg(blanked(front, True))); t = uniq("Complete the card (fill in the blanks): " + stem)
                rws = [[f"Blank {i+1}", ansfmt(x[0])] for i, x in enumerate(b)]
                QS.append([sec, t, " | ".join(x[1] for x in rws), [], ((extra + "\n") if extra else "") + src, False, rws])
            if qi and (k := addimg(qi[0])): QIMG[t] = k
            if ai and (k := addimg(ai[0])): AIMG[t] = k
            elif len(qi) > 1 and (k := addimg(qi[1])): AIMG[t] = k
        else:
            if b: fr, bk = tidy(noimg(blanked(front))), tidy(noimg(filled(front))) + (("\n\n" + extra) if extra else "")
            else: fr, bk = tidy(noimg(front)), extra or "(No answer on this card.)"
            t = uniq(fr or "Image card"); FC.append([sec, t, bk, [], ""])
            if qi and (k := addimg(qi[0])): CQIMG[t] = k
            if ai and (k := addimg(ai[0])): CAIMG[t] = k
    # labeled images (image occlusion) -> flashcards
    os.makedirs(IMG, exist_ok=True)
    for d in decks + [x for x in sorted({n["deck"] for n in json.load(open(NOTES)) if n["type"] == "Image Occlusion Enhanced" and n["deck"].startswith(ex)}) if x not in decks and x.split(" / ", 1)[1] not in EXCLUDE]:
        lec = d.split(" / ", 1)[1]; sec = TOPIC[lec]
        for k, (img, o) in enumerate(groups(d).items(), 1):
            key = enc_key(img); n = masked(img, o, f"{IMG}/{key}q.jpg")
            Image.open(os.path.join(MEDIA, img)).convert("RGB").save(f"{IMG}/{key}a.jpg", quality=85)
            t = uniq(f"Label the image ({lec}, image {k}): name each numbered label ({n}).")
            FC.append([sec, t, "See the labeled image.", [], ""]); CQIMG[t] = key + "q"; CAIMG[t] = key + "a"
            IMGS[key + "q"] = f"{IMG}/{key}q.jpg"; IMGS[key + "a"] = f"{IMG}/{key}a.jpg"
    rp = os.path.join(SPECS, "repeats.json")  # hand-reviewed items whose fact another item already tests
    if not ex and os.path.exists(rp):
        R = json.load(open(rp)); rq = {tuple(x) for x in R["QS"]}; rf = {tuple(x) for x in R["FC"]}
        QS[:] = [x for x in QS if (x[0], x[1]) not in rq]; FC[:] = [x for x in FC if (x[0], x[1], x[2]) not in rf]
        for m, L in ((QIMG, QS), (AIMG, QS), (CQIMG, FC), (CAIMG, FC)):
            keep = {x[1] for x in L}
            for t in [t for t in m if t not in keep]: del m[t]
        used = set(QIMG.values()) | set(AIMG.values()) | set(CQIMG.values()) | set(CAIMG.values())
        for k in [k for k in IMGS if k not in used]: del IMGS[k]
    sr = os.path.join(SPECS, "stroke_rules.json")   # stroke vignettes replaced by the rules they test
    if not ex and os.path.exists(sr):
        SR = json.load(open(sr)); sec0 = "Hemispheres, blood supply & strokes"
        pos = next(i for i, q in enumerate(QS) if q[1].startswith(SR["replace_from"]))
        drop = [q for q in QS if q[0] == sec0 and len(q) < 6 and any(q[1].startswith(x) for x in SR["remove_prefixes"])]
        assert len(drop) == len(SR["remove_prefixes"]), len(drop)
        for q in drop: QIMG.pop(q[1], None); AIMG.pop(q[1], None)
        new = [[sec0, x[0], x[1], x[2], x[3]] + ([False, x[4]] if len(x) > 4 else []) for x in SR["QS"]]
        QS[:] = [q for q in QS[:pos] if q not in drop] + new + [q for q in QS[pos:] if q not in drop]
    if not ex:   # no dropdowns: each blank of a multi-blank card becomes its own question, "Part k of N", in card order
        OPP = [("ipsilateral", "contralateral", "bilateral"), ("ipsi", "contra", "bi"), ("below", "above"), ("dilated", "constricted"), ("goes away", "is still present"), ("increased", "decreased"), ("increase", "decrease"), ("increases", "decreases"),
               ("upper", "lower"), ("higher", "lower"), ("anterior", "posterior"), ("medial", "lateral"), ("left", "right"), ("excitatory", "inhibitory"),
               ("hyper", "hypo"), ("superior", "inferior"), ("dorsal", "ventral"), ("afferent", "efferent"), ("motor", "sensory"), ("white", "gray"),
               ("central", "peripheral"), ("more", "less"), ("agonist", "antagonist"), ("acute", "chronic"), ("positive", "negative"), ("presynaptic", "postsynaptic"),
               ("internally", "externally"), ("flexion", "extension"), ("abduction", "adduction"), ("proximal", "distal"), ("smaller", "larger"), ("faster", "slower"), ("early", "late"), ("will", "will not"), ("away from", "toward"), ("enters", "exits"), ("in", "out"), ("improves", "worsens"), ("normal", "reduced"), ("shorter", "longer"), ("↑", "↓")]
        bpool = collections.defaultdict(list)
        for q in QS:
            if len(q) > 6: bpool[q[0]] += [x[1] for x in q[6]]
        for d, v in pool.items(): bpool[TOPIC[d.split(" / ", 1)[1]]] += v
        allb = list(dict.fromkeys(x for v in bpool.values() for x in v))
        lecof = lambda w: (re.findall(r"Source: your (.+?) cards? \(", w or "") or [""])[-1]
        dpool = collections.defaultdict(list)   # values from the same lecture deck come first, so wrong choices stay on topic (on request)
        for q in QS:
            if len(q) > 6 and q[6]: dpool[lecof(q[4])] += [x[1] for x in q[6]]
        for d, v in pool.items(): dpool[d.split(" / ", 1)[1]] += v
        CUR = {"lec": ""}
        KINDS = [("drug", r"(?:ine|ide|mab|pril|olol|azole|epam|olam|statin|sartan|parin|xaban|grel|dopa|cillin|mycin|toxin|steroids?|IVIG|PLEX|inhibitors?|blockers?|agonists?|antagonists?)\b"),
                 ("disease", r"(?:syndrome|disease|itis|omas?|pathy|palsy|ataxia|aphasia|agnosia|plegia|paresis|sclerosis|dystrophy|atrophy|disorder|seizures?|epilepsy|headaches?|stroke|hemorrhage|infarcts?|dementia|dyskinesia|deafness|blindness|tremor|chorea|dystonia|neuropathy|myelitis|encephal\w*|meningitis)\b"),
                 ("cell", r"(?:cells?|neurons?|astrocytes?|glia|microglia|oligodendrocytes?|photoreceptors|interneurons)\b"),
                 ("receptor", r"(?:receptors?|channels?|transporters?|R|GluA\d|NR\w*|M\d.*)\b"),
                 ("anatomy", r"(?:nerves?|cortex|cortices|nucle(?:us|i)|tracts?|arter(?:y|ies)|gyr(?:us|i)|lobes?|ventricles?|cord|fasciculus|lemniscus|ganglia|thalamus|hypothalamus|cerebellum|pons|medulla|midbrain|roots?|plexus|sinus|veins?|horns?|columns?|lobule|capsule|bod(?:y|ies)|area|space|foramen|aqueduct|sulcus|fissure|hemisphere|vermis|striatum|putamen|caudate|amygdala|hippocampus|retina|fovea|chiasm)\b")]
        def kind(x):
            for k_, rx in KINDS:
                if re.search(rx, x, re.I if k_ != "receptor" else 0): return k_
            return None
        def ogroup(x):
            return next((g for g in OPP if x.lower() in g), None)
        YN = {"true", "false", "yes"}
        def shape(x): return (bool(re.search(r"\d", x)), len(x.split()), x[:1].isupper())
        UNITS = [("hour", r"(hours?|hrs?)"), ("day", r"days?"), ("min", r"(minutes?|mins?)"), ("week", r"weeks?"), ("month", r"months?"), ("year", r"years?"), ("sec", r"seconds?"), ("ratio", r"/\d+$"), ("pct", r"%"), ("mmhg", r"mm ?hg"), ("mass", r"(mg|g|kg|mcg)(/\w+)?")]
        def unit(x):
            xl = x.lower().strip()
            if not re.match(r"^[<>≤≥~]?\s*\d", xl): return None
            for nm, rx in UNITS:
                if (nm == "ratio" and re.fullmatch(r"\d+/\d+", xl)) or (nm != "ratio" and re.search(r"\d\s*" + rx + r"\b", xl)) or (nm == "pct" and "%" in xl): return nm
            return "num" if re.fullmatch(r"[<>≤≥~]?\s*[\d.,/\-– ]+", xl) else None
        def dwrong(a, sec, card, own):
            al = a.lower(); opp = []
            for g in OPP:
                if al in g: opp += [x.upper() if a.isupper() and len(a) > 1 else x if a[:1].islower() or not a[:1].isalpha() else x.capitalize() for x in g if x != al]
            na, wa, ca = shape(a)
            ua = unit(a); DP = set(dpool.get(CUR["lec"], [])); ka = kind(a)
            if opp and ogroup(a) and len(ogroup(a)) >= 2: return list(dict.fromkeys(opp))[:3]   # opposites only (e.g. will / will not)
            cand = [x for x in dict.fromkeys(bpool[sec] + allb) if unit(x) == ua and x.lower() not in own and x.lower() not in card.lower() and len(x) < 120
                    and (x.lower() in YN) == (al in YN) and not re.search(r"\b(to|of|the|and|in|a|by|with)$", x.lower()) and len(x) > 1 and x.lower() != "no" and "{{" not in x and "\n" not in x]
            def score(x):
                n, w, c = shape(x)
                return (n != na, kind(x) != ka, x not in DP, x not in bpool[sec], min(4, abs(w - wa)), min(5, abs(len(x) - len(a)) // 5), c != ca, random.random())
            res = []
            LAD = {"hour": [1, 3, 4.5, 6, 12, 24, 48, 72], "min": [5, 10, 20, 30, 60, 90], "day": [3, 7, 14, 21, 30, 90], "week": [1, 2, 4, 6, 12], "month": [1, 3, 6, 12, 24], "year": [1, 2, 5, 10, 20]}
            m_ = re.match(r"^(\d+(?:\.\d+)?)\s*(.*)$", a.strip())
            if ua in LAD and m_ and len(cand) < 3:   # too few same-unit values on the cards: use nearby standard values
                v0 = float(m_.group(1)); word = m_.group(2)
                near = sorted((x for x in LAD[ua] if x != v0), key=lambda x: abs(math.log(x / v0)) if v0 else x)
                cand += [f"{x:g} {word}" for x in near[:3] if f"{x:g} {word}".lower() not in own]
            for x in opp + sorted(cand, key=score):
                if x.lower() != al and x.lower() not in {y.lower() for y in res}: res.append(x)
                if len(res) == 3: break
            return res
        RWF = os.path.join(SPECS, "rewrites.py")
        RWD = runpy.run_path(RWF) if os.path.exists(RWF) else {}
        REWS = RWD.get("REW", []); TXT = RWD.get("TXT", {})
        out = []; EXTRA.clear()
        # look-alike cards (same card text, "(card N)") are merged into one compare question (on request)
        base = lambda q: re.sub(r" \(card \d+\)$", "", q[1].split(": ", 1)[1])
        fams = collections.defaultdict(list)
        for q in QS:
            if len(q) == 7 and not q[1].startswith("Rule") and ": " in q[1]: fams[(q[0], base(q))].append(q)
        isvis = lambda b: b.startswith("This type of vision ((1) _____)")
        fams = {k: v for k, v in fams.items() if len(v) > 1 and (isvis(k[1]) or not any(x[1] in QIMG for x in v))
                and not (k[0] == "Hemispheres, blood supply & strokes" and re.search(r"\nSymptoms of .{0,40}Infarcts?:", "\n" + k[1]))}
        famof = {id(x): k for k, v in fams.items() for x in v}
        def mergefam(k, mem):
            sec, b = k; nb = len(mem[0][6]); V = [[r[1] for r in x[6]] for x in mem]; CUR["lec"] = lecof(mem[0][4])
            if any(len(v) != nb for v in V): return False
            mean = [sum(len(v[j]) for v in V) / len(V) for j in range(nb)]
            same = [j for j in range(nb) if len({v[j].lower() for v in V}) == 1]
            ask = [j for j in range(nb) if j not in same and mean[j] <= 30]
            if not ask: ask = [min((j for j in range(nb) if j not in same), key=lambda j: mean[j])]
            if len(ask) == nb - len(same) and nb - len(same) > 1: ask = ask[1:]   # keep the first differing blank as the cue
            own = {x.lower() for v in V for x in v}
            def line(v, cols=()):
                s_ = b
                for j in range(nb):
                    s_ = s_.replace(f"({j + 1}) _____", ("⟦_____⟧" if j in cols else "_____") if j in ask else v[j], 1)
                return re.sub(r"\s*\n\s*", "; ", re.sub(r":\s*\n", ": ", s_)).replace(":;", ":")
            why = "\n".join(dict.fromkeys(l for x in mem for l in x[4].split("\n") if l.strip()))
            rch = [list(range(len(mem)))[i:i + 3] for i in range(0, len(mem), 3)]
            if len(rch) > 1 and len(rch[-1]) == 1: rch[-2], rch[-1] = rch[-2][:-1], rch[-2][-1:] + rch[-1]
            bch = [ask[i:i + 3] for i in range(0, len(ask), 3)]
            parts = [(r, c) for r in rch for c in bch]; m = len(parts)
            for pi, (rows, cols) in enumerate(parts, 1):
                stem = "\n".join(f"{i}. " + line(V[r], cols if len(bch) > 1 else ()) for i, r in enumerate(rows, 1))
                nt = uniq((f"Part {pi} of {m}:\n" if m > 1 else "") + stem)
                R = [[V[r][j] for j in cols] for r in rows]
                lab = lambda R_: "\n".join(f"{i}. " + " · ".join(c) for i, c in enumerate(R_, 1))
                seen = {lab(R)}; wr = []
                def add(R_):
                    if lab(R_) not in seen and len(wr) < 3: seen.add(lab(R_)); wr.append(lab(R_))
                import itertools
                ders = [p_ for p_ in itertools.permutations(range(len(R))) if all(p_[i] != i for i in range(len(R)))]
                if ders: add([R[i] for i in random.choice(ders)])
                if len(cols) > 1:
                    for c in random.sample(range(len(cols)), len(cols)):
                        R_ = [x[:] for x in R]; R_[0][c], R_[1][c] = R[1][c], R[0][c]; add(R_)
                for c in range(len(cols)):
                    for u in dict.fromkeys(x[c] for x in R):
                        R_ = [x[:] for x in R]
                        for x in R_: x[c] = u
                        add(R_)
                for _ in range(12):
                    ri, ci = random.randrange(len(R)), random.randrange(len(cols))
                    w = dwrong(R[ri][ci], sec, b, own)
                    if w: R_ = [x[:] for x in R]; R_[ri][ci] = random.choice(w); add(R_)
                for p_ in itertools.permutations(range(len(R))): add([R[i] for i in p_])
                out.append([sec, nt, lab(R), wr, why if pi == m else why.split("\n")[-1]])
                if pi == m and not isvis(b):
                    ks = list(dict.fromkeys(AIMG[x[1]] for x in mem if x[1] in AIMG))
                    if len(ks) == 1: AIMG[nt] = ks[0]
                    elif ks:
                        import hashlib
                        ims = [Image.open(IMGS[k_]).convert("RGB") for k_ in ks]; W = min(900, max(i.width for i in ims))
                        ims = [i.resize((W, max(1, round(i.height * W / i.width)))) if i.width > W else i for i in ims]
                        H = sum(i.height for i in ims) + 24 * (len(ims) - 1); cv = Image.new("RGB", (W, H), "white"); y = 0
                        for i in ims: cv.paste(i, ((W - i.width) // 2, y)); y += i.height + 24
                        ck = "mcomp" + hashlib.md5("|".join(ks).encode()).hexdigest()[:12]
                        cp = os.path.join(os.path.dirname(IMGS[ks[0]]), ck + ".jpg"); cv.save(cp, quality=85)
                        IMGS[ck] = cp; AIMG[nt] = ck
                if isvis(b) and pi == m: VISM.append(nt)
            return True
        done_f = set()
        for q in QS:
            if id(q) in famof:
                k = famof[id(q)]
                if k in done_f: continue
                done_f.add(k)
                if mergefam(k, fams[k]):
                    for x in fams[k]: QIMG.pop(x[1], None); AIMG.pop(x[1], None)
                    continue
                for x in fams[k]: famof.pop(id(x), None)
            if len(q) < 7 or q[1].startswith("Rule"): out.append(q); continue
            sec, t, _, _, why, _, rws = q
            card = t.split(": ", 1)[1]; n = len(rws); own = {x[1].lower() for x in rws}
            src = why.split("\n")[-1]; extra = why[: -len(src)].strip(); CUR["lec"] = lecof(src)
            if not (sec == "Hemispheres, blood supply & strokes" and re.search(r"\nSymptoms of .{0,40}Infarcts?:", "\n" + card)):   # one-tap: each choice fills up to 3 blanks (on request)
                tia = "temporary lack of blood flow" in card
                if "GRE or SWI: (7) _____" in card:   # MRI card: one question, one-line choices (on request)
                    bd = ["Bright" if "hyper" in x.lower() or "bright" in x.lower() else "Dark" for _, x in rws[1:]]
                    lab = lambda v: " · ".join(f"({i}) {x}" for i, x in enumerate(v, 2))
                    nt = uniq(card.replace("(1) _____", "MRI", 1)); wr = []; seen = {lab(bd)}
                    for flips in ([0], [3], [1, 5], [2], [4], [5]):
                        v = bd[:]
                        for f_ in flips: v[f_] = "Dark" if v[f_] == "Bright" else "Bright"
                        if lab(v) not in seen and len(wr) < 3: seen.add(lab(v)); wr.append(lab(v))
                    out.append([sec, nt, lab(bd), wr, "Bright = hyperintense; Dark = hypointense\n" + why])
                    if t in QIMG: QIMG[nt] = QIMG[t]
                    if t in AIMG: AIMG[nt] = AIMG[t]
                    QIMG.pop(t, None); AIMG.pop(t, None)
                    continue
                fix = {}
                hrs = lambda x: re.sub(r"(\d)\s*hrs?\b", r"\1 hours", x)
                A = [hrs("Transient ischemic attack" if tia and x == "TIA" else fix.get(x, x)) for _, x in rws]
                rw = [e for e in REWS if re.sub(r" \(card \d+\)$", "", card).startswith(e["match"])]
                assert len(rw) <= 1, card[:60]
                if rw:   # hand-written wording (on request): same facts, each part reads on its own
                    rw = rw[0]; rw["used"] = rw.get("used", 0) + 1
                    assert max(max(a_) for a_, _ in rw["parts"]) <= n, ("rewrite has more blanks than card", rw["match"][:50], n)
                    for k_, v_ in rw.get("fix", {}).items(): A[int(k_) - 1] = v_
                    plan = [([b_ - 1 for b_ in ask], stem) for ask, stem in rw["parts"]]
                    if rw.get("note"): extra = (rw["note"] + ("\n" + extra if extra else "")).strip()
                else:
                    m = -(-n // 3); sizes = [n // m + (1 if j < n % m else 0) for j in range(m)]
                    plan = []; st = 0
                    for sz in sizes:
                        idx = list(range(st, st + sz)); st += sz; hc = card
                        if m > 1:
                            for i in idx:
                                b_ = f"({i + 1}) _____"; hc = hc.replace(b_, "⟦" + b_ + "⟧", 1)
                        plan.append((idx, hc))
                m = len(plan)
                for pi, (idx, hc) in enumerate(plan, 1):
                    nt = uniq((f"Part {pi} of {m}:\n" if m > 1 else "") + hc)
                    right = [A[i] for i in idx]
                    lab = lambda v: "\n".join(f"{i + 1}. {x}" for i, x in zip(idx, v)) if len(v) > 1 else v[0]
                    seen = {tuple(x.lower() for x in right)}; wr = []
                    def add(v):
                        k_ = tuple(x.lower() for x in v)
                        if k_ not in seen and len(wr) < 3: seen.add(k_); wr.append(lab(v))
                    def compat(x, y):   # only swap answers that are the same kind of thing (so a swapped choice is plausible)
                        if ogroup(x) or ogroup(y): return ogroup(x) is ogroup(y)
                        if kind(x) != kind(y): return False
                        if unit(x) is not None and unit(x) == unit(y): return True
                        if any(x.lower() in g and y.lower() in g for g in OPP): return True
                        wx, wy = len(x.split()), len(y.split())
                        return x[:1].isupper() and y[:1].isupper() and wx <= 4 and wy <= 4 and abs(wx - wy) <= 1
                    if len(right) > 1 and len(set(right)) == len(right) and all(compat(right[i], right[(i + 1) % len(right)]) for i in range(len(right))):
                        add(right[1:] + right[:1])
                    pools = [(["Amaurosis Fugax", "Reversible cerebral vasoconstriction syndrome", "Posterior reversible encephalopathy syndrome", "Cerebral amyloid angiopathy"] if tia else [hrs(w) for w in dwrong(x, sec, card, own)]) for x in right]
                    for j in range(4):
                        for pos in random.sample(range(len(right)), len(right)):
                            if j < len(pools[pos]): v = right[:]; v[pos] = pools[pos][j]; add(v)
                    if len(right) > 1:
                        import itertools
                        for v in itertools.permutations(right):
                            if all(compat(a_, b_) for a_, b_ in zip(v, right)): add(list(v))
                        for v in itertools.permutations(right): add(list(v))
                    last = pi == m
                    out.append([sec, nt, lab(right), wr, ((extra + "\n") if extra and last else "") + src])
                    if t in QIMG: QIMG[nt] = QIMG[t]
                    if t in AIMG and last: AIMG[nt] = AIMG[t]
                QIMG.pop(t, None); AIMG.pop(t, None)
                continue
            for i, (_, a) in enumerate(rws, 1):
                k = card.find(f"({i}) _____"); hc = card if k < 0 else card[:k] + "⟦" + f"({i}) _____" + "⟧" + card[k + len(f"({i}) _____"):]   # highlight the blank this part asks for
                nt = uniq(f"Part {i} of {n}:\n{hc}")
                out.append([sec, nt, a, dwrong(a, sec, card, own), ((extra + "\n") if extra and i == n else "") + src])
                if t in QIMG: QIMG[nt] = QIMG[t]
                if t in AIMG and i == n: AIMG[nt] = AIMG[t]
            QIMG.pop(t, None); AIMG.pop(t, None)
        QS[:] = out
        bad = [e["match"][:50] for e in REWS if not e.get("used")]
        assert not bad, ("rewrite matched no card", bad)
        for q in QS:   # final-text rewrites (merged look-alike questions and single questions)
            if q[1] in TXT and TXT[q[1]] is None: TXT.pop(q[1]); q[1] = None; continue
            if q[1] in TXT:
                v_ = TXT[q[1]]; t0 = q[1]; nt = v_["text"] if isinstance(v_, dict) else v_
                q[1] = nt
                if isinstance(v_, dict):
                    if v_.get("note"): q[4] = v_["note"] + "\n" + q[4]
                    if v_.get("ans"): q[2] = v_["ans"]
                    if v_.get("wrong"): q[3] = v_["wrong"]
                for m_ in (QIMG, AIMG):
                    if t0 in m_: m_[nt] = m_.pop(t0)
                v_ = TXT.pop(t0)
        QS[:] = [q for q in QS if q[1] is not None]
        assert not TXT, ("text rewrite matched nothing", [k[:50] for k in TXT])
        for qi, q in enumerate(QS):   # cards whose answer is an option number: real multiple choice with the card's own options
            L_ = q[1].split("\n")
            if L_[-1].strip() != "_____" or not re.fullmatch(r"\d", q[2].strip()): continue
            L_ = L_[:-1]; k_ = 1
            if len(L_) == 7 and L_[1][:1].islower(): k_ = 2
            stem, op = " ".join(L_[:k_]), L_[k_:]
            ai = int(q[2]) - 1; assert 0 <= ai < len(op) and len(op) >= 4, q[1][:60]
            for m_ in (QIMG, AIMG):
                if q[1] in m_: m_[stem] = m_.pop(q[1])
            QS[qi] = [q[0], stem, op[ai], op[:ai] + op[ai + 1:], q[4], 0, 0, ai, 1]
    if not ex:   # one-off choice fixes requested for single questions
        for q in QS:
            if q[1].startswith("Part 1 of 2:\n⟦(1) _____⟧ Ischemic Stroke Etiology:\nMRI: unilateral watershed"):   # reworded stem (on request)
                t0 = q[1]; q[1] = ("Part 1 of 2:\n⟦(1) _____⟧ is the ischemic stroke etiology when MRI shows unilateral watershed strokes or embolic strokes in the territory of a narrowed artery\n"
                                   "Symptomatic extracranial carotid stenosis needs surgery when it is > ⟦(2) _____⟧%")
                q[3] = ["1. Small Vessel\n2. 70", "1. Cardioembolic\n2. 70", "1. Large Artery Atherosclerosis\n2. 50"]
                for m_ in (QIMG, AIMG):
                    if t0 in m_: m_[q[1]] = m_.pop(t0)
            if q[1].startswith("Part 2 of 2:\n(1) _____ Ischemic Stroke Etiology:\nMRI: unilateral watershed"):
                t0 = q[1]; q[1] = ("Part 2 of 2:\nCarotid stenosis:\nAsymptomatic extracranial carotid stenosis needs surgery when it is > ⟦(3) _____⟧%\n"
                                   "High-intensity statin therapy targets LDL < ⟦(4) _____⟧")
                q[3] = ["3. 70\n4. 90", "3. 80\n4. 70", "3. 90\n4. 100"]
                q[4] = "Completely occluded carotid: no surgery.\nIntracranial stenosis: medical therapy only (aspirin and Plavix).\n" + q[4]
                for m_ in (QIMG, AIMG):
                    if t0 in m_: m_[q[1]] = m_.pop(t0)
            if q[1].startswith("Part 2 of 3:") and q[2] == "TIA" and "temporary lack of blood flow" in q[1]:
                q[2] = "Transient ischemic attack"
                q[3] = ["Amaurosis Fugax", "Reversible cerebral vasoconstriction syndrome", "Posterior reversible encephalopathy syndrome", "Cerebral amyloid angiopathy"]
    ir = os.path.join(SPECS, "infarct_rules.json")   # "Symptoms of ___ Infarct" cards replaced by region dropdowns + rules (on request)
    if not ex and os.path.exists(ir):
        isinf = lambda q: q[1].startswith("Part ") and bool(re.search(r"\nSymptoms of .{0,40}Infarcts?:", q[1])) and q[0] == "Hemispheres, blood supply & strokes"
        drop = [q for q in QS if isinf(q)]
        assert len(drop) == 35, len(drop)
        pos = QS.index(drop[0])
        for q in drop: QIMG.pop(q[1], None); AIMG.pop(q[1], None)
        new = [["Hemispheres, blood supply & strokes", x[0], x[1], x[2], x[3]] + ([False, x[4]] if len(x) > 4 else []) for x in json.load(open(ir))["QS"]]
        QS[:] = [q for q in QS[:pos] if not isinf(q)] + new + [q for q in QS[pos:] if not isinf(q)]
    if not ex:   # removed on request: Basal Ganglia infarct card, Part 1 (its other parts name the infarct instead)
        bg = [q for q in QS if q[1].startswith("Part ") and "Symptoms of " in q[1] and "Infarct:\nSignificant " in q[1] and "weakness\nUsually involving multiple body parts" in q[1]]
        if bg and bg[0][2] == "Basal Ganglia":
            first = bg[0]; rest = bg[1:]; QS.remove(first); QIMG.pop(first[1], None); AIMG.pop(first[1], None)
            for j, q in enumerate(rest, 1):
                old = q[1]; body = old.split("\n", 1)[1].replace("(1) _____", "Basal Ganglia").replace("(2) _____", "(1) _____").replace("(3) _____", "(2) _____").replace("(4) _____", "(3) _____")
                body = body.replace("⟦(3) _____⟧ tremors, bradykinesia, chorea", "unilateral ⟦(3) _____⟧").replace("(3) _____ tremors, bradykinesia, chorea", "unilateral (3) _____")
                q[1] = f"Part {j} of {len(rest)}:\n{body}"
                if j == 3:   # asks for the three movements instead of "unilateral"
                    q[2] = "1. Tremors\n2. Bradykinesia\n3. Chorea"
                    q[3] = ["1. Weakness\n2. Hyperreflexia\n3. Spasticity", "1. Hyporeflexia\n2. Atrophy\n3. Fasciculations", "1. Dystonia\n2. Athetosis\n3. Ataxia"]
                    q[4] = "Unilateral = one side of the body (here the side opposite the infarct).\n" + q[4]
                for m in (QIMG, AIMG):
                    if old in m: m[q[1]] = m.pop(old)
    if not ex:   # answer-side images added on request
        ADD = {"Lesion of the occipital lobe creates": ("mvisualfieldmap", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "visual_field_map.png"),
               "Your cards: optic tract lesion → contralateral homonymous hemianopsia; occipital lobe lesion → the same WITH macular sparing (center kept).\nMap: right-sided lesions, black = vision lost."),
               "Rule (artery): these findings point to the _____\n1. Homonymous hemianopia\n2. Alexia without agraphia": ("mvisualfieldmap", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "visual_field_map.png"),
               "Homonymous hemianopia = the same half of the visual field lost in both eyes, on the side opposite the stroke.\nMap: right-sided lesions, black = vision lost. A left PCA stroke is the mirror image (right homonymous hemianopia).")}
        MAPNOTE = "Map: right-sided lesions, black = vision lost. Homonymous hemianopia = the same half of the visual field lost in both eyes, on the side opposite the lesion."
        for t in ["Lesion of the optic nerve creates", "Lesion of the lateral portion of the optic chiasm creates", "Rule (MCA subtype): match each set of distinct symptoms to its MCA subtype\nShared symptoms (MCA infarct and MCA stem infarct):\n1. Contralateral face and arm weakness\n2. Contralateral face and arm sensory loss\n3. Contralateral visual field loss\n4. Contralateral neglect",
                  ]+VISM:
            ADD[t] = ("mvisualfieldmap", ADD["Lesion of the occipital lobe creates"][1], MAPNOTE)
        for q in QS:
            if q[1].replace("⟦", "").replace("⟧", "") in ADD:
                k, path, note = ADD[q[1].replace("⟦", "").replace("⟧", "")]; IMGS[k] = path; AIMG[q[1]] = k; q[4] = note + "\n" + q[4]
    TRIQ = {}
    if not ex:   # combined questions from the earlier unit sets replace the single questions they cover (on request)
        RW2 = runpy.run_path(os.path.join(SPECS, "rewrites.py")) if os.path.exists(os.path.join(SPECS, "rewrites.py")) else {}
        drops = RW2.get("DROP", []); used_ = set()
        keep_ = []
        for q in QS:
            hit = [d for d in drops if q[1].startswith(d)]
            if hit: used_.update(hit); QIMG.pop(q[1], None); AIMG.pop(q[1], None)
            else: keep_.append(q)
        assert len(used_) == len(drops), ("drop matched nothing", [d[:50] for d in drops if d not in used_])
        assert len(QS) - len(keep_) == len(drops), "a drop matched more than one question"
        QS[:] = keep_
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        for fn, sec_, texts in RW2.get("IMPORT", []):
            import qlib; qlib.QS.clear(); qlib.FC.clear()
            U = runpy.run_path(os.path.join(SPECS, fn)); got = {q[1]: q for q in U["QS"]}
            for t in texts:
                q = list(got[t]); q[0] = sec_
                if t in RW2.get("IMPNOTE", {}): q[4] = RW2["IMPNOTE"][t] + (" " if q[4] else "") + q[4]
                r_ = RW2.get("IMPREP", {}).get(t)
                if r_ and set(r_) == {"why"}: q[4] = r_["why"] + "\n" + [l for l in q[4].split(" Source:")][-1].join(["Source:", ""]) if " Source:" in q[4] else r_["why"]; r_ = None
                if r_ and "rows" in r_: q = [sec_, r_["text"], " | ".join(r[1] for r in r_["rows"]), [], q[4], False, [list(r) for r in r_["rows"]]]
                elif r_: q = [sec_, r_["text"], r_["ans"], r_["wrong"], q[4]]
                QS.append(q)
                if t in U.get("TRIQ", {}): TRIQ[t] = U["TRIQ"][t]
    if not ex:   # flashcards whose nested clozes came through broken
        FT = RW2.get("FCTXT", {}); hit_ = 0
        for c in FC:
            if c[1] in FT:
                nf, nb_ = FT[c[1]]
                for m_ in (CQIMG, CAIMG):
                    if c[1] in m_: m_[nf] = m_.pop(c[1])
                c[1], c[2] = nf, nb_; hit_ += 1
        assert hit_ == len(FT), ("FCTXT matched", hit_, len(FT))
        SP = dict(RW2.get("FCSPLIT", {}))   # long cards that hold separate facts → one card each (on request)
        for k_, parts_ in list(SP.items()):
            ix_ = [n_ for n_, c in enumerate(FC) if c[1] == k_]; assert len(ix_) == 1, ("FCSPLIT", k_[:50])
            c0 = FC[ix_[0]]; FC[ix_[0]:ix_[0] + 1] = [[c0[0], f_, b_, [], ""] for f_, b_ in parts_]; SP.pop(k_)
    if not ex and RW2.get("FCDROP"):   # flashcards that test exactly what a question tests
        fd = {tuple(x) for x in RW2["FCDROP"]}; n0 = len(FC)
        gone = {}
        for c in FC:
            if (c[1], c[2]) in fd: CQIMG.pop(c[1], None); gone[c[1]] = CAIMG.pop(c[1], None)
        for qt_, fr_ in RW2.get("FCIMG2Q", {}).items():   # keep a cut card's answer image on the question that now tests it
            ks = [gone[f] for f in fr_ if gone.get(f)]
            if len(ks) == 1: AIMG[qt_] = ks[0]
            elif ks:
                import hashlib
                ims = [Image.open(IMGS[k_]).convert("RGB") for k_ in ks]; W = min(900, max(i.width for i in ims))
                ims = [i.resize((W, max(1, round(i.height * W / i.width)))) if i.width > W else i for i in ims]
                H = sum(i.height for i in ims) + 24 * (len(ims) - 1); cv = Image.new("RGB", (W, H), "white"); y = 0
                for i in ims: cv.paste(i, ((W - i.width) // 2, y)); y += i.height + 24
                ck = "mcomp" + hashlib.md5("|".join(ks).encode()).hexdigest()[:12]
                cp = os.path.join(os.path.dirname(IMGS[ks[0]]), ck + ".jpg"); cv.save(cp, quality=85)
                IMGS[ck] = cp; AIMG[qt_] = ck
        FC[:] = [c for c in FC if (c[1], c[2]) not in fd]
        assert n0 - len(FC) == len(fd), ("FCDROP", n0 - len(FC), len(fd), [x[0][:40] for x in fd if x[0] not in gone])
    NUMQ_ = []
    if not ex:   # smooth numbered dropdown questions that replace multi-Part cards (on request)
        byt = {q[1]: q for q in QS}; src_ = ""
        for e in RW2.get("NEWM", []):
            ks = list(dict.fromkeys(AIMG[t] for t in e["drop"] if t in AIMG))   # keep the replaced Parts' answer images
            qk_ = list(dict.fromkeys(QIMG[t] for t in e["drop"] if t in QIMG)) if e.get("keepq") else []
            if not e["drop"]: src_ = ""
            for t in e["drop"]:
                assert t in byt, ("NEWM drop matched nothing", t[:60], [k for k in byt if k[:25] == t[:25]])
                src_ = [l for l in byt[t][4].split("\n") if l.startswith("Source:")][-1:] or [src_]; src_ = src_[0]
                QIMG.pop(t, None); AIMG.pop(t, None)
            dset = set(e["drop"]); QS[:] = [q for q in QS if q[1] not in dset]
            why = "\n".join(x for x in (e["note"], src_) if x)
            QS.append([e["sec"], e["text"], " | ".join(r[1] for r in e["rows"]), [], why, False, [list(r) for r in e["rows"]]])
            NUMQ_.append(e["text"])
            if len(qk_) == 1: QIMG[e["text"]] = qk_[0]
            if len(ks) == 1: AIMG[e["text"]] = ks[0]
            elif ks:
                import hashlib
                ims = [Image.open(IMGS[k_]).convert("RGB") for k_ in ks]; W = min(900, max(i.width for i in ims))
                ims = [i.resize((W, max(1, round(i.height * W / i.width)))) if i.width > W else i for i in ims]
                H = sum(i.height for i in ims) + 24 * (len(ims) - 1); cv = Image.new("RGB", (W, H), "white"); y = 0
                for i in ims: cv.paste(i, ((W - i.width) // 2, y)); y += i.height + 24
                ck = "mcomp" + hashlib.md5("|".join(ks).encode()).hexdigest()[:12]
                cp = os.path.join(os.path.dirname(IMGS[ks[0]]), ck + ".jpg"); cv.save(cp, quality=85)
                IMGS[ck] = cp; AIMG[e["text"]] = ck
            if e["decoys"]:
                ch = list(dict.fromkeys(r[1] for r in e["rows"])) + e["decoys"]; random.Random(e["text"]).shuffle(ch); EXTRA[e["text"]] = ch
        for q in QS:
            if q[1].startswith("Reading and writing: where is each lesion?") and "mpastef1b4074e3a0d7a9ab71" in IMGS: AIMG[q[1]] = "mpastef1b4074e3a0d7a9ab71"
        WF = dict(RW2.get("WFIX", {}))   # hand-picked wrong choices
        for q in QS:
            if q[1] in WF: q[3] = list(WF.pop(q[1]))
        assert not WF, ("WFIX matched nothing", [k[:50] for k in WF])
        AF = dict(RW2.get("AFIX", {}))   # answer corrections (card errors)
        for q in QS:
            if q[1] in AF:
                v_ = AF.pop(q[1]); t0 = q[1]
                q[1] = v_.get("text", q[1]); q[2] = v_["ans"]; q[3] = list(v_["wrong"])
                if v_.get("note"): q[4] = v_["note"] + "\n" + q[4]
                for D_ in (QIMG, AIMG, EXTRA):
                    if t0 in D_ and t0 != q[1]: D_[q[1]] = D_.pop(t0)
        assert not AF, ("AFIX matched nothing", [k[:50] for k in AF])
    QRW = dict(RW2.get("QRW", {})) if not ex else {}   # rewordings keyed by the final (post-TYPO) text
    if QRW:
        _r0 = {}; exec(open(f"{SPECS}/rewrites.py").read(), _r0); _ty0 = _r0.get("TYPO", {})
        def _fin(x):
            x = json.dumps(x, ensure_ascii=False).replace("\\n; ", "\\n")
            for a_, b_ in _ty0.items(): x = re.sub(r"(?:(?<![A-Za-z])|(?<=\\n))" + re.escape(a_) + r"(?![A-Za-z])", b_, x)
            return json.loads(x)
        for q in QS:
            f_ = _fin(q[1])
            if f_ in QRW:
                v_ = QRW.pop(f_); v_ = v_ if isinstance(v_, dict) else dict(text=v_); t0 = q[1]; q[1] = v_["text"]
                if "ans" in v_: q[2] = v_["ans"]; q[3] = list(v_["wrong"])
                if v_.get("note"): q[4] = v_["note"] + "\n" + q[4]
                if v_.get("plain"):   # a match/dropdown question turned into tap rows
                    del q[5:]; EXTRA.pop(t0, None)
                    for L_ in (NUMQ_, RW2.get("NUMQ", [])):
                        while t0 in L_: L_.remove(t0)
                for D_ in (QIMG, AIMG, EXTRA, TRIQ): 
                    if t0 in D_: D_[q[1]] = D_.pop(t0)
                for L_ in (NUMQ_, RW2.get("NUMQ", [])):
                    if t0 in L_: L_[L_.index(t0)] = q[1]
                _ch = RW2.get("CHAIN", {})
                if t0 in _ch: _ch[q[1]] = _ch.pop(t0)
        assert not QRW, ("QRW matched nothing", [k[:60] for k in QRW])
    FCRW = dict(RW2.get("FCRW", {})) if not ex else {}   # flashcard rewrites/splits keyed by the final (post-TYPO) front: [(front, back), ...]
    if FCRW:
        _r1 = {}; exec(open(f"{SPECS}/rewrites.py").read(), _r1); _ty1 = _r1.get("TYPO", {})
        def _fin1(x):
            x = json.dumps(x, ensure_ascii=False).replace("\\n; ", "\\n")
            for a_, b_ in _ty1.items(): x = re.sub(r"(?:(?<![A-Za-z])|(?<=\\n))" + re.escape(a_) + r"(?![A-Za-z])", b_, x)
            return json.loads(x)
        FC2_ = []
        for c in FC:
            f_ = _fin1(c[1])
            if f_ in FCRW:
                for nf, nb in FCRW.pop(f_): FC2_.append([c[0], nf, nb] + list(c[3:]))
                for D_ in (CQIMG, CAIMG):
                    if c[1] in D_: D_[FCRW_first := FC2_[-1][1]] = D_.pop(c[1])
            else: FC2_.append(c)
        FC[:] = FC2_
        assert not FCRW, ("FCRW matched nothing", [k[:60] for k in FCRW])
    for q_ in (RW2.get("QADD", []) if not ex else []):   # new questions written on request
        assert not any(q[1] == q_[1] for q in QS), ("QADD dup", q_[1][:50]); QS.append(list(q_))
    for t_, f_ in (RW2.get("QADDIMG", {}).items() if not ex else []):   # images for new questions (files kept in specs/media)
        k_ = enc_key(f_); IMGS[k_] = os.path.abspath(os.path.join(SPECS, "media", f_)); QIMG[t_] = k_
    for t_, o_ in (RW2.get("QADDAIMG", {}).items() if not ex else []):   # answer image copied from an original question
        AIMG[t_] = AIMG[o_]
    QD_ = set(RW2.get("QDROP", [])) if not ex else set()   # questions merged into another (keyed by final text)
    if QD_:
        _r2 = {}; exec(open(f"{SPECS}/rewrites.py").read(), _r2); _ty2 = _r2.get("TYPO", {})
        def _fin2(x):
            x = json.dumps(x, ensure_ascii=False).replace("\\n; ", "\\n")
            for a_, b_ in _ty2.items(): x = re.sub(r"(?:(?<![A-Za-z])|(?<=\\n))" + re.escape(a_) + r"(?![A-Za-z])", b_, x)
            return json.loads(x)
        for new_, at_ in RW2.get("QPOS", {}).items():   # put a merged question where the first question it replaces was
            qn_ = next(q for q in QS if q[1] == new_); QS.remove(qn_)
            QS.insert(next(i for i, q in enumerate(QS) if _fin2(q[1]) == at_ or q[1] == at_), qn_)
        n0_ = len(QS); QS[:] = [q for q in QS if _fin2(q[1]) not in QD_ and q[1] not in QD_]; assert n0_ - len(QS) == len(QD_), ("QDROP", n0_ - len(QS), len(QD_))
    for sec_, f_, b_ in (RW2.get("FCADD", []) if not ex else []):   # cards restored from the deck for high-yield topics
        assert not any(c[1] == f_ for c in FC), ("FCADD dup", f_[:50]); FC.append([sec_, f_, b_, [], ""])
    secs =[t for t, _ in TOPICS if any(x[0] == t for x in QS + FC)]
    QS.sort(key=lambda x: secs.index(x[0])); FC.sort(key=lambda x: secs.index(x[0]))
    spec = dict(TITLE=f"Neurology Final · {ex or 'All topics'}", KICKER=f"Neurology · Final · {ex or 'Exams 2–5'} · by topic", H1=f"{ex or 'Neurology final'}: by topic", KEY="nfs" + code,
                SECTIONS=secs, CSECTIONS=secs, SOLO=0, QS=QS, FC=FC, QIMG=QIMG, AIMG=AIMG, CQIMG=CQIMG, CAIMG=CAIMG, IMGS=IMGS, EXTRA=EXTRA, TRIQ=TRIQ, CHAIN=({k: v for k, v in RW2.get("CHAIN", {}).items() if any(q[1] == k for q in QS)} if not ex else {}), NUMQ=(RW2.get("NUMQ", []) + NUMQ_ if not ex else []))
    _ty = {}
    if not ex:
        _r = {}; exec(open(f"{SPECS}/rewrites.py").read(), _r); _ty = _r.get("TYPO", {})
    def _fixty(x):
        x = x.replace("\\n; ", "\\n")   # stray Anki field separators at line starts
        for a_, b_ in _ty.items(): x = re.sub(r"(?:(?<![A-Za-z])|(?<=\\n))" + re.escape(a_) + r"(?![A-Za-z])", b_, x)
        return x
    open(f"{SPECS}/sort_{code}.py", "w").write(_fixty("\n".join(f"{k} = {json.dumps(v, ensure_ascii=False)}" for k, v in spec.items())).replace(": true", ": True").replace(": false", ": False").replace(", false,", ", False,").replace("[false", "[False") + "\n")
    print(ex, len(QS), "questions", len(FC), "flashcards", len(IMGS), "images")
