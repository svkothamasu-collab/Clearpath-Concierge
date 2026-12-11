from qlib import *
I = "/tmp/claude-0/s/694672757256/scratchpad/img/cb/"
TITLE = "Neurology Final · Cerebellum & Tremor"
KICKER = "Neurology · Final · Unit 5 · Cerebellum & Tremor"
H1 = "Cerebellum & tremor"
KEY = "nfu05"
CB, CD, MV = "your Cerebellum cards (Exams 1 & 2)", "your Cerebellar Disorders cards (Exam 4)", "your Movement Disorders cards (Exam 5)"
src = lambda *d: " Source: " + " and ".join(d) + "."
N, AN, SY, IN, CA, TR = "Questions with a number", "Cerebellum anatomy", "Cerebellar syndromes & tumors", "Inherited ataxias", "Ataxia causes & blood supply", "Tremor"
SECTIONS = [N, AN, SY, IN, CA, TR]
SOLO = 1
DISEASES = ["friedreich ataxia", "ataxia-telangiectasia", "multiple sclerosis", "medulloblastoma", "ependymoma", "astrocytoma", "parkinson disease"]

# ---------- Questions with a number ----------
m(N, "Tremor frequency: match each tremor to its frequency in hertz.", [("Physiologic", "8–13"), ("Essential", "4–8"), ("Orthostatic", "14–16"), ("Palatal", "0.5–5"), ("Holmes (rubral)", "2–4"), ("Dystonic", "Above 7")],
  "Orthostatic is the fastest (14–16) and palatal the slowest (0.5–5)." + src(CD))
q(N, "Friedreich ataxia is a mutation in the frataxin gene on which chromosome?", "9", ["11", "4", "13"], "Ataxia-telangiectasia is the one on chromosome 11." + src(CD, MV))
q(N, "Ataxia-telangiectasia is a mutation in the AT gene on which chromosome?", "11", ["9", "4", "21"], "Friedreich ataxia is the one on chromosome 9." + src(CD))

# ---------- Cerebellum anatomy ----------
m(AN, "Cerebellar zones: for each, pick its job and the motor pathways it influences. The numbers after each are how many pathways it influences.",
  [("Lateral hemisphere (1)", "Motor planning for the limbs"), ("Intermediate hemisphere (2)", "Distal limb coordination"), ("Vermis and flocculonodular lobe (5)", "Trunk and proximal limb coordination, balance, and vestibulo-ocular reflexes")],
  "Lateral zone plans, intermediate zone coordinates the hands and feet, and the midline (vermis) handles the trunk and balance." + src(CB))
TRIQ = {"Cerebellar zones: for each, pick its job and the motor pathways it influences. The numbers after each are how many pathways it influences.": {"name": "Zone", "head": "Motor pathways", "head2": "Job",
  "cause": ["1. Lateral corticospinal tract", "1. Lateral corticospinal tract\n2. Rubrospinal tract", "1. Anterior corticospinal tract\n2. Reticulospinal tract\n3. Vestibulospinal tract\n4. Tectospinal tract\n5. Medial longitudinal fasciculus"]}}
m(AN, "Functional divisions of the cerebellum: match each. The number after each is how many jobs it has.",
  [("1. Muscle tone\n2. Coordinating skilled voluntary movement", "Spinocerebellum (2)"), ("1. Planning movement\n2. Adjusting voluntary activity\n3. Storing procedural memory", "Cerebrocerebellum (3)"), ("1. Balance\n2. Eye movements", "Vestibulocerebellum (2)")],
  "Each name tells you what it connects to: spino = spinal cord, cerebro = cerebrum, vestibulo = inner-ear balance system." + src(MV))
q(AN, "A right cerebellar hemisphere lesion causes ataxia on which side, and why?", "Right side, because the cerebellar pathway crosses twice",
  ["Left side, because the pathway crosses once", "Both sides, because each hemisphere controls both", "Left side, because the corticospinal tract crosses in the medulla"], "Two crossings cancel out, so cerebellar signs are on the same side as the lesion." + src(CB))
m(AN, "Cerebellar or sensory ataxia?", [("About the same with eyes open or closed", "Cerebellar"), ("Much worse with eyes closed", "Sensory")],
  "Sensory ataxia loses position sense, so vision covers for it; close the eyes and that backup is gone. A damaged cerebellum can't be helped by vision." + src(MV))

# ---------- Cerebellar syndromes & tumors ----------
m(SY, "Cerebellar syndromes: for each, pick its usual cause and the ataxia it gives.",
  [("Anterior vermis syndrome", "Alcohol abuse"), ("Posterior vermis syndrome", "Children with medulloblastoma or ependymoma"), ("Hemispheric syndrome", "Astrocytoma or abscess in one hemisphere")],
  "Midline (vermis) damage hits the trunk and gait; a hemisphere lesion hits the limbs on the same side." + src(CB))
TRIQ["Cerebellar syndromes: for each, pick its usual cause and the ataxia it gives."] = {"name": "Syndrome", "head": "Ataxia", "head2": "Usual cause",
  "cause": ["1. Gait\n2. Leg\n3. Trunk", "1. Trunk", "1. Same-side arm\n2. Same-side leg\n3. Gait"]}
m(SY, "Posterior fossa tumors: match each clue.", [("Usually in a cerebellar hemisphere", "Astrocytoma"), ("Often spreads through the cerebrospinal fluid", "Medulloblastoma"), ("Often in the fourth ventricle, causing hydrocephalus", "Ependymoma")], src(CB))

# ---------- Inherited ataxias ----------
m(IN, "Inherited ataxias: for each, pick its inheritance and its clues. The number after each is how many clues it has.",
  [("Friedreich ataxia (4)", "Autosomal recessive"), ("Ataxia-telangiectasia (4)", "Autosomal recessive"), ("Cerebello-olivary degeneration (3)", "Autosomal dominant"), ("Olivopontocerebellar degeneration (3)", "Autosomal dominant")],
  "The two degenerations look alike; parkinsonian signs point to olivopontocerebellar, intention tremor to cerebello-olivary." + src(CB, CD))
TRIQ["Inherited ataxias: for each, pick its inheritance and its clues. The number after each is how many clues it has."] = {"name": "Disease", "head": "Clues", "head2": "Inheritance",
  "cause": ["1. Trinucleotide repeat causing mitochondrial dysfunction\n2. Loss of reflexes\n3. Heart disease (cardiomyopathy, myocarditis)\n4. Type 1 diabetes and iron overload",
            "1. DNA repair disorder\n2. B and T cell deficiencies\n3. Frequent sinus and lung infections\n4. High alpha-fetoprotein",
            "1. Ataxia\n2. Slurred speech\n3. Intention tremor", "1. Ataxia\n2. Slurred speech\n3. Parkinsonian signs"]}
q(IN, "Friedreich ataxia degenerates what three pathways?", "1. Spinocerebellar pathways\n2. Dorsal columns\n3. Peripheral sensory nerves",
  ["1. Spinocerebellar pathways\n2. Corticospinal tracts\n3. Peripheral sensory nerves", "1. Basal ganglia\n2. Dorsal columns\n3. Peripheral sensory nerves", "1. Spinocerebellar pathways\n2. Dorsal columns\n3. Optic nerves"],
  "Losing the dorsal columns and sensory nerves is why it is a sensory ataxia with no reflexes." + src(MV))
m(IN, "Episodic ataxia: for each type, pick the channel and the symptoms. The number after each is how many symptoms it has.", [("Type 1 (4)", "Potassium channel (KCNA1)"), ("Type 2 (5)", "Calcium channel (CACNA1)")],
  "Both are autosomal dominant and both are treated with acetazolamide. Memory trick: calcium goes with type 2." + src(CD))
TRIQ["Episodic ataxia: for each type, pick the channel and the symptoms. The number after each is how many symptoms it has."] = {"name": "Type", "head": "Symptoms", "head2": "Channel",
  "cause": ["1. Ataxia\n2. Vertigo\n3. Blurred vision\n4. Double vision", "1. Ataxia\n2. Double vision\n3. Dystonia\n4. Weakness of one side\n5. Headaches"]}
q(IN, "Episodic ataxia types 1 and 2 are both treated with:", "Acetazolamide", ["Propranolol", "Carbamazepine", "Botulinum toxin"], "Both types are also autosomal dominant." + src(CD))

# ---------- Ataxia causes & blood supply ----------
m(CA, "Ataxia onset: what should each onset make you think of?",
  [("Sudden", "Stroke"), ("Acute", "Wernicke encephalopathy, autoimmune, infectious or toxic"), ("Subacute", "Paraneoplastic, gluten, anti-glutamic acid decarboxylase, tumor or posterior fossa mass"), ("Chronic", "Structural lesion, craniovertebral junction lesion, alcohol abuse or multiple system atrophy")],
  "Faster onset means a vascular or toxic cause; slower onset means a growing or degenerative cause." + src(CD))
m(CA, "Which artery supplies the cerebellum at each brainstem level?", [("Mid medulla", "Posterior inferior cerebellar artery"), ("Rostral medulla", "Posterior inferior and anterior inferior cerebellar arteries"),
  ("Mid pons", "Anterior inferior and superior cerebellar arteries"), ("Rostral pons", "Superior cerebellar artery")], "Going up the brainstem, posterior inferior hands off to anterior inferior, then to superior." + src(CD))
m(CA, "Cerebellar artery strokes: match each.", [("Same-side facial and opposite-side body sensory loss, trouble swallowing, Horner syndrome", "Posterior inferior cerebellar artery"),
  ("Same-side ataxia of one half of the body with no brainstem signs", "Superior cerebellar artery"), ("Same-side hearing loss", "Anterior inferior cerebellar artery")],
  "Anterior inferior supplies the inner ear, so hearing loss points to it." + src(CD))

# ---------- Tremor ----------
m(TR, "Resting tremors: which kind is each?", [("Gets better with action", "Parkinsonian"), ("Persists or gets worse with action", "Rubral (Holmes)")], src(CD))
m(TR, "Action tremors: which kind is each?", [("Goal directed", "Intention"), ("Postural, symmetric at onset", "Physiologic"), ("Postural, asymmetric at onset", "Essential")], src(CD))
m(TR, "Action tremor subtypes: match each to when it happens.", [("Arms held out parallel to the floor", "Postural"), ("During voluntary movement, simple or task specific", "Kinetic"),
  ("Moving to and from a target", "Intention"), ("Sustained muscle contraction without movement", "Isometric")], src(CD))
m(TR, "Tremor types: match each description.", [("Present in every normal person, in any joint free to move", "Physiologic"),
  ("Both hands and forearms, mostly symmetric, with posture or action; also head and voice", "Essential"),
  ("Slow, irregular, sometimes jerky; focal; not at complete rest", "Dystonic"), ("Unsteady during quiet standing; stops as soon as you walk", "Orthostatic"),
  ("Soft palate moves rhythmically and keeps going in sleep", "Palatal"), ("Low at rest but violent when holding a posture or moving", "Holmes (rubral)"),
  ("At rest, starts on one side, eases with voluntary movement", "Parkinsonian")], src(CD, MV))
m(TR, "Regular or irregular?", [("Essential tremor", "Regular"), ("Dystonic tremor", "Irregular"), ("Tremor in general", "Regular"), ("Myoclonus", "Irregular")],
  "Tremor keeps a fixed rhythm; myoclonus is brief shock-like jerks with no rhythm." + src(MV))
m(TR, "Tremor treatment and causes: match each.", [("Essential tremor treatment", "Propranolol, primidone or topiramate"), ("Palatal tremor treatment", "Botulinum toxin into the tensor or levator veli palatini"),
  ("Usual cause of Holmes (rubral) tremor", "Multiple sclerosis or brainstem infarct")], src(CD))

# ================= Flashcards =================
B, S, T, L = "Cerebellum basics", "Cerebellar signs", "Tremor basics", "Labeled images"
f(B, "Main functions of the cerebellum (3)", "1. Posture and balance\n2. Muscle tone\n3. Coordinating voluntary movement\n\nIt also sets rate, rhythm, speed and direction of movement, controls eye movements, and processes vestibular and position input.")
f(B, "Which thalamic nucleus goes with the cerebellum?", "Ventral lateral")
f(B, "Which cell type is the hallmark of the cerebellum?", "Purkinje cells")
f(B, "What everyday state shows cerebellar dysfunction well?", "Alcohol intoxication")
f(B, "Cerebellar dysfunction causes:", "Ataxia: imbalance and incoordination of gait, limbs, speech and eye movements")
f(B, "Ataxias are classified as (3)", "1. Acquired\n2. Inherited\n3. Sporadic")
f(B, "Spinocerebellar ataxias", "Over 40 rare progressive genetic disorders that damage the cerebellum and spinal cord, causing gradual loss of balance and coordination")
f(S, "Hypotonia", "Loss of normal resistance when a muscle is moved passively (for example, a floppy baby)")
f(S, "Disequilibrium", "Gait and trunk incoordination")
f(S, "Dyssynergia", "Loss of coordinated muscle activity")
f(S, "Dysarthria", "Slurred or scanning speech")
f(S, "Ataxia (dystaxia)", "Uncoordinated movement")
f(S, "Dysmetria", "Can't stop a movement at the right point (overshoot)")
f(S, "Nystagmus", "Rapid, involuntary, rhythmic eye movement")
f(S, "Dysrhythmia", "Abnormal rhythm and timing")
f(S, "Dysdiadochokinesia", "Can't do rapid alternating movements")
f(S, "Decomposition of movement", "One smooth movement breaks into several jerky ones")
f(T, "Tremor", "Involuntary, rhythmic, oscillating movement of a body part, from alternating or synchronous contractions of opposing muscles")
f(T, "What varies in a tremor, and what stays fixed?", "Amplitude varies; frequency stays fixed")
f(T, "Resting tremor", "In a body part that is relaxed and fully supported against gravity; often fades with action")
f(T, "Action tremor", "Happens when the limb is being used")
CQIMG, CAIMG, IMGS = {}, {}, {}
for k, (name, n) in enumerate([("Midline cerebellum and surroundings", 9), ("Cerebellum lobes from behind", 2), ("Cerebellar arteries", 12), ("Cerebellar blood supply territories", 4)], 1):
    kk = k if k < 4 else 5
    t = f"Label the image: {name}. Name each numbered label ({n})."
    f(L, t, "See the labeled image.")
    CQIMG[t] = f"l{kk}q"; CAIMG[t] = f"l{kk}a"; IMGS[f"l{kk}q"] = I + f"l{kk}q.jpg"; IMGS[f"l{kk}a"] = I + f"l{kk}a.jpg"
