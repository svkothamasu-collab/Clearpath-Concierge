from qlib import *
I = "/tmp/claude-0/s/694672757256/scratchpad/img/hv/"
TITLE = "Neurology Final · Hemispheres, Blood Supply & Strokes"
KICKER = "Neurology · Final · Unit 1 · Hemispheres, Blood Supply & Strokes"
H1 = "Hemispheres, blood supply & strokes"
KEY = "nfu01"
HV, ST, CS, IC, WB = "your Cerebral Hemispheres & Vascular Supply cards (Exams 1 & 2)", "your Strokes cards (Exam 5)", "your Cortical Syndromes cards (Exam 5)", "your in-class practice quiz (Exams 1 & 2)", "your Workbook cards (Exams 1 & 2)"
src = lambda *d: " Source: " + " and ".join(d) + "."
N, ART, SYN, LANG, COR, ACU, CAU = "Questions with a number", "Arteries & territories", "Stroke syndromes", "Language & aphasia", "Cortical syndromes", "Acute stroke care", "Stroke causes & prevention"
SECTIONS = [N, ART, SYN, LANG, COR, ACU, CAU]
SOLO = 1
DISEASES = ["global aphasia", "conduction aphasia", "gerstmann syndrome", "anton syndrome", "balint syndrome", "subarachnoid hemorrhage"]

# ---------- Questions with a number ----------
m(N, "Clot-busting drug (tissue plasminogen activator or tenecteplase) cutoffs: match each.", [("Last known well window with only a noncontrast head CT", "4.5 hours"), ("Window when CT angiography and perfusion qualify", "Up to 24 hours"),
  ("Blood pressure above which you can't give it", "185/110"), ("Platelets below which you can't give it", "100 (thousand)"), ("A direct oral anticoagulant taken within this time rules it out", "48 hours")],
  "If the time of onset is unknown and unwitnessed, an MRI protocol can make a patient eligible regardless of last known well." + src(ST))
m(N, "Stroke care numbers: match each.", [("Days of dual antiplatelet therapy before going to aspirin alone", "21"), ("Systolic target in hemorrhagic stroke", "About 140"),
  ("Symptomatic carotid stenosis that needs surgery", "Above 70%"), ("Carotid stenosis with no symptoms that needs surgery", "Above 90%"), ("Low-density lipoprotein goal", "Below 70"), ("Largest size of a small vessel stroke", "15 mm")],
  "The 21 days comes from the POINT trial: after that, bleeding risk outweighs the benefit." + src(ST))
q(N, "With tissue plasminogen activator, how much more likely is a patient to have minimal or no disability at 3 months?", "30%", ["10%", "50%", "70%"], "Mechanical thrombectomy helps even more, but only with a large vessel occlusion." + src(ST))
q(N, "About how many neurons die every minute without blood supply?", "1.9 million", ["19,000", "190,000", "19 million"], "Time is brain." + src(ST))

# ---------- Arteries & territories ----------
m(ART, "Arteries: match each to what it (or its branch) supplies.", [("Middle cerebral artery", "Most of the lateral frontal and parietal lobes; its lenticulostriate branches supply the caudate, globus pallidus and putamen"),
  ("Anterior cerebral artery", "Medial frontal and parietal cortex; its recurrent artery of Heubner supplies the caudate and anterior limb of the internal capsule"),
  ("Posterior cerebral artery", "Medial occipital and inferomedial temporal lobes; its posterior choroidal branch supplies parts of the thalamus"),
  ("Anterior choroidal artery", "Posterior limb of the internal capsule and the lateral geniculate body")],
  "The anterior choroidal artery comes off the distal internal carotid artery." + src(ST, WB))
m(ART, "Watershed zones: match each.", [("When they are damaged most", "Low-flow states"), ("When they are protected", "When one cerebral artery is blocked")], "They sit at the far edges of two territories, so they suffer when overall pressure drops." + src(HV))
q(ART, "Most venous blood leaves the skull through the:", "Jugular veins", ["Vertebral veins", "Cavernous sinus", "Superior vena cava directly"], src(ST))

# ---------- Stroke syndromes ----------
m(SYN, "Middle cerebral artery strokes: match each set of findings to the infarct.", [
  ("Right face and arm weakness and numbness, aphasia, right visual field loss", "Left middle cerebral (cortical)"),
  ("Left face and arm weakness and numbness, left neglect, left visual field loss, eyes look right, flat affect, unaware of the deficit", "Right middle cerebral (cortical)"),
  ("Pure motor weakness of the right side", "Left middle cerebral (deep)"), ("Pure motor weakness of the left side", "Right middle cerebral (deep)"),
  ("Right hemiplegia, right numbness, right hemianopia, global aphasia, eyes look left", "Left middle cerebral (stem)"),
  ("Left hemiplegia, left numbness, left hemianopia, profound left neglect, eyes look right", "Right middle cerebral (stem)")],
  "Aphasia means left; neglect means right. The eyes look toward the side of the stroke. Deep branches hit only the internal capsule, so weakness is pure motor." + src(HV, ST, IC))
m(SYN, "Anterior and posterior cerebral artery strokes: match each.", [
  ("Right leg weakness and numbness, grasp reflex, behavior change, transcortical aphasia", "Left anterior cerebral"), ("Left leg weakness and numbness, grasp reflex, behavior change, left neglect", "Right anterior cerebral"),
  ("Right hemianopia, alexia without agraphia, aphasia, right numbness and weakness", "Left posterior cerebral"), ("Left hemianopia, left numbness and weakness", "Right posterior cerebral")],
  "Anterior cerebral strokes hit the leg (medial strip of the homunculus) plus frontal behavior: apathy (abulia), disinhibition, akinetic mutism. Posterior cerebral strokes hit vision and memory; both sides gives cortical blindness. Your in-class quiz card says \"alexia with agraphia\" for the left posterior cerebral artery, but your Hemispheres card and the classic syndrome say alexia WITHOUT agraphia." + src(HV, ST, IC))
q(SYN, "A right-handed patient suddenly has right face and arm weakness (worse than the leg) and aphasia. Where is the stroke?", "Left middle cerebral artery",
  ["Right middle cerebral artery", "Left anterior cerebral artery", "Left posterior cerebral artery"], "Aphasia means left; face and arm worse than leg means middle cerebral, which supplies the motor cortex face and arm area and Broca's area." + src(IC))
m(SYN, "Deep and other strokes: match each set of findings.", [("Opposite-side sensory loss, memory and executive problems, slurred speech, clumsy hand", "Thalamus"),
  ("Severe opposite-side weakness of face, arm and leg; can have sudden one-sided tremor, slowness or chorea", "Basal ganglia"),
  ("Brief, painless vision loss in one eye, like everything going dark", "Amaurosis fugax"), ("Opposite-side or both-side weakness", "Watershed")],
  "Amaurosis fugax is the \"stroke of the eye.\"" + src(ST))
q(SYN, "Children with stroke often present with:", "Seizures or altered mental status", ["Sudden one-sided weakness only", "Thunderclap headache", "Brief vision loss in one eye"], src(ST))
q(SYN, "A venous stroke patient on a heparin drip develops a hemorrhage. What do you do with anticoagulation?", "Continue it", ["Stop it permanently", "Reverse it with vitamin K", "Switch to aspirin"],
  "Venous strokes come from venous thrombosis: headache, altered mental status, vision changes, cranial nerve palsies. Treat with heparin, then oral anticoagulation, and keep going even if it bleeds." + src(ST))

# ---------- Language & aphasia ----------
m(LANG, "Aphasias: for each, pick fluency, comprehension and repetition.", [("Broca", "Intact"), ("Wernicke", "Impaired"), ("Global", "Impaired"), ("Conduction", "Intact"), ("Transcortical motor", "Intact"), ("Transcortical sensory", "Impaired"), ("Mixed transcortical", "Impaired")],
  "Transcortical aphasias are Broca, Wernicke or global with repetition preserved. Broca and Wernicke also impair naming." + src(CS))
TRIQ = {"Aphasias: for each, pick fluency, comprehension and repetition.": {"name": "Aphasia", "head": "Fluency", "head2": "Comprehension", "head3": "Repetition",
  "cause": ["Non-fluent", "Fluent", "Non-fluent", "Fluent", "Non-fluent", "Fluent", "Non-fluent"], "third": ["Impaired", "Impaired", "Impaired", "Impaired", "Intact", "Intact", "Intact"]}}
m(LANG, "Which aphasia goes with each finding? The number after each is how many findings it has.", [("1. Frustrated, aware of the deficit\n2. Slurred speech\n3. Right face and arm weakness", "Broca (3)"),
  ("1. Opposite visual field cut\n2. Apraxia\n3. Unaware of the deficit", "Wernicke (3)")], "Both come from left middle cerebral artery strokes. Broca is near the motor strip; Wernicke is farther back, near the optic radiations." + src(CS))
m(LANG, "Aphasia locations: match each.", [("Global", "Middle cerebral stroke hitting both the superior and inferior divisions"), ("Conduction", "Damage to the arcuate fasciculus"),
  ("Transcortical motor", "Anterior–middle cerebral watershed"), ("Transcortical sensory", "Middle–posterior cerebral watershed"), ("Mixed transcortical", "Subcortical lesions and both watersheds")],
  "Watershed strokes spare the arcuate fasciculus, which is why transcortical aphasias keep repetition." + src(CS))
m(LANG, "Dominant or non-dominant hemisphere?", [("Language", "Dominant"), ("Complex motor planning", "Dominant"), ("Exact, step-by-step arithmetic", "Dominant"), ("Following written directions", "Dominant"),
  ("Prosody (emotion in speech)", "Non-dominant"), ("Spatial attention", "Non-dominant"), ("Estimating quantity, lining up columns of numbers", "Non-dominant"), ("Finding your way by spatial sense", "Non-dominant"), ("Emotional side of music", "Non-dominant")],
  "Dominant (usually left) is sequential and analytic; non-dominant is spatial and emotional." + src(CS))
m(LANG, "Hearing loss from the cortex: match each.", [("Both primary auditory cortices damaged: knows a sound happened but can't tell words from a phone ringing or a dog barking", "Cortical deafness"),
  ("One lesion in the dominant auditory cortex: can identify sounds but can't understand spoken words", "Pure word deafness")], src(CS))

# ---------- Cortical syndromes ----------
m(COR, "Reading and writing: match each to its lesion.", [("Alexia", "Dominant occipital cortex"), ("Agraphia", "Dominant inferior parietal lobule")], "Gerstmann syndrome gives agraphia without aphasia." + src(CS))
m(COR, "Cortical syndromes: for each, pick its description and the area damaged.", [("Apraxia", "Disconnection of the posterior parietal cortex from the lateral premotor area"), ("Aphemia", "Dominant frontal operculum"), ("Neglect (hemineglect)", "Non-dominant (right) parietal and frontal cortex")],
  "Apraxia is a disconnection: the plan (parietal) can't reach the motor programmer (premotor)." + src(CS))
TRIQ["Cortical syndromes: for each, pick its description and the area damaged."] = {"name": "Condition", "head": "Description", "head2": "Area",
  "cause": ["Can't do learned, purposeful actions (\"muscle memory\")", "Can't produce speech movements (verbal apraxia)", "Ignores one side of the body and space, though each sense works"]}
m(COR, "Visual cortex syndromes: match each to its lesion.", [("Cortical blindness with denial of it (Anton syndrome)", "Both primary visual cortices"),
  ("Can't see a scene as a whole, misreaches under vision, can't aim the eyes (Balint syndrome)", "Both dorsolateral parieto-occipital cortices (middle–posterior cerebral watershed)"),
  ("Can't recognize faces (prosopagnosia)", "Both fusiform gyri"), ("Can't name or match colors (achromatopsia)", "Opposite inferior occipitotemporal cortex")],
  "Anton = anosognosia: the patient is blind and denies it, with the front of the visual pathway intact." + src(CS))
m(COR, "Frontal lobe lesions: match each.", [("Dorsolateral prefrontal", "Poor executive function, perseveration, poor working memory"), ("Medial prefrontal", "Emotional change, low motivation and drive"), ("Orbitofrontal", "Impulsive, disinhibited, poor judgment and insight")], src(CS))

# ---------- Acute stroke care ----------
q(ACU, "First step in a code stroke:", "Decide whether the patient can get a clot-busting drug", ["Get an MRI", "Start aspirin", "Lower the blood pressure to normal"],
  "That means: last known well, when symptoms started and whether it was witnessed, a neuro exam, and a noncontrast head CT." + src(ST))
q(ACU, "Which three things must be true to give a clot-busting drug with only a noncontrast head CT?", "1. Sudden focal deficit\n2. Disabling deficit\n3. Last known well within 4.5 hours",
  ["1. Sudden focal deficit\n2. Mild deficit\n3. Last known well within 4.5 hours", "1. Sudden focal deficit\n2. Disabling deficit\n3. Last known well within 24 hours", "1. Gradual deficit\n2. Disabling deficit\n3. Last known well within 4.5 hours"], src(ST))
q(ACU, "Which is NOT an absolute contraindication to a clot-busting drug?", "Age over 80", ["Hemorrhage on head CT", "Warfarin with a high international normalized ratio", "History of lobar hemorrhage"],
  "The card's list: hemorrhage, blood pressure over 185/110, platelets under 100, anticoagulation (heparin with high partial thromboplastin time, warfarin with high international normalized ratio, a direct oral anticoagulant in 48 hours), brain metastasis, prior lobar hemorrhage." + src(ST))
q(ACU, "Mechanical thrombectomy beats tissue plasminogen activator, but only if the patient has:", "A large vessel occlusion", ["A small vessel stroke", "A hemorrhage", "Symptoms for under 1 hour"], src(ST))
q(ACU, "Acute management of a hemorrhagic stroke focuses on:", "Blood pressure control", ["Clot-busting drugs", "Dual antiplatelets", "Mechanical thrombectomy"], src(ST))

# ---------- Stroke causes & prevention ----------
m(CAU, "Ischemic stroke causes: match each clue.", [("Single deep lesion under 15 mm from lipohyalinosis, usually high blood pressure", "Small vessel"),
  ("Strokes in several vascular territories from atrial fibrillation", "Cardioembolic"), ("One-sided watershed strokes, or emboli beyond a narrowed artery", "Large artery atherosclerosis")],
  "Small vessel strokes sit in the deep white matter, basal ganglia, internal capsule, corona radiata or thalamus." + src(ST))
m(CAU, "Prevention: match each drug or plan to its use.", [("Aspirin plus clopidogrel for 21 days, then aspirin alone", "Most ischemic strokes"), ("Apixaban, preferred over warfarin", "Atrial fibrillation"),
  ("Medical therapy (dual antiplatelets, high-intensity statin); avoid stenting", "Intracranial atherosclerosis"), ("Surgery plus high-intensity statin", "Symptomatic extracranial carotid stenosis above 70%")],
  "ARISTOTLE trial: apixaban was slightly better than warfarin with less bleeding. A completely blocked carotid gets no surgery." + src(ST))
q(CAU, "In atrial fibrillation, clots form mainly in the:", "Left atrial appendage", ["Left ventricle", "Carotid bulb", "Pulmonary veins"], "Stagnant flow in the atrial appendage. Anticoagulate with a CHA₂DS₂-VASc score of 2 or more; a prior stroke counts 2." + src(ST))

# ================= Flashcards =================
B, CF, IM = "Stroke basics", "Cortex & language facts", "Labeled images"
f(B, "Stroke", "Lack of blood flow to the end-organ tissue")
f(B, "Ischemic stroke vs transient ischemic attack vs hemorrhagic stroke", "Ischemic: a blocked vessel cuts blood flow to part of the brain\nTransient ischemic attack: temporary lack of flow, no permanent damage\nHemorrhagic: blood flows where it shouldn't inside the skull")
f(B, "Share of strokes that are ischemic", "70–80%")
f(B, "Stroke in the US (public health)", "About 800,000 strokes a year: about 600,000 first-time and about 100,000 repeat\nStroke was 17.5% of cardiovascular deaths (2022)")
f(B, "Stroke is a leading cause of:", "Long-term disability")
f(B, "First-ever medication for acute stroke", "Tissue plasminogen activator, a thrombolytic that dissolves formed clots")
f(B, "Antiplatelets for stroke prevention", "Aspirin 81 mg daily, or dual therapy: aspirin 81 mg plus clopidogrel (Plavix) 75 mg daily")
f(B, "Anticoagulants and their main use", "Warfarin, apixaban (Eliquis), rivaroxaban (Xarelto); main use is atrial fibrillation")
f(CF, "The cortex is made of:", "Gray matter")
f(CF, "Dominant hemisphere", "The side mainly responsible for language; the left in the vast majority of people")
f(CF, "Broca's area and Wernicke's area", "Broca: fluency (motor speech); projects to the primary motor cortex\nWernicke: comprehension; projects to the primary auditory cortex\nBoth usually on the left")
f(CF, "Arcuate fasciculus", "Main connection between Broca's and Wernicke's areas; turns words into sounds and sounds into words")
f(CF, "Which projections help with each part of language? (3)", "1. Frontal: planning and forming complex speech\n2. Parietal and temporal: comprehension\n3. Non-dominant hemisphere (through the corpus callosum): emotion in speech")
f(CF, "Alexia and agraphia", "Alexia: can't read\nAgraphia: can't write")
f(CF, "Macropsia, micropsia, metamorphopsia", "Objects look distorted in size or shape")
f(CF, "Lobe functions (4)", "1. Frontal: opposite-side voluntary movement, planning, personality\n2. Parietal: opposite-side sensation, spatial integration\n3. Temporal: hearing, memory, language\n4. Occipital: vision")
f(CF, "Motor and sensory homunculus: where are they?", "Motor: in front of the central sulcus (primary motor cortex)\nSensory: behind it (primary somatosensory cortex)\nEach controls the opposite side of the body")
f(CF, "Central sulcus and Sylvian fissure", "Central sulcus separates the frontal and parietal lobes (motor from sensory strip)\nSylvian fissure is the lateral sulcus")
f(CF, "The internal capsule carries:", "Voluntary motor fibers")
CQIMG, CAIMG, IMGS = {}, {}, {}
for k, name in [(1, "CT of a middle cerebral artery infarct"), (4, "Lobes and motor and sensory strips, lateral view"), (5, "Motor, sensory and visual cortex, medial view"), (6, "Head and neck arteries, side view"), (7, "Neck arteries and skull foramina"),
                (8, "Arteries at the base of the brain"), (9, "Aneurysm sites"), (10, "Circle of Willis and brainstem arteries"), (11, "Medial hemisphere arteries"), (12, "Cerebral artery territories"), (13, "Middle cerebral artery branches"),
                (14, "Deep branches, coronal view"), (15, "Blood supply of the basal ganglia and thalamus"), (16, "Blood supply of the internal capsule"), (18, "Deep and surface territories, axial view"), (20, "Watershed zones")]:
    n = {1: 1, 4: 15, 5: 8, 6: 16, 7: 13, 8: 16, 9: 5, 10: 3, 11: 5, 12: 3, 13: 4, 14: 8, 15: 4, 16: 4, 18: 8, 20: 5}[k]
    t = f"Label the image: {name}. Name each numbered label ({n})."
    f(IM, t, "See the labeled image.")
    CQIMG[t] = f"l{k}q"; CAIMG[t] = f"l{k}a"; IMGS[f"l{k}q"] = I + f"l{k}q.jpg"; IMGS[f"l{k}a"] = I + f"l{k}a.jpg"
