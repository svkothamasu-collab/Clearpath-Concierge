"""Turn the Neurology Final Sort into quiz + flashcard specs, one per exam, keeping each card's own wording.
Practice-question cards -> quiz questions; flashcard cards -> flashcards; duplicates skipped.
usage: python3 tools/gen_sort.py <sorted.json> <notes.json> <media dir> <img out dir> <specs dir>"""
import sys, json, re, random, collections, os, html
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
    QS, FC, QIMG, AIMG, CQIMG, CAIMG, IMGS, EXTRA = [], [], {}, {}, {}, {}, {}, {}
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
        OPP = [("ipsilateral", "contralateral", "bilateral"), ("increased", "decreased"), ("increase", "decrease"), ("increases", "decreases"),
               ("upper", "lower"), ("higher", "lower"), ("anterior", "posterior"), ("medial", "lateral"), ("left", "right"), ("excitatory", "inhibitory"),
               ("hyper", "hypo"), ("superior", "inferior"), ("dorsal", "ventral"), ("afferent", "efferent"), ("motor", "sensory"), ("white", "gray"),
               ("central", "peripheral"), ("more", "less"), ("agonist", "antagonist"), ("acute", "chronic"), ("positive", "negative"), ("presynaptic", "postsynaptic"),
               ("internally", "externally"), ("flexion", "extension"), ("abduction", "adduction"), ("proximal", "distal"), ("smaller", "larger"), ("faster", "slower"), ("early", "late")]
        bpool = collections.defaultdict(list)
        for q in QS:
            if len(q) > 6: bpool[q[0]] += [x[1] for x in q[6]]
        for d, v in pool.items(): bpool[TOPIC[d.split(" / ", 1)[1]]] += v
        allb = list(dict.fromkeys(x for v in bpool.values() for x in v))
        YN = {"true", "false", "yes"}
        def shape(x): return (bool(re.search(r"\d", x)), len(x.split()), x[:1].isupper())
        def dwrong(a, sec, card, own):
            al = a.lower(); opp = []
            for g in OPP:
                if al in g: opp += [x if a[:1].islower() else x.capitalize() for x in g if x != al]
            na, wa, ca = shape(a)
            cand = [x for x in dict.fromkeys(bpool[sec] + allb) if x.lower() not in own and x.lower() not in card.lower() and len(x) < 120
                    and (x.lower() in YN) == (al in YN) and not re.search(r"\b(to|of|the|and|in|a|by|with)$", x.lower()) and len(x) > 1 and x.lower() != "no" and "{{" not in x and "\n" not in x]
            def score(x):
                n, w, c = shape(x)
                return (n != na, min(4, abs(w - wa)), min(5, abs(len(x) - len(a)) // 5), x not in bpool[sec], c != ca, random.random())
            res = []
            for x in [y for y in opp if y.lower() not in own] + sorted(cand, key=score):
                if x.lower() != al and x.lower() not in {y.lower() for y in res}: res.append(x)
                if len(res) == 3: break
            return res
        out = []; EXTRA.clear()
        for q in QS:
            if len(q) < 7 or q[1].startswith("Rule"): out.append(q); continue
            sec, t, _, _, why, _, rws = q
            card = t.split(": ", 1)[1]; n = len(rws); own = {x[1].lower() for x in rws}
            src = why.split("\n")[-1]; extra = why[: -len(src)].strip()
            if "GRE or SWI: (7) _____ indicates blood product" in card:   # kept as one dropdown (on request)
                nt = uniq("Match each numbered blank:\n" + card)
                mr = [[f"({k})", {"hyperintense": "hyperintense (bright)", "dark": "hypointense (dark)"}.get(a, a)] for k, (_, a) in enumerate(rws, 1)]
                out.append([sec, nt, " | ".join(x[1] for x in mr), [], why, False, mr])
                if t in QIMG: QIMG[nt] = QIMG.pop(t)
                if t in AIMG: AIMG[nt] = AIMG.pop(t)
                continue
            if n <= 3 and not (sec == "Hemispheres, blood supply & strokes" and re.search(r"\nSymptoms of .{0,40}Infarcts?:", "\n" + card)):   # 2-3 blank cards: one dropdown (on request)
                nt = uniq("Match each numbered blank:\n" + card)
                tia = "temporary lack of blood flow" in card
                mr = [[f"({k})", "Transient ischemic attack" if tia and a == "TIA" else a] for k, (_, a) in enumerate(rws, 1)]
                ans = list(dict.fromkeys(x[1] for x in mr))
                if tia: dw = ["Amaurosis Fugax", "Reversible cerebral vasoconstriction syndrome", "Posterior reversible encephalopathy syndrome", "Cerebral amyloid angiopathy"]
                else:
                    per = [dwrong(a, sec, card, own) for a in ans]; dw = []
                    for j in range(3):
                        for w in per:
                            if j < len(w) and w[j].lower() not in {x.lower() for x in dw + ans}: dw.append(w[j])
                    dw = dw[:3]
                ch = ans + dw; random.shuffle(ch); EXTRA[nt] = ch
                out.append([sec, nt, " | ".join(x[1] for x in mr), [], why, False, mr])
                if t in QIMG: QIMG[nt] = QIMG.pop(t)
                if t in AIMG: AIMG[nt] = AIMG.pop(t)
                continue
            for i, (_, a) in enumerate(rws, 1):
                k = card.find(f"({i}) _____"); hc = card if k < 0 else card[:k] + "⟦" + f"({i}) _____" + "⟧" + card[k + len(f"({i}) _____"):]   # highlight the blank this part asks for
                nt = uniq(f"Part {i} of {n}:\n{hc}")
                out.append([sec, nt, a, dwrong(a, sec, card, own), ((extra + "\n") if extra and i == n else "") + src])
                if t in QIMG: QIMG[nt] = QIMG[t]
                if t in AIMG and i == n: AIMG[nt] = AIMG[t]
            QIMG.pop(t, None); AIMG.pop(t, None)
        QS[:] = out
    if not ex:   # one-off choice fixes requested for single questions
        for q in QS:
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
                  "Match each numbered blank:\nThis type of vision ((1) _____) is caused by a (2) _____ lesion", "Match each numbered blank:\nThis type of vision ((1) _____) is caused by a (2) _____ lesion (card 2)"]:
            ADD[t] = ("mvisualfieldmap", ADD["Lesion of the occipital lobe creates"][1], MAPNOTE)
        for q in QS:
            if q[1].replace("⟦", "").replace("⟧", "") in ADD:
                k, path, note = ADD[q[1].replace("⟦", "").replace("⟧", "")]; IMGS[k] = path; AIMG[q[1]] = k; q[4] = note + "\n" + q[4]
    secs =[t for t, _ in TOPICS if any(x[0] == t for x in QS + FC)]
    QS.sort(key=lambda x: secs.index(x[0])); FC.sort(key=lambda x: secs.index(x[0]))
    spec = dict(TITLE=f"Neurology Final · {ex or 'All topics'}", KICKER=f"Neurology · Final · {ex or 'Exams 2–5'} · by topic", H1=f"{ex or 'Neurology final'}: by topic", KEY="nfs" + code,
                SECTIONS=secs, CSECTIONS=secs, SOLO=0, QS=QS, FC=FC, QIMG=QIMG, AIMG=AIMG, CQIMG=CQIMG, CAIMG=CAIMG, IMGS=IMGS, EXTRA=EXTRA)
    open(f"{SPECS}/sort_{code}.py", "w").write("\n".join(f"{k} = {json.dumps(v, ensure_ascii=False)}" for k, v in spec.items()).replace(": true", ": True").replace(": false", ": False").replace(", false,", ", False,").replace("[false", "[False") + "\n")
    print(ex, len(QS), "questions", len(FC), "flashcards", len(IMGS), "images")
