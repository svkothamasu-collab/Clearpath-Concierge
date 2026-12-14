# Hand-written wording for questions that read oddly (user request).
# Rule: the same facts as the original card stay learnable. Every blank is asked somewhere or shown,
# and lines that are not tested move to "note", which is shown after answering.
# REW: matched by the start of the card text; parts = [[blanks asked], stem]. Repeating blank 1 in a later
# part keeps that part readable without showing an earlier answer.
# TXT: exact final question text -> new text (merged look-alike questions and single questions).

def b(k): return f"⟦({k}) _____⟧"

REW = [
# ---------------- Hemispheres, blood supply & strokes ----------------
dict(match="Public Health of Strokes", parts=[
    [[1, 2], f"Stroke in the US (2022):\n{b(1)}% of cardiovascular disease deaths were due to stroke\nEvery year, about {b(2)} people have a stroke"],
    [[3, 4], f"Of the people who have a stroke in the US each year:\nAbout {b(3)} are having their first stroke\nAbout {b(4)} have had a stroke before"]]),
dict(match="Absolute Contraindications for tPA/TNK:", parts=[
    [[1, 2], f"Absolute contraindications to tPA/TNK:\nCT head showing {b(1)}\nBlood pressure > {b(2)}"],
    [[3, 4], f"More absolute contraindications to tPA/TNK:\nPlatelets < {b(3)}\nUse of {b(4)} (heparin with elevated PTT, warfarin with elevated INR, or a DOAC within the last 48 hours)"]],
    note="Also absolute contraindications: evidence of brain metastasis, and a history of lobar hemorrhage."),
dict(match="(1) _____:\n(2) _____ 81mg daily\nDual antiplatelet therapy", parts=[
    [[1, 2], f"{b(1)} lower the risk of recurrent stroke, balanced against bleeding risk\nOne option: {b(2)} 81 mg daily"],
    [[1, 3, 4], f"{b(1)} given as dual therapy (DAPT):\n{b(3)} 81 mg daily\n+ {b(4)} 75 mg daily"]]),
dict(match="(1) _____:\nLesions to (2) _____\nClassic triad:", parts=[
    [[1, 2, 3], f"{b(1)} is caused by lesions of the {b(2)}\nOne feature of its classic triad: {b(3)}"],
    [[1, 4, 5], f"The classic triad of {b(1)} also includes:\n{b(4)}\n{b(5)}"]]),
# ---------------- Brain environs & imaging ----------------
dict(match="CT units:\nAir: (1) _____", parts=[
    [[1, 2, 3], f"CT units:\nAir: {b(1)}\nFat: {b(2)}\nWater: {b(3)}"],
    [[4, 5, 6], f"CT units:\nSoft tissue: {b(4)}\nBlood: {b(5)}\nBone: {b(6)}"]]),
# ---------------- Brainstem & cranial nerves ----------------
dict(match="The way you can tell if double vision is due to misalignment", parts=[
    [[1, 2, 3], f"Cover one eye to tell whether double vision is due to misalignment:\nIf the double vision {b(1)} (goes away or is still present) → {b(2)} due to {b(3)}"],
    [[4, 5, 6], f"Cover one eye to tell whether double vision is due to misalignment:\nIf the double vision {b(4)} (goes away or is still present) → {b(5)}, usually {b(6)}"]]),
dict(match="Pupil-(1) _____ third nerve palsy is due to a (2) _____ most commonly because of", parts=[
    [[1, 2], f"Pupil-{b(1)} third nerve palsy is due to a {b(2)}"],
    [[1, 3, 4], f"Pupil-{b(1)} third nerve palsy:\nMost commonly caused by {b(3)}\nThe pupil is {b(4)} (dilated or constricted)"]]),
dict(match="Most common causes of CN (1) _____ palsies:\n(2) _____ (classically (3) _____)", parts=[
    [[1, 2, 3], f"A most common cause of CN {b(1)} palsy: {b(2)}, classically of the {b(3)}"],
    [[1, 4, 5], f"Another most common cause of CN {b(1)} palsy: {b(4)}\nIts first sign: {b(5)}"]]),
dict(match="Most common causes of CN (1) _____ palsies:\n(2) _____\n(3) _____ (classically the (4) _____)", parts=[
    [[1, 2], f"A most common cause of CN {b(1)} palsy: {b(2)}"],
    [[1, 3, 4], f"Another most common cause of CN {b(1)} palsy: {b(3)}, classically of the {b(4)}"]]),
dict(match="In 4th nerve palsies patients have trouble with", parts=[
    [[1, 2], f"4th nerve palsy patients have trouble with {b(1)} (ipsi or contra)lateral head tilt\nRight 4th nerve palsy → trouble with {b(2)} head tilt"],
    [[3, 4], f"4th nerve palsy and head tilt:\nLeft 4th nerve palsy → trouble with {b(3)} head tilt\nWhen you walk in, the patient may be tilting their head toward the {b(4)} (affected or unaffected) side"]]),
dict(match="The (1) _____ nerve:\nThe only CN to exit (2) _____", parts=[
    [[1, 2, 3], f"The {b(1)} nerve is:\nThe only CN to exit {b(2)}\nThe only CN with all of its input from a {b(3)} nucleus"],
    [[1, 4, 5], f"The {b(1)} nerve is also:\nThe {b(4)} CN (longest intracranial course)\nThe {b(5)} CN"]]),
dict(match="4 treatment options of Diplopia:", parts=[
    [[1, 2], f"Treatment options for diplopia (1 and 2 of 4):\n{b(1)} (not great for chronic problems)\n{b(2)}"],
    [[3, 4], f"Treatment options for diplopia (3 and 4 of 4):\n{b(3)} (not really done)\n{b(4)} (best for chronic problems)"]]),
dict(match="Bart's RULE OF 4's is coming back!", parts=[
    [[1], f"Rule of 4's (brainstem localization):\nThe 4 midline structures that start with M: {b(1)}"],
    [[2], f"Rule of 4's (brainstem localization):\nThe 4 side structures that start with S: {b(2)}"],
    [[3, 4, 5], f"Rule of 4's: which cranial nerves are where?\n4 in the medulla: {b(3)}\n4 in the pons: {b(4)}\n4 above the pons: {b(5)}"]],
    note="The rule of 4's is the easiest way to localize brainstem lesions from a presentation."),
dict(match="71-year-old man with diabetes and hypertension presents to the ED 2 hours", parts=[
    [[1, 2, 3], f"71-year-old man with diabetes and hypertension, 2 hours of right-sided weakness.\nMild dysarthria, mild right lower facial weakness, 3/5 right arm and leg → think {b(1)}, which localizes {b(2)} (medial or lateral)\nComplete left ptosis with limited adduction, depression and elevation → think {b(3)}"],
    [[4, 5, 6], f"71-year-old man: mild dysarthria, right lower face and right arm and leg weakness, plus complete left ptosis with limited adduction, depression and elevation.\nThe lesion is in the {b(4)} (right or left) {b(5)} (brainstem location)\nThis is {b(6)}"]]),
dict(match="(1) _____:\nInvolves the\n(2) _____ (contralateral hemiparesis", fix={1: "Benedikt syndrome", 2: "Corticospinal tract", 3: "Third nerve fascicle", 4: "Red nucleus"}, parts=[
    [[1, 2], f"{b(1)} (midbrain tegmentum, anterior and posterior) involves the:\n{b(2)} → contralateral hemiparesis"],
    [[1, 3, 4], f"{b(1)} also involves the:\n{b(3)} → ipsilateral third nerve palsy\n{b(4)} → contralateral involuntary movements"]]),
dict(match="68 year old woman presents for evaluation of right sided weakness", parts=[
    [[1, 2, 3], f"68-year-old woman being evaluated for right-sided weakness. Exam: dysarthria.\nModerate right facial weakness → think {b(1)}\n4/5 left-sided weakness → think {b(2)}\nThese localize {b(3)} (medial or lateral)"],
    [[4, 5, 6], f"68-year-old woman: dysarthria, moderate right facial weakness, 4/5 left-sided weakness.\nShe cannot turn either eye to the right → think {b(4)}\nThe lesion is in the {b(5)} (brainstem location)\nThis is {b(6)}"]]),
dict(match="A 24-year-old woman presents to the ED with vertigo and imbalance", parts=[
    [[1, 2, 3], f"24-year-old woman with vertigo and imbalance since a chiropractic neck manipulation 2 days ago, with right neck pain and headache.\nRight arm ataxia → {b(1)}\nDecreased pinprick on the right face → {b(2)}\nDecreased pinprick on the left body → {b(3)}"],
    [[4, 5, 6], f"24-year-old woman with vertigo after neck manipulation: right arm ataxia, decreased pinprick on the right face and left body, and right Horner syndrome.\nRight Horner syndrome → {b(4)}\nThe tracts involved make this {b(5)} (medial or lateral)\nThis is {b(6)}"]],
    note="The sympathetic tract and the anterolateral system are what tell you the lesion is lateral."),
dict(match="A 71-year-old man presents with right sided weakness\nNeurological exam:\nRight arm and leg weakness", parts=[
    [[1, 2, 3], f"71-year-old man with right-sided weakness.\nRight arm and leg weakness → {b(1)}, which localizes {b(2)} (medial or lateral)\nRight body vibration and proprioception loss → {b(3)}"],
    [[4, 5], f"71-year-old man: right arm and leg weakness, right body vibration and proprioception loss, and left tongue weakness.\nThe vibration/proprioception pathway localizes {b(4)} (medial or lateral)\nLeft tongue weakness → CN {b(5)}"],
    [[6, 7], f"71-year-old man: right arm and leg weakness, right body vibration and proprioception loss, and left tongue weakness.\nThe lesion is in the {b(6)} (brainstem location)\nThis is {b(7)}"]]),
# ---------------- Spinal cord & roots ----------------
dict(match="The spinal cord has more (1) _____ matter", parts=[
    [[1, 2], f"The spinal cord is thicker where it has more {b(1)} matter: at the {b(2)} levels"],
    [[3, 4], f"The upper spinal cord enlargement:\nThe {b(3)} enlargement, at {b(4)}"],
    [[5, 6], f"The lower spinal cord enlargement:\nThe {b(5)} enlargement, at {b(6)}"],
    [[7, 8], f"{b(7)} matter is thickest at the {b(8)} levels"],
    [[9, 10], f"The {b(9)} cord is mostly {b(10)} matter"]]),
dict(match="The cardinal features of spinal cord disease:", fix={1: "Bilateral"}, parts=[
    [[1, 2, 3], f"Cardinal features of spinal cord disease:\n{b(1)} (bilateral or unilateral) leg weakness with extensor plantar responses\nReflexes are {b(2)}, and {b(3)} is present (not in the days right after an acute lesion)"],
    [[4, 5], f"Cardinal features of spinal cord disease, besides leg weakness and reflex changes:\n{b(4)}\n{b(5)}"]],
    note="The arms are weak too if the lesion is high enough to affect the cervical cord."),
dict(match="In acute spinal cord lesions there is often an initial phase of", parts=[
    [[1, 2], f"Acute spinal cord lesions often start with a phase of {b(1)}, with {b(2)} (spastic or flaccid) paralysis"],
    [[1, 3, 4], f"In {b(1)}:\nParalysis is {b(3)} (below or above) the lesion\nImpaired sympathetic outflow to vascular smooth muscle → {b(4)} BP"]],
    note="Spinal shock also causes loss of tendon reflexes and absent sphincter reflex and tone."),
dict(match="How do we examine patients?\n(1) _____: (2) _____", parts=[
    [[1, 3, 5], f"Which tract does each exam test?\n{b(1)}: grade all muscle movement on both sides and compare\n{b(3)}: sharp vs dull in each dermatome, eyes closed\n{b(5)}: vibration, proprioception, Romberg's test, gait ataxia, light touch"],
    [[7], f"Spinal cord exam: in some emergency cases, also check {b(7)}"]]),
dict(match="Spinal cord lesions cause (1) _____lateral", parts=[
    [[1, 3, 5], f"Side of the deficit after a spinal cord lesion:\nVibration and proprioception: {b(1)}lateral\nPain and temperature: {b(3)}lateral\nMotor: {b(5)}lateral"]]),
dict(match="Spinal cord syndrome differentials:", parts=[
    [[1, 2], f"Spinal cord syndrome differential:\n{b(1)}: loss of myelin in the {b(2)} columns, causing weakness and sensory symptoms"],
    [[3, 4], f"Spinal cord syndrome differential:\n{b(3)}: affects the {b(4)} columns, causing loss of proprioception, diminished reflexes, and tabetic gait (high steppage with the feet falling flat)"]]),
dict(match="(1) _____: pathologic process affecting the nerve root", parts=[
    [[1, 2, 3], f"{b(1)} is a disease process of the nerve root\nIts causes are divided into {b(2)} and {b(3)}"],
    [[1, 4, 5], f"Most cases of {b(1)} are due to {b(4)}\nTwo examples: {b(5)}"]]),
dict(match="(1) _____: a tear in the (2) _____ (outer layer)", parts=[
    [[1, 2], f"{b(1)}: a tear in the {b(2)} (outer layer), from intervertebral pressure and degeneration of the ligament fibers"],
    [[1, 3, 4], f"In {b(1)}, the {b(3)} (inner layer) prolapses through the {b(4)}"]]),
dict(match="(1) _____: performed by passively raising one leg", parts=[
    [[1, 2], f"{b(1)}: passively raise one leg 30-60 degrees off the exam table, putting tension on the {b(2)} nerve"],
    [[1, 3, 4], f"A positive {b(1)} = {b(3)}\nThis suggests lower lumbar nerve root involvement ({b(4)})"]]),
dict(match="(1) _____ radiculopathies present with pain that radiates down the (2) _____, sensory loss", parts=[
    [[1, 2], f"{b(1)} radiculopathy: pain radiates down the {b(2)}"],
    [[1, 3, 4], f"{b(1)} radiculopathy:\nSensory loss {b(3)}\nWeak {b(4)}\nReflexes are normal"]]),
dict(match="(1) _____ radiculopathies present with pain that radiates down the (2) _____, weakness of", parts=[
    [[1, 2, 3], f"{b(1)} radiculopathy: pain radiates down the {b(2)}, with weak {b(3)}"],
    [[1, 4, 5], f"{b(1)} radiculopathy:\nReduced sensation on the {b(4)}\nThe {b(5)} reflex is lost"]]),
dict(match="(1) _____ colonizes the (2) _____ after initial infection", parts=[
    [[1, 2], f"After the first infection, {b(1)} stays latent for years in the {b(2)}"],
    [[1, 3, 4], f"Reactivation of {b(1)} causes a {b(3)} of the {b(4)} roots"]]),
# ---------------- Cerebellum & tremor ----------------
dict(match="Ataxia-Telangiectasia:", parts=[
    [[1, 2, 3], f"Ataxia-telangiectasia, a neurodegenerative disorder, is caused by mutations in the {b(1)} gene on chromosome {b(2)}, with {b(3)} inheritance"],
    [[4, 5, 6], f"Ataxia-telangiectasia:\nIt is a {b(4)} disorder\n{b(5)} make patients prone to frequent sinopulmonary infections\nSerum finding: {b(6)}"]]),
dict(match="Friedreich Ataxia:", parts=[
    [[1, 2, 3], f"Friedreich ataxia (progressive sensory ataxia and areflexia) is caused by mutations in the {b(1)} gene on chromosome {b(2)}, with {b(3)} inheritance"],
    [[4, 5, 6], f"Friedreich ataxia:\nA {b(4)} disease that leads to {b(5)} dysfunction\nComplications: {b(6)}"]]),
dict(match="Action tremors:\n(1) _____ tremor: when both arms", parts=[
    [[1, 2], f"Types of action tremor:\n{b(1)} tremor: when both arms are held up parallel to the floor\n{b(2)} tremor: during voluntary movement (simple or task-specific)"],
    [[3, 4], f"Types of action tremor:\n{b(3)} tremor: when moving a body part to and from a target\n{b(4)} tremor: during sustained muscle contraction without movement"]]),
# ---------------- Basal ganglia & movement disorders ----------------
dict(match="(1) _____\nautosomal (2) _____\ndisorder of biliary copper", parts=[
    [[1, 2, 3], f"{b(1)}: an autosomal {b(2)} disorder of biliary copper excretion that causes {b(3)}"],
    [[1, 4, 5], f"{b(1)} also causes:\nA {b(4)} tremor\nDegeneration of the {b(5)}"]]),
dict(match="What do we mean by localization?", parts=[
    [[1, 2, 3], f"Localizing a movement disorder:\n{b(1)}: which network is involved?\n{b(2)}: what is disrupting the {b(3)}?"],
    [[4, 5], f"Localizing a movement disorder:\n{b(4)}: what is driving the {b(5)}?"]]),
dict(match="Three major motor systems:", parts=[
    [[1, 2, 3], f"One of the three major motor systems:\n{b(1)}\nFunction: {b(2)}\nDeficit: {b(3)}"],
    [[4, 5, 6], f"Another of the three major motor systems:\n{b(4)}\nFunction: {b(5)}\nDeficit: {b(6)}"],
    [[7, 8], f"The third major motor system:\n{b(7)}\nFunction: {b(8)}"]]),
dict(match="The oculomotor aspect of the motor circuit", parts=[
    [[1, 2, 3], f"Oculomotor basal ganglia circuit (gaze and visual orientation):\nInput: prefrontal and posterior parietal cortex → caudate nucleus\nOutput: GPi and SN → thalamus ({b(1)} and {b(2)} nuclei)\nThe {b(3)} nucleus projects to the frontal eye fields, where gaze starts"],
    [[4, 5], f"Oculomotor basal ganglia circuit:\nThe {b(4)} thalamic nucleus connects with limbic and prefrontal networks for orienting toward salient or rewarding stimuli\nThe SN also projects to the {b(5)}, which coordinates and directs eye movements"]]),
dict(match="(1) _____:\nOrigin: (2) _____\nTone: (3) _____", parts=[
    [[1, 2, 3], f"{b(1)}:\nOrigin: {b(2)}\nTone: {b(3)}"],
    [[1, 4, 5], f"{b(1)}:\nReflexes: {b(4)}\nPattern: {b(5)}"],
    [[1, 6], f"{b(1)}:\nSuppression: {b(6)}"]]),
]

TXT = {
"Part 1 of 2:\n1. ⟦_____⟧: ⟦_____⟧ (presentation); ⟦_____⟧ (radicular pain); Symmetrical motor strength (motor strength); _____ (reflexes affected); Localized numbness to perianal area, symmetrical and bilateral (sensory); Early urinary and fecal incontinence (sphincter dysfunction); _____ (impotence)\n2. ⟦_____⟧: ⟦_____⟧ (presentation); ⟦_____⟧ (radicular pain); Asymmetric, areflexic paraplegia, atrophy more common (motor strength); _____ (reflexes affected); Localized numbness at saddle area, asymmatrical, unilateral (sensory); Urinary and fecal incontinence tend to present late (sphincter dysfunction); _____ (impotence)":
    "Part 1 of 2:\nFor each syndrome, pick its name · presentation · radicular pain:\n1. Symmetric motor strength; perianal numbness (symmetric, bilateral); early urinary and fecal incontinence\n2. Asymmetric areflexic paraplegia, atrophy more common; saddle numbness (asymmetric, unilateral); incontinence tends to come late",
"Part 2 of 2:\n1. _____: _____ (presentation); _____ (radicular pain); Symmetrical motor strength (motor strength); ⟦_____⟧ (reflexes affected); Localized numbness to perianal area, symmetrical and bilateral (sensory); Early urinary and fecal incontinence (sphincter dysfunction); ⟦_____⟧ (impotence)\n2. _____: _____ (presentation); _____ (radicular pain); Asymmetric, areflexic paraplegia, atrophy more common (motor strength); ⟦_____⟧ (reflexes affected); Localized numbness at saddle area, asymmatrical, unilateral (sensory); Urinary and fecal incontinence tend to present late (sphincter dysfunction); ⟦_____⟧ (impotence)":
    "Part 2 of 2:\nFor each syndrome, pick reflexes affected · impotence:\n1. Symmetric motor strength; perianal numbness (symmetric, bilateral); early urinary and fecal incontinence\n2. Asymmetric areflexic paraplegia, atrophy more common; saddle numbness (asymmetric, unilateral); incontinence tends to come late",
}

TXT["Part 1 of 3:\nRule of 4's (brainstem localization):\nThe 4 midline structures that start with M: ⟦(1) _____⟧"] = dict(text="Part 1 of 3:\nRule of 4's (brainstem localization):\nThe 4 midline structures that start with M: ⟦(1) _____⟧",
    wrong=["Spinocerebellar pathway, Spinothalamic pathway, sensory nucleus of the 5th nerve, sympathetic pathway", "Motor pathway, Medial lemniscus, Spinothalamic pathway, Motor nuclei 3, 4, 6, & 12", "Motor pathway, Medial lemniscus, MLF, sensory nucleus of the 5th nerve"])
TXT["Part 2 of 3:\nRule of 4's (brainstem localization):\nThe 4 side structures that start with S: ⟦(2) _____⟧"] = dict(text="Part 2 of 3:\nRule of 4's (brainstem localization):\nThe 4 side structures that start with S: ⟦(2) _____⟧",
    wrong=["Motor pathway, Medial lemniscus, MLF, Motor nuclei 3, 4, 6, & 12", "Spinocerebellar pathway, Medial lemniscus, sensory nucleus of the 5th nerve, sympathetic pathway", "Spinocerebellar pathway, Spinothalamic pathway, MLF, sympathetic pathway"])

REW += [
# ---------------- Neurotransmitters & histology ----------------
dict(match="When (1) _____ channels open, (2) _____ flows from", parts=[
    [[1, 2], f"When {b(1)} channels open, {b(2)} flows down its concentration gradient"],
    [[1, 3, 4], f"When {b(1)} channels open, the ion flows {b(3)} because of its concentration gradient ({b(4)})"]]),
dict(match="(1) _____ in pathological conditions:\nReactive astrogliosis:", parts=[
    [[1, 2, 3], f"{b(1)} in disease — reactive astrogliosis:\nUpregulation of {b(2)}\nFormation of {b(3)}"],
    [[1, 4, 5], f"{b(1)} in disease — neuroprotection:\nUptake of excess {b(4)} via {b(5)}"],
    [[1, 6], f"{b(1)} in disease — neuroprotection:\nSecretion of neurotrophic factors ({b(6)})"],
    [[1, 7, 8], f"{b(1)} in disease — neurotoxicity (chronic states):\nRelease of {b(7)}\nImpaired {b(8)} clearance, promoting excitotoxic damage"]]),
dict(match="(1) _____ in pathological conditions:\n(2) _____ impairs axonal function", parts=[
    [[1, 2], f"{b(1)} in disease: {b(2)} impairs axonal function"],
    [[3, 4], f"In disease, {b(3)} death leads to {b(4)}"]]),
dict(match="Disrupted signaling pathways in pathological conditions:", parts=[
    [[1, 2], f"Disrupted signaling in disease:\n{b(1)}: excess release from neurons + impaired {b(2)} uptake → cell death"],
    [[3, 4, 5], f"Disrupted signaling in disease:\n{b(3)}: neuron injury → {b(4)} release → activation of glial {b(5)} receptors → inflammation"],
    [[6], f"Disrupted signaling in disease: a third pathway, involving astrocytes: {b(6)}"]]),
dict(match="AMPA receptors have four types of subunits", parts=[
    [[1], f"AMPA receptors: four subunit types (GluA1, A2, A3, A4) combine to form {b(1)}"],
    [[2, 4, 6], f"One AMPA subunit, {b(2)}, controls Ca2+ permeability:\nWithout it, the receptor {b(4)} be permeable to Ca2+\nWith it, the receptor {b(6)} be permeable to Ca2+"]]),
dict(match="Phosphorylation of AMPA receptors ((1) _____ subunit)", fix={4: 'LTP'}, parts=[
    [[1, 2], f"Phosphorylation of the AMPA receptor {b(1)} subunit → {b(2)} channel conductance"],
    [[1, 3, 4], f"Phosphorylation of the AMPA receptor {b(1)} subunit also causes:\n{b(3)} trafficking to the synapse\nSupport of {b(4)}"]]),
dict(match="Activation of the GABAA receptor results in", parts=[
    [[1, 2], f"GABA-A receptor activation opens the {b(1)} channel, and {b(2)} (enters or exits) the neuron"],
    [[3, 4], f"GABA-A receptor activation: the neuron {b(3)} (depolarizes or hyperpolarizes), which {b(4)} (activates or inhibits) it"]]),
dict(match="Muscarinic ACh receptors:", parts=[
    [[1, 2], f"Excitatory muscarinic ACh receptors: {b(1)}\nSignaling: {b(2)}"],
    [[3, 4], f"Inhibitory muscarinic ACh receptors: {b(3)}\nSignaling: {b(4)}"]]),
dict(match="(1) _____ mGluRs are typically (2) _____synaptic", fix={2: 'Presynaptic'}, parts=[
    [[1, 2, 3], f"{b(1)} mGluRs are typically {b(2)} and {b(3)} glutamate release"],
    [[1, 4, 5], f"{b(1)} mGluRs signal via {b(4)} ⊣ {b(5)} → ↓ cAMP"]]),
dict(match="(1) _____ mGluRs are mainly (2) _____synaptic", fix={2: 'Postsynaptic'}, parts=[
    [[1, 2, 3], f"{b(1)} mGluRs are mainly {b(2)} and {b(3)} excitatory synaptic responses"],
    [[1, 4, 5], f"{b(1)} mGluRs signal via {b(4)} → {b(5)} → ↑ IP3 & DAG"]]),
dict(match="Heteromeric dopamine receptors signal via", fix={1: 'Gαq'}, parts=[
    [[1, 2], f"Heteromeric dopamine receptors signal via {b(1)} → {b(2)} → …"],
    [[3, 4], f"Heteromeric dopamine receptor signaling ends: … → {b(3)} → {b(4)}"]]),
dict(match="Mechanism of GABAB receptors:", fix={6: 'IPSP'}, parts=[
    [[1, 2, 3], f"GABA-B receptor mechanism: {b(1)}, open {b(2)} channels, close {b(3)} channels"],
    [[4, 5, 6], f"GABA-B receptor result: {b(4)} moves {b(5)} of the cell, giving an {b(6)}"]]),
dict(match="(1) _____ signals via (2) _____ through G(3) _____", fix={3: 'Gq'}, parts=[
    [[1, 2], f"{b(2)} signals through {b(1)}"],
    [[1, 3, 4], f"{b(1)} signal through {b(3)} → {b(4)}"]]),
dict(match="CB(1) _____R → (2) _____ AC → (3) _____ Ca2+ influx ((4)", fix={1: "CB1R", 4: "Presynaptic", 6: "Postsynaptic"}, parts=[
    [[1, 4, 6], f"Which cannabinoid receptor works this way?\n{b(1)} → ↓ AC → ↓ Ca2+ influx ({b(4)}) and ↑ K+ efflux ({b(6)}) → ↓ NT release"],
    [[3, 5, 7], f"CB1R → ↓ AC → {b(3)} Ca2+ influx, {b(5)} K+ efflux → {b(7)} NT release"]]),
dict(match="CB(1) _____R → (2) _____ AC → (3) _____ Ca2+ influx → (4)", fix={1: "CB2R"}, parts=[
    [[1, 4, 5], f"Which cannabinoid receptor works this way?\n{b(1)} → ↓ AC → ↓ Ca2+ influx → {b(4)} proinflammatory signaling → {b(5)} effects"]]),
dict(match="Major cholinergic cell groups in the brain:", parts=[
    [[1, 2, 3], f"A major cholinergic cell group in the brain:\n{b(1)}, including the {b(2)}, which projects to the {b(3)}"],
    [[4, 5], f"Another major cholinergic cell group in the brain:\n{b(4)}, which projects to the {b(5)}"]]),
dict(match="Treatment of LEMS: (1) _____", parts=[
    [[1, 3, 4], f"Treatment of LEMS: {b(1)}\nWhy it works: {b(3)} → membrane {b(4)} → VGCCs are more likely to open"]],
    note="Blocking K+ channels → less K+ efflux → depolarization → VGCCs have more of a chance to open."),
dict(match="Glutamate role in (1) _____:", parts=[
    [[1, 2], f"Glutamate in {b(1)}: excessive glutamate signaling and Ca2+ influx through {b(2)} receptors"],
    [[1, 3, 4], f"In {b(1)}, glutamate excitotoxicity affects {b(3)}, leading to {b(4)}"]]),
dict(match="Brain Ischemia: Reduced cerebral blood flow", parts=[
    [[1, 2, 3], f"Brain ischemia: ↓ blood flow → ↓ oxidative phosphorylation → {b(1)} depletion → {b(2)} malfunction → membrane {b(3)}"],
    [[4, 5], f"Brain ischemia, next steps: VGCCs {b(4)} more → intracellular Ca2+ {b(5)} → ↑ glutamate release → excitotoxicity"]]),
dict(match="ALS physiology:\nHyperactivation of", parts=[
    [[1, 2], f"ALS physiology: hyperactivated {b(1)} release cytokines → inflammation and more {b(2)} release"],
    [[3, 4, 5], f"ALS physiology: {b(3)} dysfunction → more {b(4)} stays in the synaptic cleft longer → binds {b(5)} receptors → excitotoxicity and cell death"]]),
dict(match="Key points of HD:", parts=[
    [[1, 2, 3], f"Huntington disease:\nUpregulation of {b(1)}\nDownregulation of {b(2)} and {b(3)}"],
    [[4, 5, 6], f"Huntington disease:\nLoss of {b(4)}- and {b(5)}-containing neurons in the striatum\nLoss of GABA in the {b(6)}"]]),
dict(match="Schizophrenia is associated with\nNMDA receptor", fix={1: 'hypofunction'}, parts=[
    [[1, 2, 3], f"Schizophrenia: NMDA receptor {b(1)} → {b(2)} Ca2+ influx and {b(3)} synaptic plasticity"],
    [[1, 4, 5], f"Schizophrenia: NMDA receptor {b(1)} also → {b(4)} excitatory drive and {b(5)}"],
    [[6, 7], f"Schizophrenia: {b(6)} GABAergic transmission → {b(7)} inhibitory input"],
    [[8, 9], f"Schizophrenia: {b(8)} dopamine signaling → {b(9)} symptoms"]]),
dict(match="NE activates β-adrenergic receptors on excitatory neurons", parts=[
    [[1, 2], f"NE → β-adrenergic receptors on excitatory neurons → AC → ↑ cAMP → activates {b(1)} → phosphorylates {b(2)}"],
    [[3, 4], f"NE acting on β-adrenergic receptors ends with AMPA receptor {b(3)} → {b(4)}"]]),
dict(match="Opioid receptor signaling:", parts=[
    [[1, 2], f"Opioid receptor signaling: {b(1)} of AC → {b(2)} cAMP"],
    [[3, 4], f"Opioid receptor signaling: {b(3)} of K+ channels → {b(4)} K+ efflux"],
    [[5, 6], f"Opioid receptor signaling: {b(5)} of VGCCs → {b(6)} Ca2+ influx"]]),
dict(match="Ca2+ activates (1) _____ → converts L-arginine", fix={5: 'PKG'}, parts=[
    [[1, 2, 3], f"Ca2+ activates {b(1)}, which converts L-arginine to {b(2)}, which activates {b(3)}"],
    [[4, 5], f"Ca2+ / L-arginine signaling, last steps: ↑ {b(4)} → {b(5)} → increased NT release"]]),
# ---------------- Limbic system, dementia & delirium ----------------
dict(match="The hippocampus occupies the (1) _____ horn", parts=[
    [[1, 2], f"The hippocampus sits in the {b(1)} horn of the {b(2)} ventricle, submerged in CSF"],
    [[3, 4], f"The hippocampus is made of {b(3)}, which is thinner and less complex than {b(4)}"]]),
dict(match="Wernicke-Korsakoff Syndrome has two stages:", parts=[
    [[1, 2], f"Wernicke-Korsakoff syndrome, stage 1:\n{b(1)}: intense brain inflammation with the triad of {b(2)}"],
    [[3, 4, 5], f"Wernicke-Korsakoff syndrome, stage 2:\n{b(3)}: profound {b(4)} amnesia with {b(5)} (creating fictitious memories)"]]),
dict(match="How does the amygdala influence our sexual behavior?", parts=[
    [[1, 2], f"How the amygdala influences sexual behavior:\n{b(1)} releases {b(2)} → sex drive, orgasm, and blood flow to the organ"],
    [[3, 4], f"How the amygdala influences sexual behavior:\n{b(3)} releases {b(4)} → raises testosterone and sex drive"]]),
dict(match="How does the amygdala influence motivational", parts=[
    [[1, 2, 3], f"How the amygdala drives motivated behavior:\nIt connects with the {b(1)} and {b(2)}, which both communicate with the {b(3)}"],
    [[4, 5, 6], f"Motivation: the {b(4)} sends dopamine to the {b(5)} (the {b(6)} pathway)"],
    [[4, 7, 8], f"Motivation: the {b(4)} also sends dopamine to {b(7)} (the {b(8)} pathway)"]]),
dict(match="The strongest risk factor for (1) _____ is the presence of the (2)", parts=[
    [[1, 2], f"The strongest risk factor for {b(1)} is the {b(2)}"],
    [[1, 3, 4], f"{b(1)} risk with its strongest risk factor:\nHeterozygotes: {b(3)} greater lifetime risk\nHomozygotes: more than {b(4)} times the risk"]]),
dict(match="Treatment for Alzheimer's:", parts=[
    [[1, 2, 3], f"Alzheimer's treatment to reduce plaque formation:\n{b(1)}-lowering drugs / anti-{b(2)} immunotherapy\nSpecific drugs: {b(3)}"],
    [[4, 6], f"Alzheimer's symptomatic treatment — which drug(s)?\nNMDA glutamate receptor antagonist: {b(4)}\nCholinesterase inhibitors: {b(6)}"],
    [[8, 10], f"Alzheimer's comorbidities — which drug?\nInsomnia: {b(8)}\nAgitation: {b(10)}"]]),
dict(match="Cerebral amyloid angiopathy: Accumulation of", parts=[
    [[1, 2], f"Cerebral amyloid angiopathy: {b(1)} builds up in the tunica {b(2)} of leptomeningeal and cortical vessels"],
    [[3, 4], f"Cerebral amyloid angiopathy: fragile vessels → {b(3)} or {b(4)} hemorrhages → headache, focal neurologic symptoms, seizures, changes in consciousness"]]),
dict(match="Two forms of multiple system atrophy:", parts=[
    [[1, 2], f"Multiple system atrophy with mainly parkinsonian features: {b(1)}, from {b(2)} degeneration"],
    [[4, 5], f"Multiple system atrophy with mainly cerebellar symptoms: {b(4)}, from {b(5)} atrophy"]]),
dict(match="MRI in Wilson's disease shows hyperintensities", parts=[
    [[1, 2], f"Wilson's disease:\nMRI hyperintensities in the {b(1)}\nSerum ceruloplasmin: {b(2)}"],
    [[3, 4], f"Wilson's disease tests:\nSerum copper: {b(3)}\nUrinary copper: {b(4)}"]]),
# ---------------- Neuro exam, coma & seizures ----------------
dict(match="Example of a seizure description in sequence:", parts=[
    [[1, 2], f"A seizure described in order:\nRising epigastric sensation → {b(1)}\nLip smacking and fumbling → {b(2)}"],
    [[3, 4], f"Seizure: rising epigastric sensation, then lip smacking, then impaired response and recall → {b(3)}\nThe whole event is a {b(4)} seizure"]]),
dict(match="Older wording: current wording", parts=[
    [[1, 2, 3], f"Old seizure term → current term:\nPartial seizure → {b(1)}\nSimple partial (focal aware) → {b(2)}\nComplex partial (focal impaired awareness) → {b(3)}"],
    [[4, 5], f"Old seizure term → current term:\nSecondary generalization → {b(4)}\nBenign rolandic epilepsy → {b(5)}"]]),
dict(match="Etiology is considered at every level:", parts=[
    [[1, 2, 3], f"Epilepsy etiology categories:\n{b(1)}: cortical malformation, remote stroke, tumor, GSW\n{b(2)}: a pathogenic variant or established genetic contribution\n{b(3)}: epilepsy after a CNS infection (e.g., meningitis → cystic encephalomalacia)"],
    [[4, 5, 6], f"Epilepsy etiology categories:\n{b(4)}: e.g., Niemann-Pick disease type C\n{b(5)}: e.g., anti-NMDA receptor encephalitis\n{b(6)}: very common in children"]]),
dict(match="(1) _____ seizure:\nAge 6 months - 5 years\nAlways associated with a fever\n(2) _____ (Generalized or Focal) and (3) _____ (shorter or longer) than 15 minutes\n(4) _____ (#) seizure in 24 hours\nWorkup: nothing!", parts=[
    [[1, 2], f"Febrile seizure (age 6 months-5 years, always with fever) that needs no workup:\n{b(1)} seizure\nType: {b(2)} (generalized or focal)"],
    [[1, 3, 4], f"{b(1)} seizure:\nLasts {b(3)} (shorter or longer) than 15 minutes\n{b(4)} (#) seizure in 24 hours"]]),
dict(match="(1) _____ seizure:\nAge 6 months - 5 years\nAlways associated with a fever\n(2) _____ (Generalized or Focal) and (3) _____ (shorter or longer) than 15 minutes\n(4) _____ (#) seizure in 24 hours\nWorkup required", parts=[
    [[1, 2], f"Febrile seizure (age 6 months-5 years, always with fever) that requires workup:\n{b(1)} seizure\nType: {b(2)} (generalized or focal)"],
    [[1, 3, 4], f"{b(1)} seizure:\nLasts {b(3)} (shorter or longer) than 15 minutes\n{b(4)} (#) seizure in 24 hours"]]),
# ---------------- Nerves, tumors & neurosurgery ----------------
dict(match="(1) _____ neuropathy:\nPain at the (2) _____ or distally", parts=[
    [[1, 2, 3], f"{b(1)} neuropathy:\nPain at the {b(2)} or distally along the nerve\nTinel's at the {b(3)} evokes paresthesias"],
    [[1, 4, 5], f"{b(1)} neuropathy:\nSensory loss in the medial hand ({b(4)})\nWartenberg sign: 5th digit more {b(5)} than normal"],
    [[1, 6, 7], f"{b(1)} neuropathy — Froment sign:\nThe patient cannot hold a piece of paper between the {b(6)} and {b(7)} fingers"]],
    note="Ulnar neuropathy weakness includes the 1st dorsal interosseus."),
dict(match="(1) _____ neuropathy:\nWeakness\nFoot drop:", parts=[
    [[1, 2, 3], f"{b(1)} neuropathy:\nFoot drop: weak {b(2)}\nWeak toe {b(3)}"],
    [[1, 4, 5], f"{b(1)} neuropathy:\n{b(4)} gait\nSensory loss over the {b(5)} leg"],
    [[1, 6, 7], f"{b(1)} neuropathy:\nSensory loss over the {b(6)} of the foot\nPain and Tinel's sign over the {b(7)}"]]),
dict(match="(1) _____:\nPain around the (2) _____ and (3) _____ of foot", parts=[
    [[1, 2, 3], f"{b(1)}: burning pain around the {b(2)} and {b(3)} of the foot, with paresthesias and sensory loss of the sole"],
    [[1, 4], f"{b(1)} may occur with {b(4)}"]],
    note="Its Tinel sign is over the tarsal tunnel."),
dict(match="Upper plexus lesions:", parts=[
    [[1, 2, 3], f"Upper plexus lesion: the arm is {b(1)}, {b(2)} at the elbow, and {b(3)} rotated"],
    [[4], f"Upper plexus lesion: sensory loss over the {b(4)} (specific muscle) and arm"]]),
dict(match="(1) _____:\nSudden onset pain caused by", parts=[
    [[1, 2], f"{b(1)}: sudden pain caused by {b(2)}; usually in contact sports"],
    [[1, 3, 4], f"{b(1)}: burning dysesthesia distributed {b(3)} > {b(4)}"]]),
dict(match="Neonatal Brachial Plexopathy presents with:", parts=[
    [[1, 2], f"Neonatal brachial plexopathy with arm adduction, internal rotation, forearm pronation and extension:\n{b(1)}, involving the {b(2)} nerve"],
    [[4, 5], f"Neonatal brachial plexopathy with hand paralysis:\n{b(4)}, involving the {b(5)} nerve"]]),
dict(match="In a (1) _____, the eyes go (2) _____ the lesion.", parts=[
    [[2, 4], f"Where do the eyes look?\nIn a seizure: {b(2)} the lesion\nIn a stroke: {b(4)} the lesion"]]),
dict(match="Flow of CSF:", parts=[
    [[1, 2, 3], f"Flow of CSF (steps 1-3): {b(1)} → {b(2)} → {b(3)} → …"],
    [[4, 5], f"Flow of CSF (steps 4-5): … → {b(4)} → {b(5)} → …"],
    [[6, 7], f"Flow of CSF (steps 6-7): … → {b(6)} → {b(7)}"]]),
dict(match="(1) _____:\nPain or paresthesia along a dermatonal distribution", parts=[
    [[1], f"{b(1)}: pain or paresthesia in a dermatomal distribution, with weakness in a myotomal pattern"],
    [[3, 5], f"Reflex changes help find the level of a nerve root lesion:\nAreflexic/hyporeflexic {b(3)} the level\nHyperreflexic {b(5)} the level"]]),
# ---------------- Visual system & neuro-ophthalmology ----------------
dict(match="Cells and layers of the retina:", fix={1: "Photoreceptors", 4: "Ganglion cells", 5: "Interneurons", 7: "Muller cells"}, parts=[
    [[1, 2], f"Retina:\n{b(1)} include rods (night, no color, low light, poor spatial resolution) and {b(2)} (day, concentrated in the fovea, color, high spatial resolution)"],
    [[3, 4], f"Retina cell layers:\n{b(3)}\n{b(4)}: each has a receptive field; smaller ones near the fovea allow finer visual discrimination"],
    [[5, 6, 7], f"Retina:\n{b(5)}: horizontal cells and {b(6)} cells\n{b(7)}: support function"]]),
dict(match="The (1) _____ contains (2) _____ (ipsilateral or contralateral) eye", parts=[
    [[1, 3, 5], f"The {b(1)} carries, to the LGN:\nIpsilateral eye {b(3)} (nasal or temporal) retinal fibers\nContralateral eye {b(5)} (nasal or temporal) retinal fibers"]]),
dict(match="(1) _____:\nLies on either side of the (2) _____ sulcus", fix={3: 'ipsilateral'}, parts=[
    [[1, 2], f"{b(1)}: lies on either side of the {b(2)} sulcus"],
    [[1, 3, 4], f"{b(1)} receives input from the {b(3)} {b(4)}"],
    [[1, 5], f"In the {b(1)}, {b(5)} organization persists"]]),
dict(match="Retinotopic organization:\nMost (1) _____ part", parts=[
    [[1, 3], f"Retinotopic organization of the visual cortex:\nCentral vision → the most {b(1)} part\nPeripheral vision → the most {b(3)} part"]]),
dict(match="The Pupillary light reflex:", parts=[
    [[1, 2, 3], f"Pupillary light reflex, a {b(1)} (sympathetic or parasympathetic) reflex:\nLight → retina → some RGC axons travel via the brachium of the superior colliculus to the dorsal midbrain\nThey synapse on the {b(2)}, which sends axons to both {b(3)}"],
    [[4, 5], f"Pupillary light reflex, efferent limb: preganglionic {b(4)} fibers travel in CN 3 to the {b(5)} in the orbit"],
    [[6, 7], f"Pupillary light reflex, last step: postganglionic {b(6)} fibers travel to the {b(7)}"]]),
dict(match="(1) _____: ipsilateral (2) _____, (3) _____, and (4) _____", parts=[
    [[1, 2], f"{b(1)} causes ipsilateral {b(2)} (one of its three signs)"],
    [[1, 3, 4], f"{b(1)} also causes ipsilateral {b(3)} and {b(4)}"]]),
dict(match="How to determine which pupil is abnormal in anisocoria:", parts=[
    [[2, 3], f"Anisocoria, difference greater in the dark: the {b(2)} pupil is abnormal (it should {b(3)}, but can't)"],
    [[5, 6], f"Anisocoria, difference greater in the light: the {b(5)} pupil is abnormal (it should {b(6)}, but can't)"]]),
dict(match="Dysfunction in the (1) _____ stream:", parts=[
    [[1, 2], f"Dysfunction in the {b(1)} stream can cause {b(2)} (with optic ataxia and ocular apraxia)"],
    [[1, 3, 4], f"{b(1)} stream dysfunction:\n{b(3)}: inability to perceive parts of a visual scene as a whole\n{b(4)}: R-L confusion, agraphia, acalculia, finger agnosia"]]),
# ---------------- Hypothalamus, headaches & neuroimmunology ----------------
dict(match="(1) _____: continued secretion of vasopressin", parts=[
    [[1], f"{b(1)}: vasopressin keeps being secreted despite normal or increased plasma volume → water retention, urinary sodium loss, hyponatremia"],
    [[1, 2, 4], f"{b(1)} labs:\nSerum osmolality: {b(2)}\nUrine osmolality: {b(4)}"]]),
dict(match="(1) _____: (2) _____ release of ADH, resulting in", parts=[
    [[1, 2], f"{b(1)}: {b(2)} release of ADH"],
    [[1, 3, 5], f"{b(1)} causes {b(3)} (excessive urination) and {b(5)} (excessive thirst)"],
    [[1, 4], f"{b(1)} also causes {b(4)} (waking at night to urinate)"]]),
dict(match="In females:\n(1) _____ acts on the (2) _____", parts=[
    [[1, 2], f"In females: {b(1)} acts on the {b(2)} to start androstenedione production, which converts to estradiol and causes ovulation"],
    [[3, 4], f"In females: {b(3)} acts on the {b(4)} to start follicular development (ovulation by the mature Graafian follicle)"]]),
dict(match="(1) _____: the sella appears empty", parts=[
    [[1, 2], f"{b(1)}: the sella looks empty because it is filled with {b(2)}, which flattens the pituitary against the sella wall"],
    [[1, 4, 5], f"Typical {b(1)} patient: female, {b(4)}, and {b(5)}"]],
    note="May have idiopathic intracranial hypertension or spinal fluid rhinorrhea."),
dict(match='Headache Red Flags: "SNOOP"', fix={1: "Systemic symptoms", 2: "Secondary risk factors", 3: "Neurologic symptoms or abnormal signs", 4: "Onset", 5: "Older patient", 6: "Previous headache", 7: "Positional component", 8: "Provocative factors"}, parts=[
    [[1, 2, 3], f"Headache red flags (SNOOP):\nS — fever, weight loss: {b(1)}\nS — cancer, HIV, immunocompromised: {b(2)}\nN: {b(3)}"],
    [[4, 5], f"Headache red flags (SNOOP):\nO — new-onset, chronic headache, thunderclap: {b(4)}\nO — new headaches after age 50: {b(5)}"],
    [[6, 7, 8], f"Headache red flags (SNOOP):\nP — big change in headache frequency or features: {b(6)}\nP — worse when upright: {b(7)}\nP — brought on by coughing or straining: {b(8)}"]]),
dict(match="Classic signs of (1) _____: (2) _____, (3) _____, & (4)", parts=[
    [[1, 4], f"Classic signs of {b(1)}: {b(4)}, plus two others"],
    [[1, 2, 3], f"Classic signs of {b(1)} also include {b(2)} and {b(3)}"]]),
dict(match="(1) _____ sensitization: prolonged activation", parts=[
    [[1, 2, 3], f"{b(1)} sensitization: prolonged activation of the {b(2)} and {b(3)}"],
    [[1, 4], f"{b(1)} sensitization causes {b(4)}"]]),
dict(match="(1) _____:\nMonophasic demyelinating disease of the CNS", parts=[
    [[1, 2, 3], f"{b(1)}: monophasic demyelinating CNS disease, typically in children 1-2 weeks after a viral or bacterial infection (rarely vaccines); sleepy, confused, multifocal deficits\nMRI: {b(2)} {b(3)} matter lesions"],
    [[1, 4, 5], f"{b(1)}:\nMRI: {b(4)} matter may also be involved (thalamus and basal ganglia)\nCSF: {b(5)}"],
    [[1, 6], f"{b(1)} treatment: {b(6)} first line, then IVIG or PLEX"]]),
dict(match="(1) _____:\nAutoimmune demyelinating syndrome to", parts=[
    [[1, 2], f"{b(1)}: autoimmune demyelinating syndrome against {b(2)}; tends to present like ADEM and optic neuritis"],
    [[1, 3, 4], f"{b(1)} prefers the {b(3)} spinal cord, such as the {b(4)}"],
    [[1, 5, 6], f"{b(1)} may present with {b(5)} (headache and neck stiffness)\nDiagnosis: clinical presentation plus {b(6)}"],
    [[1, 7], f"{b(1)} treatment: {b(7)} first line (then PLEX, immunosuppression, IVIG)"]]),
dict(match="Clinical pearls of (1) _____:", parts=[
    [[1, 2], f"Clinical pearl of {b(1)}:\n{b(2)}: brief electric-shock sensation down the spine and limbs on neck flexion"],
    [[1, 3, 4], f"Clinical pearls of {b(1)}:\n{b(3)}: symptoms worse with heat\n{b(4)}: sudden brief neurologic symptoms (seconds to minutes) from focal demyelination/misfiring, often recurring through the day"]]),
dict(match="Types of MS:", parts=[
    [[1, 2, 3], f"Types of MS:\n{b(1)}: MRI looks like MS but no clinical attacks\n{b(2)}: one clinical attack\n{b(3)}: the most common type"],
    [[4, 5], f"Types of MS:\n{b(4)}: develops from the most common type if untreated\n{b(5)}: steady worsening from the start, without early relapses or clear remissions"]]),
dict(match="(1) _____:\nRelapsing, aggressive disease that needs aggressive management", parts=[
    [[1, 2], f"{b(1)}: relapsing, aggressive disease that needs aggressive management\nDiagnosis: {b(2)} seropositivity plus one core feature"],
    [[1, 3, 6], f"{b(1)} core features include:\n{b(3)} (blurry vision, painful eye movements)\n{b(6)} (intractable hiccups)"],
    [[1, 4, 5], f"{b(1)} core feature: longitudinally extensive {b(4)} (more than {b(5)} vertebral segments)"]],
    note="Other core features: brainstem, diencephalic or cerebral syndromes.\nTreatment: acute = high-dose steroids for 5-7 days, plus PLEX at the same time if severe; long term = immune modulation."),
dict(match="(1) _____:\nPost (2) _____\n(3) _____ sign", parts=[
    [[1, 2, 3], f"{b(1)}: follows {b(2)} infection; {b(3)} sign"],
    [[1, 4, 5], f"{b(1)}: the major risk is {b(4)}; treat with {b(5)} for at least 5 years"]]),
dict(match="(1) _____:\nPeripheral demyelinating disease", parts=[
    [[1, 2], f"{b(1)}: peripheral demyelinating disease, often post-infectious, with rapidly progressive {b(2)} symmetric paralysis and areflexia"],
    [[1, 3, 4], f"{b(1)} CSF: {b(3)} protein ({b(4)})"],
    [[1, 5], f"{b(1)} treatment: {b(5)}"]]),
dict(match="(1) _____:\n(2) _____synaptic (3) _____ or (4) _____ antibody", fix={2: 'Postsynaptic', 5: 'thymoma', 8: 'thymectomy', 10: 'immunosuppression'}, parts=[
    [[1, 3, 4], f"{b(1)}: antibodies against {b(3)} or {b(4)} at the NMJ"],
    [[1, 2, 5], f"{b(1)}: the antibody target is {b(2)}; often associated with {b(5)}"],
    [[1, 6, 7], f"{b(1)}: painless, fluctuating, fatigable weakness that {b(6)} with activity; reflexes are {b(7)}"],
    [[1, 8, 10], f"{b(1)} treatment: {b(8)}, AChE inhibitors, and {b(10)}"]],
    note="Diagnosis: antibody testing in blood."),
dict(match="(1) _____:\n(2) _____synaptic (3) _____ at the NMJ\nParaneoplastic", fix={2: 'Presynaptic'}, parts=[
    [[1, 2, 3], f"{b(1)}: {b(2)} antibodies against the {b(3)} at the NMJ; paraneoplastic"],
    [[1, 4, 5], f"{b(1)}: proximal limb weakness and autonomic symptoms; strength {b(4)} with activity; reflexes are {b(5)}"]],
    note="Diagnosis: antibody testing. Treatment: treat the underlying malignancy, immunosuppression."),
dict(match="Inflammatory muscle disease:\nAll are", parts=[
    [[1, 2], f"Inflammatory muscle diseases are all {b(1)}, and mostly affect the {b(2)} muscles"],
    [[3, 4], f"The inflammatory muscle disease that mainly affects {b(4)} muscles instead: {b(3)}"],
    [[5], f"In every inflammatory muscle disease subtype, the {b(5)} muscles are spared"]],
    note="Facial muscles are commonly affected in IBM. Muscle atrophy is usually late, except in IBM."),
]

TXT.update({
"Part 1 of 2:\n1. α-1 Adrenergic receptors activate G⟦_____⟧ → ⟦_____⟧ → ⟦_____⟧ → _____ → _____ effect\n2. α-2 Adrenergic receptors activate G⟦_____⟧ → ⟦_____⟧ → ⟦_____⟧ → _____ → _____ effect\n3. β Adrenergic receptors activate G⟦_____⟧ → ⟦_____⟧ → ⟦_____⟧ → _____ → _____ effect":
    "Part 1 of 2:\nAdrenergic receptor signaling: pick G protein · next step · second messenger\n1. α-1\n2. α-2\n3. β",
"Part 2 of 2:\n1. α-1 Adrenergic receptors activate G_____ → _____ → _____ → ⟦_____⟧ → ⟦_____⟧ effect\n2. α-2 Adrenergic receptors activate G_____ → _____ → _____ → ⟦_____⟧ → ⟦_____⟧ effect\n3. β Adrenergic receptors activate G_____ → _____ → _____ → ⟦_____⟧ → ⟦_____⟧ effect":
    "Part 2 of 2:\nAdrenergic receptor signaling: pick the last step · overall effect\n1. α-1\n2. α-2\n3. β",
})

# Phase 2: odd single questions
TXT['Side of the deficit after a spinal cord lesion:\nVibration and proprioception: ⟦(1) _____⟧lateral\nPain and temperature: ⟦(3) _____⟧lateral\nMotor: ⟦(5) _____⟧lateral'] = dict(
  text='Spinal cord lesion — is each deficit on the same side (ipsi) or opposite side (contra) of the lesion?\nVibration and proprioception: ⟦(1) _____⟧\nPain and temperature: ⟦(3) _____⟧\nMotor: ⟦(5) _____⟧',
  ans='1. Ipsilateral\n3. Contralateral\n5. Ipsilateral',
  wrong=['1. Ipsilateral\n3. Contralateral\n5. Contralateral','1. Contralateral\n3. Contralateral\n5. Ipsilateral','1. Ipsilateral\n3. Ipsilateral\n5. Ipsilateral'])

# Number answers: sensible numeric distractors; merge the two narcolepsy questions
TXT['Acute management of Hemorrhagic strokes is focused on blood pressure control\nTarget approx _____ systolic'] = dict(
  text='Acute management of hemorrhagic stroke focuses on blood pressure control\nTarget: approx _____ systolic', ans='140', wrong=['120', '160', '180'])
TXT['The POINT trial showed that bleeding risk started to increase after _____ days, and outweighed the stroke prevention benefit at that point\nTHUS, most regimens are now DAPT for _____ days, then asprin alone'] = dict(
  text='The POINT trial: bleeding risk started to rise after _____ days and then outweighed the stroke prevention benefit\nSo most regimens now give DAPT for that many days, then aspirin alone', ans='21', wrong=['7', '14', '30'])
TXT['C_____ is the most frequently affected nerve root, accounding for approx. 70% of patients with cervical radiculopathy'] = dict(
  text='The most frequently affected nerve root in cervical radiculopathy (approx. 70% of patients): _____', ans='C7', wrong=['C5', 'C6', 'C8'])
TXT['_____% of patients with cancer will develop brain metastases'] = dict(
  text='_____% of patients with cancer will develop brain metastases', ans='20', wrong=['5', '40', '60'])
TXT['Type _____ Narcolepsy is associated with cataplexy (sudden loss of muscle tone triggered by strong emotions)'] = dict(
  text='Narcolepsy types:\n1. Excessive daytime sleepiness WITH cataplexy (sudden loss of muscle tone triggered by strong emotions)\n2. Excessive daytime sleepiness WITHOUT cataplexy\nName each type',
  ans='1. Type 1\n2. Type 2', wrong=['1. Type 2\n2. Type 1', '1. Type 1\n2. Type 1', '1. Type 2\n2. Type 2'])
TXT['Type _____ Narcolepsy is associated with excessive daytime sleepiness but not cataplexy'] = None

# Smooth combined questions brought in from the earlier unit sets (on request; may exceed 3 rows)
IMPORT = [("u01_strokes.py", "Hemispheres, blood supply & strokes", [
  "Aphasias: for each, pick fluency, comprehension and repetition.",
  "Which aphasia goes with each finding? The number after each is how many findings it has.",
  "Aphasia locations: match each.",
  "Dominant or non-dominant hemisphere?",
  "Hearing loss from the cortex: match each.",
  "Reading and writing: match each to its lesion.",
  "Cortical syndromes: for each, pick its description and the area damaged.",
  "Visual cortex syndromes: match each to its lesion.",
  "Frontal lobe lesions: match each."])]
IMPNOTE = {
  "Aphasia locations: match each.": "Your Left ACA card: a stroke with transcortical aphasia points to the ACA (watershed at the ACA-MCA border).",
  "Visual cortex syndromes: match each to its lesion.": "Balint syndrome triad: simultanagnosia (can't perceive parts of a scene as a whole), optic ataxia (dysmetria with visual cues), ocular apraxia (trouble voluntarily directing the eyes to a target).",
  "Reading and writing: match each to its lesion.": "Gerstmann syndrome: agraphia, acalculia, right-left disorientation, finger agnosia. Each can occur alone from different lesions, but several together point to the dominant inferior parietal lobule.",
  "Hearing loss from the cortex: match each.": "Pure word deafness is also called verbal auditory agnosia.",
}
DROP = [   # final questions now covered by the imported ones
  "Rule (transcortical): a stroke with transcortical aphasia points to the _____",
  "(1) _____ aphasia is associated with:\nFrustration",
  "(1) _____ aphasia is associated with:\n(2) _____lateral visual field cut",
  "Conduction aphasia typically occurs with lesions that disrupt the _____",
  "(1) _____ aphasia: (2) _____ with preserved repetition\n(3) _____ infarcts",
  "1. _____: _____ with preserved repetition; Subcortical lesions",
  "1. Alexia is due to lesions of _____",
  "(1) _____ presents with (2) _____",
  "(1) _____ occurs with (2) _____ lesion(s) to the (3) _____\nPts are aware of sounds",
  "Pts with (1) _____ lesion(s) to the (2) _____ may have (3) _____",
  "Apraxia is due to disconnect b/w",
  "Aphemia is due to lesions in the _____",
  "Hemineglect is present with lesions in the _____",
  "(1) _____:\nLesions to (2) _____\nComplete vision loss",
  "Part 1 of 2:\n⟦(1) _____⟧ is caused by lesions of the ⟦(2) _____⟧\nOne feature of its classic triad",
  "Part 2 of 2:\nThe classic triad of ⟦(1) _____⟧ also includes",
  "Prosopangnosia occurs with lesions to the _____",
  "_____: unable to name, point to, or match colors presented visually",
  "Achromatopsia occurs with lesions to the _____",
  "Forms of frontal lobe dysfunction:",
]
T_FR = "Frontal lobe lesions: where is each lesion?"
NUMQ = [T_FR]   # rows stay in numbered order (on request)
IMPREP = {"Frontal lobe lesions: match each.": dict(text=T_FR, rows=[
  ("1. Emotional change", "Medial prefrontal"), ("2. Low motivation", "Medial prefrontal"),
  ("3. Disinhibited, impulsive", "Orbitofrontal"), ("4. Poor judgment and insight", "Orbitofrontal"),
  ("5. Poor executive function", "Dorsolateral prefrontal"), ("6. Perseveration", "Dorsolateral prefrontal"), ("7. Poor working memory", "Dorsolateral prefrontal")])}

# Smooth numbered dropdown questions replacing multi-Part cards (on request; may exceed 3 rows)
NEWM = [
  dict(sec='Hemispheres, blood supply & strokes', text='Stroke in the US (2022): pick each number', rows=[('1. Share of cardiovascular disease deaths due to stroke', '17.5%'), ('2. People who have a stroke every year', 'About 800,000'), ('3. Of those, people having their first stroke', 'About 600,000'), ('4. Of those, people who have had a stroke before', 'About 100,000')], note='', decoys=['About 200,000', 'About 1.9 million', '8%'], drop=['Part 1 of 2:\nStroke in the US (2022):\n⟦(1) _____⟧% of cardiovascular disease deaths were due to stroke\nEvery year, about ⟦(2) _____⟧ people have a stroke', 'Part 2 of 2:\nOf the people who have a stroke in the US each year:\nAbout ⟦(3) _____⟧ are having their first stroke\nAbout ⟦(4) _____⟧ have had a stroke before']),
  dict(sec='Hemispheres, blood supply & strokes', text='Absolute contraindications to tPA/TNK: complete each', rows=[('1. CT head showing', 'Hemorrhage'), ('2. Blood pressure above', '185/110'), ('3. Platelets below', '100 (thousand)'), ('4. Heparin with elevated PTT, warfarin with elevated INR, or a DOAC within the last 48 hours', 'Anticoagulation')], note='Also absolute contraindications: evidence of brain metastasis, and a history of lobar hemorrhage.', decoys=['140/90', '150 (thousand)', 'Antiplatelet use'], drop=['Part 1 of 2:\nAbsolute contraindications to tPA/TNK:\nCT head showing ⟦(1) _____⟧\nBlood pressure > ⟦(2) _____⟧', 'Part 2 of 2:\nMore absolute contraindications to tPA/TNK:\nPlatelets < ⟦(3) _____⟧\nUse of ⟦(4) _____⟧ (heparin with elevated PTT, warfarin with elevated INR, or a DOAC within the last 48 hours)']),
  dict(sec='Brain environs & imaging', text='CT units: pick each value', rows=[('1. Air', '-1000'), ('2. Fat', '-100'), ('3. Water', '0'), ('4. Soft tissue', '20-100'), ('5. Blood', '60-90'), ('6. Bone', '400-1000')], note='', decoys=[], drop=['Part 1 of 2:\nCT units:\nAir: ⟦(1) _____⟧\nFat: ⟦(2) _____⟧\nWater: ⟦(3) _____⟧', 'Part 2 of 2:\nCT units:\nSoft tissue: ⟦(4) _____⟧\nBlood: ⟦(5) _____⟧\nBone: ⟦(6) _____⟧']),
  dict(sec='Brainstem & cranial nerves', text="Rule of 4's (brainstem localization): complete each", rows=[('1. The 4 midline structures that start with M', 'Motor pathway, Medial lemniscus, MLF, Motor nuclei 3, 4, 6, & 12'), ('2. The 4 side structures that start with S', 'Spinocerebellar pathway, Spinothalamic pathway, sensory nucleus of the 5th nerve, sympathetic pathway'), ('3. The 4 cranial nerves in the medulla', 'CN 9-12'), ('4. The 4 cranial nerves in the pons', 'CN 5-8'), ('5. The 4 cranial nerves above the pons', 'CN 1-4')], note="The rule of 4's is the easiest way to localize brainstem lesions from a presentation.", decoys=[], drop=["Part 1 of 3:\nRule of 4's (brainstem localization):\nThe 4 midline structures that start with M: ⟦(1) _____⟧", "Part 2 of 3:\nRule of 4's (brainstem localization):\nThe 4 side structures that start with S: ⟦(2) _____⟧", "Part 3 of 3:\nRule of 4's: which cranial nerves are where?\n4 in the medulla: ⟦(3) _____⟧\n4 in the pons: ⟦(4) _____⟧\n4 above the pons: ⟦(5) _____⟧"]),
  dict(sec='Spinal cord & roots', text='Spinal cord gray and white matter: pick each', rows=[('1. The cord is thicker where it has more of this matter', 'Gray'), ('2. This matter is thickest at the cervical levels', 'White'), ('3. The sacral cord is mostly this matter', 'Gray'), ('4. Where the cervical enlargement is', 'C5-T1'), ('5. Where the lumbosacral enlargement is', 'L3-S2')], note='The cord is thicker at the cervical and lumbosacral levels (the two enlargements).', decoys=['T1-T12', 'C1-C4'], drop=['Part 1 of 5:\nThe spinal cord is thicker where it has more ⟦(1) _____⟧ matter: at the ⟦(2) _____⟧ levels', 'Part 2 of 5:\nThe upper spinal cord enlargement:\nThe ⟦(3) _____⟧ enlargement, at ⟦(4) _____⟧', 'Part 3 of 5:\nThe lower spinal cord enlargement:\nThe ⟦(5) _____⟧ enlargement, at ⟦(6) _____⟧', 'Part 4 of 5:\n⟦(7) _____⟧ matter is thickest at the ⟦(8) _____⟧ levels', 'Part 5 of 5:\nThe ⟦(9) _____⟧ cord is mostly ⟦(10) _____⟧ matter']),
  dict(sec='Spinal cord & roots', text='Conus medullaris or cauda equina syndrome?', rows=[('1. Symmetric motor strength', 'Conus medullaris'), ('2. Saddle numbness, asymmetric and unilateral', 'Cauda equina'), ('3. Early urinary and fecal incontinence', 'Conus medullaris'), ('4. Gradual, unilateral onset', 'Cauda equina'), ('5. More severe radicular pain', 'Cauda equina'), ('6. Only the ankle jerks affected', 'Conus medullaris'), ('7. Frequent impotence', 'Conus medullaris')], note='', decoys=[], drop=['Part 1 of 2:\nFor each syndrome, pick its name · presentation · radicular pain:\n1. Symmetric motor strength; perianal numbness (symmetric, bilateral); early urinary and fecal incontinence\n2. Asymmetric areflexic paraplegia, atrophy more common; saddle numbness (asymmetric, unilateral); incontinence tends to come late', 'Part 2 of 2:\nFor each syndrome, pick reflexes affected · impotence:\n1. Symmetric motor strength; perianal numbness (symmetric, bilateral); early urinary and fecal incontinence\n2. Asymmetric areflexic paraplegia, atrophy more common; saddle numbness (asymmetric, unilateral); incontinence tends to come late']),
  dict(sec='Spinal cord & roots', text='Conus medullaris or cauda equina syndrome? (more findings)', rows=[('1. Asymmetric areflexic paraplegia; atrophy more common', 'Cauda equina'), ('2. Perianal numbness, symmetric and bilateral', 'Conus medullaris'), ('3. Incontinence tends to come late', 'Cauda equina'), ('4. Sudden, bilateral onset', 'Conus medullaris'), ('5. Less severe radicular pain', 'Conus medullaris'), ('6. Both knee and ankle jerks affected', 'Cauda equina'), ('7. Less frequent impotence', 'Cauda equina')], note='', decoys=[], drop=[]),
  dict(sec='Spinal cord & roots', text='L5 or S1 radiculopathy?', rows=[('1. Pain radiates down the lateral leg into the foot', 'L5'), ('2. Weak plantar flexion', 'S1'), ('3. Sensory loss between the 1st and 2nd toes', 'L5'), ('4. The ankle reflex is lost', 'S1'), ('5. Weak foot dorsiflexion and toe extension', 'L5'), ('6. Pain radiates down the posterior leg into the foot', 'S1'), ('7. Reduced sensation on the posterior leg and lateral foot', 'S1'), ('8. Reflexes are normal', 'L5')], note='', decoys=[], drop=['Part 1 of 2:\n⟦(1) _____⟧ radiculopathy: pain radiates down the ⟦(2) _____⟧', 'Part 2 of 2:\n⟦(1) _____⟧ radiculopathy:\nSensory loss ⟦(3) _____⟧\nWeak ⟦(4) _____⟧\nReflexes are normal', 'Part 1 of 2:\n⟦(1) _____⟧ radiculopathy: pain radiates down the ⟦(2) _____⟧, with weak ⟦(3) _____⟧', 'Part 2 of 2:\n⟦(1) _____⟧ radiculopathy:\nReduced sensation on the ⟦(4) _____⟧\nThe ⟦(5) _____⟧ reflex is lost']),
  dict(sec='Cerebellum & tremor', text='Types of action tremor: name each', rows=[('1. When both arms are held up parallel to the floor', 'Postural'), ('2. During voluntary movement (simple or task-specific)', 'Kinetic'), ('3. When moving a body part to and from a target', 'Intention'), ('4. During sustained muscle contraction without movement', 'Isometric')], note='', decoys=['Resting'], drop=['Part 1 of 2:\nTypes of action tremor:\n⟦(1) _____⟧ tremor: when both arms are held up parallel to the floor\n⟦(2) _____⟧ tremor: during voluntary movement (simple or task-specific)', 'Part 2 of 2:\nTypes of action tremor:\n⟦(3) _____⟧ tremor: when moving a body part to and from a target\n⟦(4) _____⟧ tremor: during sustained muscle contraction without movement']),
  dict(sec='Basal ganglia & movement disorders', text='The three major motor systems: which system is each?', rows=[('1. Function: force and execution', 'Motor cortex/corticospinal tract'), ('2. Function: selection/scaling of movement', 'Basal ganglia'), ('3. Function: coordination, timing, error correction', 'Cerebellum'), ('4. Deficit: weakness/spasticity', 'Motor cortex/corticospinal tract'), ('5. Deficit: tremor, chorea, dystonia, parkinsonism', 'Basal ganglia')], note='', decoys=[], drop=['Part 1 of 3:\nOne of the three major motor systems:\n⟦(1) _____⟧\nFunction: ⟦(2) _____⟧\nDeficit: ⟦(3) _____⟧', 'Part 2 of 3:\nAnother of the three major motor systems:\n⟦(4) _____⟧\nFunction: ⟦(5) _____⟧\nDeficit: ⟦(6) _____⟧', 'Part 3 of 3:\nThe third major motor system:\n⟦(7) _____⟧\nFunction: ⟦(8) _____⟧']),
  dict(sec='Neurotransmitters & histology', text='Muscarinic ACh receptors: which group is each?', rows=[('1. Excitatory', 'M1, 3, & 5'), ('2. Signal ⊣ AC → ↓ cAMP', 'M2 & 4'), ('3. Inhibitory', 'M2 & 4'), ('4. Signal → PLC → ↑ IP3 & DAG', 'M1, 3, & 5')], note='', decoys=[], drop=['Part 1 of 2:\nExcitatory muscarinic ACh receptors: ⟦(1) _____⟧\nSignaling: ⟦(2) _____⟧', 'Part 2 of 2:\nInhibitory muscarinic ACh receptors: ⟦(3) _____⟧\nSignaling: ⟦(4) _____⟧']),
  dict(sec='Neurotransmitters & histology', text='Metabotropic glutamate receptors (mGluRs): which group is each?', rows=[('1. Typically presynaptic', 'Group 2 and 3'), ('2. Mainly postsynaptic', 'Group 1'), ('3. Enhance excitatory synaptic responses', 'Group 1'), ('4. Decrease glutamate release', 'Group 2 and 3'), ('5. Signal via Gi/o ⊣ AC → ↓ cAMP', 'Group 2 and 3'), ('6. Signal via Gq → PLC → ↑ IP3 & DAG', 'Group 1')], note='', decoys=[], drop=['Part 1 of 2:\n⟦(1) _____⟧ mGluRs are typically ⟦(2) _____⟧ and ⟦(3) _____⟧ glutamate release', 'Part 2 of 2:\n⟦(1) _____⟧ mGluRs signal via ⟦(4) _____⟧ ⊣ ⟦(5) _____⟧ → ↓ cAMP', 'Part 1 of 2:\n⟦(1) _____⟧ mGluRs are mainly ⟦(2) _____⟧ and ⟦(3) _____⟧ excitatory synaptic responses', 'Part 2 of 2:\n⟦(1) _____⟧ mGluRs signal via ⟦(4) _____⟧ → ⟦(5) _____⟧ → ↑ IP3 & DAG']),
  dict(sec='Neurotransmitters & histology', text='Adrenergic receptors: which receptor is each?', rows=[('1. G protein: q', 'Alpha-1 (α-1)'), ('2. G protein: s', 'Beta (β)'), ('3. G protein: i', 'Alpha-2 (α-2)'), ('4. → PLC → IP3 → Ca2+', 'Alpha-1 (α-1)'), ('5. ⊣ AC → ↓ cAMP → ↓ PKA', 'Alpha-2 (α-2)'), ('6. → AC → ↑ cAMP → ↑ PKA', 'Beta (β)'), ('7. Overall inhibitory', 'Alpha-2 (α-2)')], note='Alpha-1 and beta are excitatory; alpha-2 is inhibitory.', decoys=[], drop=['Part 1 of 2:\nAdrenergic receptor signaling: pick G protein · next step · second messenger\n1. α-1\n2. α-2\n3. β', 'Part 2 of 2:\nAdrenergic receptor signaling: pick the last step · overall effect\n1. α-1\n2. α-2\n3. β']),
  dict(sec='Neuro exam, coma & seizures', text='Old seizure term → current term: pick each', rows=[('1. Partial seizure', 'Focal seizure'), ('2. Simple partial (focal aware)', 'Focal preserved consciousness seizure'), ('3. Complex partial (focal impaired awareness)', 'Focal impaired consciousness seizure'), ('4. Secondary generalization', 'Focal to bilateral tonic clonic seizure'), ('5. Benign rolandic epilepsy', 'Self limited epilepsy with centrotemporal spikes')], note='Good to know because attendings may use the older terms.', decoys=[], drop=['Part 1 of 2:\nOld seizure term → current term:\nPartial seizure → ⟦(1) _____⟧\nSimple partial (focal aware) → ⟦(2) _____⟧\nComplex partial (focal impaired awareness) → ⟦(3) _____⟧', 'Part 2 of 2:\nOld seizure term → current term:\nSecondary generalization → ⟦(4) _____⟧\nBenign rolandic epilepsy → ⟦(5) _____⟧']),
  dict(sec='Neuro exam, coma & seizures', text='Epilepsy etiology categories: name each', rows=[('1. Cortical malformation, remote stroke, tumor, GSW', 'Structural'), ('2. A pathogenic variant or established genetic contribution', 'Genetic'), ('3. Epilepsy after a CNS infection (e.g., meningitis → cystic encephalomalacia)', 'Infectious'), ('4. e.g., Niemann-Pick disease type C', 'Metabolic'), ('5. e.g., anti-NMDA receptor encephalitis', 'Immune'), ('6. Very common in children', 'Unknown')], note='', decoys=[], drop=['Part 1 of 2:\nEpilepsy etiology categories:\n⟦(1) _____⟧: cortical malformation, remote stroke, tumor, GSW\n⟦(2) _____⟧: a pathogenic variant or established genetic contribution\n⟦(3) _____⟧: epilepsy after a CNS infection (e.g., meningitis → cystic encephalomalacia)', 'Part 2 of 2:\nEpilepsy etiology categories:\n⟦(4) _____⟧: e.g., Niemann-Pick disease type C\n⟦(5) _____⟧: e.g., anti-NMDA receptor encephalitis\n⟦(6) _____⟧: very common in children']),
  dict(sec='Neuro exam, coma & seizures', text='Febrile seizure (age 6 months-5 years, always with fever): simple or complex?', rows=[('1. Needs no workup', 'Simple febrile'), ('2. Focal', 'Complex febrile'), ('3. Lasts longer than 15 minutes', 'Complex febrile'), ('4. One seizure in 24 hours', 'Simple febrile'), ('5. Requires workup', 'Complex febrile'), ('6. Generalized', 'Simple febrile'), ('7. Lasts shorter than 15 minutes', 'Simple febrile'), ('8. More than one seizure in 24 hours', 'Complex febrile')], note='', decoys=[], drop=['Part 1 of 2:\nFebrile seizure (age 6 months-5 years, always with fever) that needs no workup:\n⟦(1) _____⟧ seizure\nType: ⟦(2) _____⟧ (generalized or focal)', 'Part 2 of 2:\n⟦(1) _____⟧ seizure:\nLasts ⟦(3) _____⟧ (shorter or longer) than 15 minutes\n⟦(4) _____⟧ (#) seizure in 24 hours', 'Part 1 of 2:\nFebrile seizure (age 6 months-5 years, always with fever) that requires workup:\n⟦(1) _____⟧ seizure\nType: ⟦(2) _____⟧ (generalized or focal)', 'Part 2 of 2:\n⟦(1) _____⟧ seizure:\nLasts ⟦(3) _____⟧ (shorter or longer) than 15 minutes\n⟦(4) _____⟧ (#) seizure in 24 hours']),
  dict(sec='Nerves, tumors & neurosurgery', text='Ulnar or fibular neuropathy?', rows=[('1. Pain at the medial elbow or distally along the nerve', 'Ulnar'), ('2. Foot drop: weak dorsiflexion and eversion of the foot', 'Fibular'), ('3. Sensory loss in the 5th digit and lateral 1/2 of the ring finger', 'Ulnar'), ('4. Steppage gait', 'Fibular'), ('5. Wartenberg sign: 5th digit more abducted than normal', 'Ulnar'), ("6. Pain and Tinel's sign over the lateral fibular neck", 'Fibular')], note='', decoys=[], drop=["Part 1 of 3:\n⟦(1) _____⟧ neuropathy:\nPain at the ⟦(2) _____⟧ or distally along the nerve\nTinel's at the ⟦(3) _____⟧ evokes paresthesias", 'Part 2 of 3:\n⟦(1) _____⟧ neuropathy:\nSensory loss in the medial hand (⟦(4) _____⟧)\nWartenberg sign: 5th digit more ⟦(5) _____⟧ than normal', 'Part 3 of 3:\n⟦(1) _____⟧ neuropathy — Froment sign:\nThe patient cannot hold a piece of paper between the ⟦(6) _____⟧ and ⟦(7) _____⟧ fingers', 'Part 1 of 3:\n⟦(1) _____⟧ neuropathy:\nFoot drop: weak ⟦(2) _____⟧\nWeak toe ⟦(3) _____⟧', 'Part 2 of 3:\n⟦(1) _____⟧ neuropathy:\n⟦(4) _____⟧ gait\nSensory loss over the ⟦(5) _____⟧ leg', "Part 3 of 3:\n⟦(1) _____⟧ neuropathy:\nSensory loss over the ⟦(6) _____⟧ of the foot\nPain and Tinel's sign over the ⟦(7) _____⟧"]),
  dict(sec='Nerves, tumors & neurosurgery', text='Ulnar or fibular neuropathy? (more findings)', rows=[('1. Weak toe extension', 'Fibular'), ("2. Tinel's at the elbow evokes paresthesias", 'Ulnar'), ('3. Sensory loss over the anterolateral leg and the dorsum of the foot', 'Fibular'), ("4. Froment sign: can't hold a piece of paper between the thumb and index finger", 'Ulnar')], note='Ulnar neuropathy weakness includes the 1st dorsal interosseus.', decoys=[], drop=[]),
  dict(sec='Nerves, tumors & neurosurgery', text='Flow of CSF: put each structure in order', rows=[('1st', 'Lateral ventricles'), ('2nd', 'Foramen of Monro'), ('3rd', '3rd ventricle'), ('4th', 'Cerebral Aqueduct'), ('5th', '4th ventricle'), ('6th', 'Foramen of Magendie and Luschka'), ('7th', 'Subarachnoid space')], note='', decoys=[], drop=['Part 1 of 3:\nFlow of CSF (steps 1-3): ⟦(1) _____⟧ → ⟦(2) _____⟧ → ⟦(3) _____⟧ → …', 'Part 2 of 3:\nFlow of CSF (steps 4-5): … → ⟦(4) _____⟧ → ⟦(5) _____⟧ → …', 'Part 3 of 3:\nFlow of CSF (steps 6-7): … → ⟦(6) _____⟧ → ⟦(7) _____⟧']),
  dict(sec='Visual system & neuro-ophthalmology', text='Retina: name each', rows=[('1. Rods and cones', 'Photoreceptors'), ('2. Day vision, concentrated in the fovea, color, high spatial resolution', 'Cones'), ('3. Night vision, no color, low light, poor spatial resolution', 'Rods'), ('4. Each has a receptive field; smaller ones near the fovea allow finer visual discrimination', 'Ganglion cells'), ('5. Horizontal cells and amacrine cells', 'Interneurons'), ('6. Support function', 'Muller cells'), ('7. The cell layer between the photoreceptors and the ganglion cells', 'Bipolar cells')], note='Cones: Color, Center of retina (fovea), Clarity/sharp detail. Rods: Reduced/low light, periphery, high amount in the retina.', decoys=[], drop=['Part 1 of 3:\nRetina:\n⟦(1) _____⟧ include rods (night, no color, low light, poor spatial resolution) and ⟦(2) _____⟧ (day, concentrated in the fovea, color, high spatial resolution)', 'Part 2 of 3:\nRetina cell layers:\n⟦(3) _____⟧\n⟦(4) _____⟧: each has a receptive field; smaller ones near the fovea allow finer visual discrimination', 'Part 3 of 3:\nRetina:\n⟦(5) _____⟧: horizontal cells and ⟦(6) _____⟧ cells\n⟦(7) _____⟧: support function']),
  dict(sec='Hypothalamus, headaches & neuroimmunology', text='SIADH or diabetes insipidus?', rows=[('1. Vasopressin (ADH) keeps being secreted despite normal or increased plasma volume', 'SIADH'), ('2. Polyuria (excessive urination)', 'Diabetes insipidus'), ('3. Water retention, urinary sodium loss, hyponatremia', 'SIADH'), ('4. Decreased release of ADH', 'Diabetes insipidus'), ('5. Serum osmolality low, urine osmolality high', 'SIADH'), ('6. Polydipsia (excessive thirst)', 'Diabetes insipidus'), ('7. Nocturia (waking at night to urinate)', 'Diabetes insipidus')], note='SIADH = Syndrome of Inappropriate ADH Secretion: the kidneys reabsorb too much water back into the blood instead of flushing it out in urine. The extra water dilutes the blood, leading to low blood sodium levels (hyponatremia).', decoys=[], drop=['Part 1 of 2:\n⟦(1) _____⟧: vasopressin keeps being secreted despite normal or increased plasma volume → water retention, urinary sodium loss, hyponatremia', 'Part 2 of 2:\n⟦(1) _____⟧ labs:\nSerum osmolality: ⟦(2) _____⟧\nUrine osmolality: ⟦(4) _____⟧', 'Part 1 of 3:\n⟦(1) _____⟧: ⟦(2) _____⟧ release of ADH', 'Part 2 of 3:\n⟦(1) _____⟧ causes ⟦(3) _____⟧ (excessive urination) and ⟦(5) _____⟧ (excessive thirst)', 'Part 3 of 3:\n⟦(1) _____⟧ also causes ⟦(4) _____⟧ (waking at night to urinate)']),
  dict(sec='Hypothalamus, headaches & neuroimmunology', text='Headache red flags (SNOOP): name each', rows=[('1. S: fever, weight loss', 'Systemic symptoms'), ('2. S: cancer, HIV, immunocompromised', 'Secondary risk factors'), ('3. N', 'Neurologic symptoms or abnormal signs'), ('4. O: new-onset, chronic headache, thunderclap', 'Onset'), ('5. O: new headaches after age 50', 'Older patient'), ('6. P: big change in headache frequency or features', 'Previous headache'), ('7. P: worse when upright', 'Positional component'), ('8. P: brought on by coughing or straining', 'Provocative factors')], note='', decoys=[], drop=['Part 1 of 3:\nHeadache red flags (SNOOP):\nS — fever, weight loss: ⟦(1) _____⟧\nS — cancer, HIV, immunocompromised: ⟦(2) _____⟧\nN: ⟦(3) _____⟧', 'Part 2 of 3:\nHeadache red flags (SNOOP):\nO — new-onset, chronic headache, thunderclap: ⟦(4) _____⟧\nO — new headaches after age 50: ⟦(5) _____⟧', 'Part 3 of 3:\nHeadache red flags (SNOOP):\nP — big change in headache frequency or features: ⟦(6) _____⟧\nP — worse when upright: ⟦(7) _____⟧\nP — brought on by coughing or straining: ⟦(8) _____⟧']),
  dict(sec='Hypothalamus, headaches & neuroimmunology', text='Types of MS: name each', rows=[('1. MRI looks like MS but no clinical attacks', 'Radiologically isolated syndrome (RIS)'), ('2. One clinical attack', 'Clinically isolated syndrome (CIS)'), ('3. The most common type', 'Relapsing remitting (RRMS)'), ('4. Develops from the most common type if untreated', 'Secondary progressive (SPMS)'), ('5. Steady worsening from the start, without early relapses or clear remissions', 'Primary progressive (PPMS)')], note='', decoys=[], drop=['Part 1 of 2:\nTypes of MS:\n⟦(1) _____⟧: MRI looks like MS but no clinical attacks\n⟦(2) _____⟧: one clinical attack\n⟦(3) _____⟧: the most common type', 'Part 2 of 2:\nTypes of MS:\n⟦(4) _____⟧: develops from the most common type if untreated\n⟦(5) _____⟧: steady worsening from the start, without early relapses or clear remissions']),
  dict(sec='Hypothalamus, headaches & neuroimmunology', text='ADEM, MOGAD or NMOSD?', rows=[('1. Monophasic, typically in children 1-2 weeks after a viral or bacterial infection (rarely vaccines); sleepy, confused, multifocal deficits', 'ADEM'), ('2. Autoimmune demyelination against myelin oligodendrocyte glycoprotein', 'MOGAD'), ('3. Relapsing, aggressive disease that needs aggressive management', 'NMOSD'), ('4. MRI: large bilateral fluffy asymmetric white matter lesions; gray matter (thalamus, basal ganglia) may also be involved', 'ADEM'), ('5. Prefers the lower spinal cord, such as the conus medullaris', 'MOGAD'), ('6. Diagnosis: AQP4-IgG (aquaporin 4) seropositivity plus one core feature', 'NMOSD')], note='', decoys=[], drop=['Part 1 of 3:\n⟦(1) _____⟧: monophasic demyelinating CNS disease, typically in children 1-2 weeks after a viral or bacterial infection (rarely vaccines); sleepy, confused, multifocal deficits\nMRI: ⟦(2) _____⟧ ⟦(3) _____⟧ matter lesions', 'Part 2 of 3:\n⟦(1) _____⟧:\nMRI: ⟦(4) _____⟧ matter may also be involved (thalamus and basal ganglia)\nCSF: ⟦(5) _____⟧', 'Part 3 of 3:\n⟦(1) _____⟧ treatment: ⟦(6) _____⟧ first line, then IVIG or PLEX', 'Part 1 of 4:\n⟦(1) _____⟧: autoimmune demyelinating syndrome against ⟦(2) _____⟧; tends to present like ADEM and optic neuritis', 'Part 2 of 4:\n⟦(1) _____⟧ prefers the ⟦(3) _____⟧ spinal cord, such as the ⟦(4) _____⟧', 'Part 3 of 4:\n⟦(1) _____⟧ may present with ⟦(5) _____⟧ (headache and neck stiffness)\nDiagnosis: clinical presentation plus ⟦(6) _____⟧', 'Part 4 of 4:\n⟦(1) _____⟧ treatment: ⟦(7) _____⟧ first line (then PLEX, immunosuppression, IVIG)', 'Part 1 of 3:\n⟦(1) _____⟧: relapsing, aggressive disease that needs aggressive management\nDiagnosis: ⟦(2) _____⟧ seropositivity plus one core feature', 'Part 2 of 3:\n⟦(1) _____⟧ core features include:\n⟦(3) _____⟧ (blurry vision, painful eye movements)\n⟦(6) _____⟧ (intractable hiccups)', 'Part 3 of 3:\n⟦(1) _____⟧ core feature: longitudinally extensive ⟦(4) _____⟧ (more than ⟦(5) _____⟧ vertebral segments)']),
  dict(sec='Hypothalamus, headaches & neuroimmunology', text='ADEM, MOGAD or NMOSD? (more findings)', rows=[('1. May present with aseptic meningitis (headache and neck stiffness)', 'MOGAD'), ('2. Core features: optic neuritis, area postrema syndrome (intractable hiccups), longitudinally extensive transverse myelitis (more than 3 vertebral segments)', 'NMOSD'), ('3. CSF: mild pleocytosis (abnormally high number of cells, usually white blood cells)', 'ADEM'), ('4. Tends to present like ADEM and optic neuritis', 'MOGAD'), ('5. Treatment: IV steroids first line, then IVIG or PLEX', 'ADEM'), ('6. Treatment: high dose steroids, then a prolonged oral prednisone taper for 3-6 months (then PLEX, immunosuppression, IVIG)', 'MOGAD')], note='ADEM = Acute Disseminated Encephalomyelitis; MOGAD = MOG Antibody Associated Disease; NMOSD = Neuromyelitis Optica Spectrum Disorder.\nMOGAD diagnosis: clinical presentation plus positive antibody testing.\nOther NMOSD core features: brainstem, diencephalic or cerebral syndromes. NMOSD treatment: acute = high-dose steroids for 5-7 days, plus PLEX at the same time if severe; long term = immune modulation.', decoys=[], drop=[]),
  dict(sec='Hypothalamus, headaches & neuroimmunology', text='Myasthenia gravis or Lambert-Eaton syndrome?', rows=[('1. Antibodies against AChR or MuSK at the NMJ', 'Myasthenia gravis'), ('2. Presynaptic antibody target', 'Lambert-Eaton'), ('3. Weakness worsens with activity; reflexes normal', 'Myasthenia gravis'), ('4. Paraneoplastic', 'Lambert-Eaton'), ('5. Often associated with thymoma', 'Myasthenia gravis'), ('6. Proximal limb weakness and autonomic symptoms', 'Lambert-Eaton')], note='', decoys=[], drop=['Part 1 of 4:\n⟦(1) _____⟧: antibodies against ⟦(3) _____⟧ or ⟦(4) _____⟧ at the NMJ', 'Part 2 of 4:\n⟦(1) _____⟧: the antibody target is ⟦(2) _____⟧; often associated with ⟦(5) _____⟧', 'Part 3 of 4:\n⟦(1) _____⟧: painless, fluctuating, fatigable weakness that ⟦(6) _____⟧ with activity; reflexes are ⟦(7) _____⟧', 'Part 4 of 4:\n⟦(1) _____⟧ treatment: ⟦(8) _____⟧, AChE inhibitors, and ⟦(10) _____⟧', 'Part 1 of 2:\n⟦(1) _____⟧: ⟦(2) _____⟧ antibodies against the ⟦(3) _____⟧ at the NMJ; paraneoplastic', 'Part 2 of 2:\n⟦(1) _____⟧: proximal limb weakness and autonomic symptoms; strength ⟦(4) _____⟧ with activity; reflexes are ⟦(5) _____⟧']),
  dict(sec='Hypothalamus, headaches & neuroimmunology', text='Myasthenia gravis or Lambert-Eaton syndrome? (more findings)', rows=[('1. Antibodies against the voltage gated calcium channel at the NMJ', 'Lambert-Eaton'), ('2. Painless, fluctuating, fatigable weakness', 'Myasthenia gravis'), ('3. Strength improves with activity; reflexes reduced', 'Lambert-Eaton'), ('4. Postsynaptic antibody target', 'Myasthenia gravis'), ('5. Treatment: thymectomy, AChE inhibitors, and immunosuppression', 'Myasthenia gravis'), ('6. Treatment: treat the underlying malignancy, immunosuppression', 'Lambert-Eaton')], note='Diagnosis of both: antibody testing in blood.', decoys=[], drop=[]),
]

# 2-row dropdowns turned into one-tap questions (on request)
IMPREP.update({
  "Which aphasia goes with each finding? The number after each is how many findings it has.": dict(
    text="Which aphasia is each?\n1. Frustrated, aware of the deficit; slurred speech; right face and arm weakness\n2. Opposite visual field cut; apraxia; unaware of the deficit",
    ans="1. Broca\n2. Wernicke", wrong=["1. Wernicke\n2. Broca", "1. Broca\n2. Conduction", "1. Global\n2. Wernicke"]),
  "Hearing loss from the cortex: match each.": dict(
    text="Hearing loss from the cortex: name each\n1. Both primary auditory cortices damaged: knows a sound happened but can't tell words from a phone ringing or a dog barking\n2. One lesion in the dominant auditory cortex: can identify sounds but can't understand spoken words",
    ans="1. Cortical deafness\n2. Pure word deafness", wrong=["1. Pure word deafness\n2. Cortical deafness", "1. Cortical deafness\n2. Conduction aphasia", "1. Wernicke aphasia\n2. Pure word deafness"]),
  "Reading and writing: match each to its lesion.": dict(
    text="Reading and writing: where is each lesion?\n1. Alexia\n2. Agraphia",
    ans="1. Dominant occipital cortex\n2. Dominant inferior parietal lobule", wrong=["1. Dominant inferior parietal lobule\n2. Dominant occipital cortex", "1. Non-dominant occipital cortex\n2. Dominant inferior parietal lobule", "1. Dominant occipital cortex\n2. Dominant frontal operculum"]),
})

# Cerebellum set brought in (on request)
IMPORT.append(("u05_cerebellum.py", "Cerebellum & tremor", ['Tremor frequency: match each tremor to its frequency in hertz.', 'Friedreich ataxia is a mutation in the frataxin gene on which chromosome?', 'Ataxia-telangiectasia is a mutation in the AT gene on which chromosome?', 'Cerebellar zones: for each, pick its job and the motor pathways it influences. The numbers after each are how many pathways it influences.', 'Functional divisions of the cerebellum: match each. The number after each is how many jobs it has.', 'Cerebellar or sensory ataxia?', 'Cerebellar syndromes: for each, pick its usual cause and the ataxia it gives.', 'Posterior fossa tumors: match each clue.', 'Inherited ataxias: for each, pick its inheritance and its clues. The number after each is how many clues it has.', 'Friedreich ataxia degenerates what three pathways?', 'Episodic ataxia: for each type, pick the channel and the symptoms. The number after each is how many symptoms it has.', 'Ataxia onset: what should each onset make you think of?', 'Which artery supplies the cerebellum at each brainstem level?', 'Cerebellar artery strokes: match each.', 'Resting tremors: which kind is each?', 'Action tremors: which kind is each?', 'Tremor types: match each description.', 'Regular or irregular?', 'Tremor treatment and causes: match each.']))
DROP += ['_____: most commonly from ETOH abuse; causes gait, leg, and trunk ataxia', '_____: most commonly in children with medulloblastoma or ependymomas, resulting in trunk ataxia', '_____: usually involves one cerebellar hemisphere from astrocytoma or abscess, results in ipsilateral arm, leg, gait ataxia', '_____ are frequently in the 4th ventricle and cause hydrocephalus', '(1) _____:\nAutosomal (2) _____\nAtaxia, dysartria, parkinsonian signs', '_____ onset: think structural lesion (stroke, tumor), craniovertebral junction lesion, alcohol abuse, multiple system atrophy', 'Part 1 of 2:\nAtaxia-telangiectasia, a neurodegenerative disorder, is caused by mutations in the ⟦(1) _____⟧ gene on chromosome ⟦(2) _____⟧, with ⟦(3) _____⟧ inheritance', 'Part 2 of 2:\nAtaxia-telangiectasia:\nIt is a ⟦(4) _____⟧ disorder\n⟦(5) _____⟧ make patients prone to frequent sinopulmonary infections\nSerum finding: ⟦(6) _____⟧', 'Part 1 of 2:\nFriedreich ataxia (progressive sensory ataxia and areflexia) is caused by mutations in the ⟦(1) _____⟧ gene on chromosome ⟦(2) _____⟧, with ⟦(3) _____⟧ inheritance', 'Part 2 of 2:\nFriedreich ataxia:\nA ⟦(4) _____⟧ disease that leads to ⟦(5) _____⟧ dysfunction\nComplications: ⟦(6) _____⟧', '1. Episodic Ataxia type _____: mutation in _____NA1 (_____ channel); Symptoms: ataxia, vertigo, blurred vision, and diplopia\n2. Episodic Ataxia type _____: mutation in _____NA1 (_____ channel); Symptoms: ataxia, diplopia, dystonia, hemiplegia, and headaches', 'EA1 and 2 are treated with _____', '(1) _____ stroke symptoms: (2) _____ facial, (3) _____ body/limbs sensation deficits, difficulty swallowing, and horner syndrome', '(1) _____ stroke symptoms: (2) _____ without brainstem signs', '(1) _____ stroke symptoms: (2) _____', '_____ tremor: present in every normal subject and every joint or muscle that is free to oscillate', 'Palatal tremors can be treated with _____', 'The (1) _____ tremor is usually caused by (2) _____ or (3) _____', 'Essential tremors can be treated with (1) _____ as well as (2) _____ or (3) _____']
IMPREP.update({
  "Friedreich ataxia is a mutation in the frataxin gene on which chromosome?": dict(why="Friedreich ataxia: frataxin gene."),
  "Ataxia-telangiectasia is a mutation in the AT gene on which chromosome?": dict(why="Ataxia-telangiectasia: AT gene."),
  "Cerebellar syndromes: for each, pick its usual cause and the ataxia it gives.": dict(why="Midline (vermis) damage hits the trunk and gait; a hemisphere lesion hits the limbs."),
})

# Cards with nested clozes that came through broken ("{{c2", "}}"): rewritten from the original card
TXT.update({
  '(1) _____\nInvolves the:\n(2) _____ (contralateral ataxia::clinical presentation)}}\n(3) _____ (ipislateral third nerve palsy::clinical presentation)}}': dict(
    text='(1) _____\nInvolves the:\n(2) _____ → contralateral ataxia\n(3) _____ → ipsilateral third nerve palsy',
    ans='1. Claude syndrome (posterior midbrain tegmentum)\n2. Red nucleus/superior cerebellar peduncle fibers\n3. Third nerve fascicle',
    wrong=['1. Benedikt syndrome (midbrain tegmentum, anterior and posterior)\n2. Red nucleus/superior cerebellar peduncle fibers\n3. Third nerve fascicle', '1. Claude syndrome (posterior midbrain tegmentum)\n2. Corticospinal tract\n3. Third nerve fascicle', '1. Claude syndrome (posterior midbrain tegmentum)\n2. Red nucleus/superior cerebellar peduncle fibers\n3. 6th nerve nucleus']),
  "Consciousness is typically measured by the (1) _____\n*It's possible to be conscious but not responsive\n; When measuring consciousness we measure two things:\n(2) _____ (awake? alert?)}}\n(3) _____ (cognition)}}": dict(
    text="Consciousness is typically measured by the (1) _____\n*It's possible to be conscious but not responsive\nWhen measuring consciousness we measure two things:\n(2) _____ (awake? alert?)\n(3) _____ (cognition)",
    ans='1. responses of the patient to the examiner\n2. Level of consciousness\n3. Content of consciousness',
    wrong=['1. responses of the patient to the examiner\n2. Content of consciousness\n3. Level of consciousness', '1. pupil responses to light\n2. Level of consciousness\n3. Content of consciousness', '1. responses of the patient to the examiner\n2. Level of consciousness\n3. Orientation']),
  'IDH-(1) _____: (2) _____ (GBM)}}': dict(
    text='IDH-(1) _____: (2) _____ sign → (3) _____',
    ans='1. wildtype\n2. bad\n3. GBM', wrong=['1. mutant\n2. bad\n3. GBM', '1. wildtype\n2. good\n3. GBM', '1. wildtype\n2. bad\n3. Meningioma']),
  'The most common cancers that cause brain metastases:(1) _____ (20-56)%)\nBreast ((2) _____%)\nMelanoma ((3) _____%)\n}}': dict(
    text='The most common cancers that cause brain metastases:\n(1) _____ (20-56%)\nBreast ((2) _____%)\nMelanoma ((3) _____%)',
    ans='1. Lung\n2. 5-20\n3. 7-16', wrong=['1. Colon\n2. 5-20\n3. 7-16', '1. Lung\n2. 7-16\n3. 5-20', '1. Lung\n2. 20-56\n3. 7-16']),
  'Most common cause of stroke: (1) _____ (MCA))}} → (2) _____': dict(
    text='Most common cause of stroke: (1) _____ (most commonly the (2) _____) → (3) _____',
    ans='1. occluded artery\n2. MCA\n3. reduced oxygen and glucose delivery',
    wrong=['1. occluded artery\n2. ACA\n3. reduced oxygen and glucose delivery', '1. ruptured aneurysm\n2. MCA\n3. reduced oxygen and glucose delivery', '1. occluded artery\n2. PCA\n3. reduced oxygen and glucose delivery']),
})
FCTXT = {
  'Gray matter:\nAnterior horn: _____\nIntermediolateral horn: _____ (T1-L2) & parasympathetics _____}}\nPosterior horn: _____': (
    'Gray matter:\nAnterior horn: _____\nIntermediolateral horn: _____\nPosterior horn: _____',
    'Gray matter:\nAnterior horn: alpha and gamma lower motor neurons\nIntermediolateral horn: preganglionic sympathetic fibers (T1-L2) & parasympathetics (S2-4)\nPosterior horn: receives sensory info from dorsal roots of spinal nerves'),
  'Major components of the basal ganglia:\n_____ (Caudate) + _____}}\n_____\nFunctionally related structures:\n_____\n_____': (
    'Major components of the basal ganglia:\n_____ (_____ + _____)\n_____\nFunctionally related structures:\n_____\n_____',
    'Major components of the basal ganglia:\nStriatum (Caudate + Putamen)\nGlobus pallidus\nFunctionally related structures:\nSubstantia nigra\nSubthalamic nucleus'),
  "Alzheimer's pathology:\n_____ (extra)cellularly}}\n_____ (intra)cellularly}}\n_____\n_____": (
    "Alzheimer's pathology:\n_____ (_____cellularly)\n_____ (_____cellularly)\n_____\n_____",
    "Alzheimer's pathology:\nAmyloid plaques (extracellularly)\nNeurofibrillary tau tangles (intracellularly)\nCerebral atrophy\nNeuronal loss"),
  'The sciatic nerve branches into:\n_____ (posterior) leg and some intrinsic foot muscles\n_____ (action)\nSensory: skin of the _____}}\n_____ (anterior and lateral) leg, and the remaining intrinsic foot muscles\nSensory: skin of the _____}}': (
    'The sciatic nerve branches into:\n_____: motor to the _____ leg and some intrinsic foot muscles; _____ (action); sensory to the skin of the _____\n_____: motor to the _____ leg and the remaining intrinsic foot muscles; sensory to the skin of the _____',
    'The sciatic nerve branches into:\nTibial nerve: motor to the posterior leg and some intrinsic foot muscles; flexion of the knee and plantar flexion of the ankle; sensory to the skin of the posterolateral leg, lateral foot, and sole of the foot\nFibular nerve: motor to the anterior and lateral leg and the remaining intrinsic foot muscles; sensory to the skin of the lateral leg and the dorsum of the foot (the triangular region of skin between the 1st and 2nd toes)'),
}

# More smooth numbered dropdowns (on request)
NEWM += [{'sec': 'Neurotransmitters & histology', 'text': 'Astrocytes in disease: which role is each?', 'rows': [('1. Upregulation of GFAP', 'Reactive astrogliosis'), ('2. Uptake of excess glutamate via EAATs', 'Neuroprotection'), ('3. Release of pro-inflammatory cytokines, ROS, excitotoxic glutamate', 'Neurotoxicity (chronic states)'), ('4. Formation of glial scars', 'Reactive astrogliosis'), ('5. Secretion of neurotrophic factors (BDNF, GDNF)', 'Neuroprotection'), ('6. Impaired glutamate clearance, promoting excitotoxic damage', 'Neurotoxicity (chronic states)')], 'note': '', 'decoys': [], 'drop': ['Part 1 of 4:\n⟦(1) _____⟧ in disease — reactive astrogliosis:\nUpregulation of ⟦(2) _____⟧\nFormation of ⟦(3) _____⟧', 'Part 2 of 4:\n⟦(1) _____⟧ in disease — neuroprotection:\nUptake of excess ⟦(4) _____⟧ via ⟦(5) _____⟧', 'Part 3 of 4:\n⟦(1) _____⟧ in disease — neuroprotection:\nSecretion of neurotrophic factors (⟦(6) _____⟧)', 'Part 4 of 4:\n⟦(1) _____⟧ in disease — neurotoxicity (chronic states):\nRelease of ⟦(7) _____⟧\nImpaired ⟦(8) _____⟧ clearance, promoting excitotoxic damage']}, {'sec': 'Neurotransmitters & histology', 'text': 'Huntington disease: what happens to each?', 'rows': [('1. Extrasynaptic NMDARs', 'Upregulated'), ('2. EAAT', 'Downregulated'), ('3. ACh-containing neurons in the striatum', 'Lost'), ('4. Dopamine transporter', 'Downregulated'), ('5. GABA-containing neurons in the striatum', 'Lost'), ('6. GABA in the substantia nigra', 'Lost')], 'note': '', 'decoys': [], 'drop': ['Part 1 of 2:\nHuntington disease:\nUpregulation of ⟦(1) _____⟧\nDownregulation of ⟦(2) _____⟧ and ⟦(3) _____⟧', 'Part 2 of 2:\nHuntington disease:\nLoss of ⟦(4) _____⟧- and ⟦(5) _____⟧-containing neurons in the striatum\nLoss of GABA in the ⟦(6) _____⟧']}, {'sec': 'Neurotransmitters & histology', 'text': 'Schizophrenia: what happens to each?', 'rows': [('1. NMDA receptor function', '↓'), ('2. Ca2+ influx', '↓'), ('3. Synaptic plasticity', '↓'), ('4. Excitatory drive', '↓'), ('5. Learning and memory', '↓'), ('6. GABAergic transmission', '↓'), ('7. Inhibitory input', '↓'), ('8. Dopamine in the mesolimbic pathway', '↑'), ('9. Dopamine in the mesocortical pathway', '↓'), ('10. Symptoms from the mesolimbic change', 'Positive symptoms'), ('11. Symptoms from the mesocortical change', 'Negative symptoms')], 'note': 'NMDA receptor hypofunction → ↓ Ca2+ influx, ↓ synaptic plasticity, ↓ excitatory drive, ↓ learning and memory. Dopamine signaling can be increased OR decreased, giving positive OR negative symptoms.', 'decoys': [], 'drop': ['Part 1 of 4:\nSchizophrenia: NMDA receptor ⟦(1) _____⟧ → ⟦(2) _____⟧ Ca2+ influx and ⟦(3) _____⟧ synaptic plasticity', 'Part 2 of 4:\nSchizophrenia: NMDA receptor ⟦(1) _____⟧ also → ⟦(4) _____⟧ excitatory drive and ⟦(5) _____⟧', 'Part 3 of 4:\nSchizophrenia: ⟦(6) _____⟧ GABAergic transmission → ⟦(7) _____⟧ inhibitory input', 'Part 4 of 4:\nSchizophrenia: ⟦(8) _____⟧ dopamine signaling → ⟦(9) _____⟧ symptoms', '1. Mesolimbic pathway in Schizophrenia: _____ dopamine → _____ symptoms\n2. Mesocortical pathway in Schizophrenia: _____ dopamine → _____ symptoms']}, {'sec': 'Neurotransmitters & histology', 'text': 'Opioid receptor signaling: what happens to each?', 'rows': [('1. Adenylyl cyclase (AC)', 'Inhibited'), ('2. cAMP', '↓'), ('3. K+ channels', 'Opened'), ('4. K+ efflux', '↑'), ('5. VGCCs', 'Blocked'), ('6. Ca2+ influx', '↓')], 'note': '', 'decoys': [], 'drop': ['Part 1 of 3:\nOpioid receptor signaling: ⟦(1) _____⟧ of AC → ⟦(2) _____⟧ cAMP', 'Part 2 of 3:\nOpioid receptor signaling: ⟦(3) _____⟧ of K+ channels → ⟦(4) _____⟧ K+ efflux', 'Part 3 of 3:\nOpioid receptor signaling: ⟦(5) _____⟧ of VGCCs → ⟦(6) _____⟧ Ca2+ influx']}, {'sec': 'Basal ganglia & movement disorders', 'text': "Wilson's disease (a disorder of biliary copper excretion): complete each", 'rows': [('1. Inheritance', 'Autosomal recessive'), ('2. Eye finding', 'Kayser-Fleischer rings'), ('3. Tremor', 'Wing beating'), ('4. Degeneration of the', 'Basal ganglia and liver'), ('5. MRI hyperintensities in the', 'Putamen, globus pallidus and thalamus'), ('6. Serum ceruloplasmin', 'Low'), ('7. Serum copper', 'Low'), ('8. Urinary copper', 'High'), ('9. Treatment', 'Chelation therapy')], 'note': '', 'decoys': ['Autosomal dominant', 'Normal', 'Resting'], 'drop': ['Part 1 of 2:\n⟦(1) _____⟧: an autosomal ⟦(2) _____⟧ disorder of biliary copper excretion that causes ⟦(3) _____⟧', 'Part 2 of 2:\n⟦(1) _____⟧ also causes:\nA ⟦(4) _____⟧ tremor\nDegeneration of the ⟦(5) _____⟧', "Part 1 of 2:\nWilson's disease:\nMRI hyperintensities in the ⟦(1) _____⟧\nSerum ceruloplasmin: ⟦(2) _____⟧", "Part 2 of 2:\nWilson's disease tests:\nSerum copper: ⟦(3) _____⟧\nUrinary copper: ⟦(4) _____⟧", "Treatment for Wilson's disease: _____"]}, {'sec': 'Visual system & neuro-ophthalmology', 'text': 'Pupillary light reflex: put the pathway in order', 'rows': [('1st', 'Retina'), ('2nd', 'Pretectal nuclei'), ('3rd', 'Edinger-Westphal nuclei (both)'), ('4th', 'CN 3 (preganglionic parasympathetic fibers)'), ('5th', 'Ciliary ganglia'), ('6th', 'Pupillary constrictor muscles (postganglionic parasympathetic fibers)')], 'note': 'A parasympathetic reflex. Some retinal ganglion cell axons travel via the brachium of the superior colliculus to the dorsal midbrain, where they synapse on the pretectal nuclei; the pretectal nuclei send axons to both Edinger-Westphal nuclei.', 'decoys': [], 'drop': ['Part 1 of 3:\nPupillary light reflex, a ⟦(1) _____⟧ (sympathetic or parasympathetic) reflex:\nLight → retina → some RGC axons travel via the brachium of the superior colliculus to the dorsal midbrain\nThey synapse on the ⟦(2) _____⟧, which sends axons to both ⟦(3) _____⟧', 'Part 2 of 3:\nPupillary light reflex, efferent limb: preganglionic ⟦(4) _____⟧ fibers travel in CN 3 to the ⟦(5) _____⟧ in the orbit', 'Part 3 of 3:\nPupillary light reflex, last step: postganglionic ⟦(6) _____⟧ fibers travel to the ⟦(7) _____⟧']}, {'sec': 'Hypothalamus, headaches & neuroimmunology', 'text': 'Guillain-Barré syndrome: complete each', 'rows': [('1. Type of disease', 'Peripheral demyelinating, often post-infectious'), ('2. Paralysis', 'Rapidly progressive ascending symmetric paralysis and areflexia'), ('3. CSF', 'Elevated protein (albuminocytologic dissociation)'), ('4. Treatment', 'IVIG or PLEX; steroids NOT effective')], 'note': '', 'decoys': ['Central demyelinating, monophasic', 'Descending paralysis with brisk reflexes', 'High-dose steroids first line'], 'drop': ['Part 1 of 3:\n⟦(1) _____⟧: peripheral demyelinating disease, often post-infectious, with rapidly progressive ⟦(2) _____⟧ symmetric paralysis and areflexia', 'Part 2 of 3:\n⟦(1) _____⟧ CSF: ⟦(3) _____⟧ protein (⟦(4) _____⟧)', 'Part 3 of 3:\n⟦(1) _____⟧ treatment: ⟦(5) _____⟧']}, {'sec': 'Hypothalamus, headaches & neuroimmunology', 'text': 'Inflammatory muscle diseases: complete each', 'rows': [('1. They are all', 'Myopathies'), ('2. Muscles mostly affected', 'Proximal'), ('3. The subtype that mainly affects distal muscles', 'Inclusion body myositis'), ('4. Muscles spared in every subtype', 'Ocular')], 'note': 'Facial muscles are commonly affected in IBM. Muscle atrophy is usually late, except in IBM.', 'decoys': ['Neuropathies', 'Distal', 'Facial'], 'drop': ['Part 1 of 3:\nInflammatory muscle diseases are all ⟦(1) _____⟧, and mostly affect the ⟦(2) _____⟧ muscles', 'Part 2 of 3:\nThe inflammatory muscle disease that mainly affects ⟦(4) _____⟧ muscles instead: ⟦(3) _____⟧', 'Part 3 of 3:\nIn every inflammatory muscle disease subtype, the ⟦(5) _____⟧ muscles are spared']}]

# Flashcards that test exactly the same fact as a question (cut on request)
FCDROP = [('_____ aphasia:\n_____ (Fluent or Non fluent)\nComprehension: _____\nRepetition: _____', 'Global aphasia:\nNon fluent\nComprehension: impaired\nRepetition: impaired'), ('_____ aphasia:\n_____ (Fluent or Non fluent)\nComprehension: _____\nRepetition: _____ (card 2)', 'Conduction aphasia:\nFluent\nComprehension: intact\nRepetition: impaired'), ('Global aphasia typically occurs with _____ strokes including both the inferior and superior divisions', 'Global aphasia typically occurs with MCA strokes including both the inferior and superior divisions'), ("_____ hemisphere roles:\nProsody (emotional content of speech)\nVisuospatial analysis and spatial attention\nArithmetic: Estimations of quantitiy, lining up columns of numbers\nMusical ability: Emotional aspects of music\nSense of direction: Finding one's way by spatial orientation", "Non-dominant hemisphere roles:\nProsody (emotional content of speech)\nVisuospatial analysis and spatial attention\nArithmetic: Estimations of quantitiy, lining up columns of numbers\nMusical ability: Emotional aspects of music\nSense of direction: Finding one's way by spatial orientation"), ('_____: verbal apraxia', 'Aphemia: verbal apraxia'), ('_____: abnormality in attention and awareness with regards to visual, somatosensory, and auditory stimuli when these individual modalities are otherwise intact', 'Neglect: abnormality in attention and awareness with regards to visual, somatosensory, and auditory stimuli when these individual modalities are otherwise intact'), ('Cerebellum _____ functions: _____', 'Cerebellum lateral hemisphere functions: motor planning for extremities'), ('Lateral hemisphere motor pathways influenced: _____ tract', 'Lateral hemisphere motor pathways influenced: lateral corticospinal tract'), ('_____ function: _____', 'Intermediate hemisphere function: distal limb coordination'), ('Intermediate hemisphere motor pathways influenced: _____', 'Intermediate hemisphere motor pathways influenced: lateral corticospinal tract and rubrospinal tract'), ('_____ functions: _____', 'Vermis and flocculonodular lobe functions: proximal limb and trunk coordination; balance and vestibuloocular reflexes'), ('Vermis and flocculonodular lobe motor pathways influenced: _____', 'Vermis and flocculonodular lobe motor pathways influenced: anterior corticospinal tract, reticulospinal tract, vestibulospinal tract, tectospinal tract, and medial longitudinal fasciculus'), ('Astrocytomas are usually found in _____', 'Astrocytomas are usually found in cerebellar hemispheres'), ('Medulloblastomas often spread through the _____', 'Medulloblastomas often spread through the CSF tract'), ('_____:\nAutosomal _____\nAtaxia, dysarthria, intention tremor', 'Cerebello-olivary degeneration:\nAutosomal dominant\nAtaxia, dysarthria, intention tremor'), ('Sudden onset: think _____ (aquired disease or causative factor)', 'Sudden onset: think stroke'), ("_____ onset: think wernicke's encephalopathy, autoimmune, parainfectious or infectious, or toxic disorder", "Acute onset: think wernicke's encephalopathy, autoimmune, parainfectious or infectious, or toxic disorder"), ('In the mid-medulla the cerebellum is supplied by _____', 'In the mid-medulla the cerebellum is supplied by PICA'), ('In the rostral medulla the cerebellum is supplied by _____', 'In the rostral medulla the cerebellum is supplied by PICA and AICA'), ('In the mid pons the cerebellum is supplied by _____', 'In the mid pons the cerebellum is supplied by AICA and SCA'), ('In the rostral pons the cerebellum is supplied by _____', 'In the rostral pons the cerebellum is supplied by SCA'), ('Action tremors:\nGoal directed: _____\nPostural:\nSymmetrical at onset: _____\nAsymmetrical at onset: _____', 'Action tremors:\nGoal directed: Intention\nPostural:\nSymmetrical at onset: Physiologic\nAsymmetrical at onset: Essential'), ('Frequency of physiological tremors: _____ Hz', 'Frequency of physiological tremors: 8-13 Hz'), ('Frequency of essential tremors: _____ Hz', 'Frequency of essential tremors: 4-8 Hz'), ('Frequency of dystonic tremors: _____ Hz', 'Frequency of dystonic tremors: >7 Hz'), ('Frequency of orthostatic tremors: _____ Hz', 'Frequency of orthostatic tremors: 14-16 Hz'), ('Frequency of palatal tremors: _____ Hz', 'Frequency of palatal tremors: 0.5-5 Hz'), ('Frequency of Holmes/Rubral tremors: _____ Hz', 'Frequency of Holmes/Rubral tremors: 2-4 Hz'), ('_____ tremor: relatively slow, irregular, and sometimes jerky movement; focal, mainly postural/kinetic and not seen during complete rest', 'Dystonic tremor: relatively slow, irregular, and sometimes jerky movement; focal, mainly postural/kinetic and not seen during complete rest'), ('_____ tremor: a subjective feeling of unsteadiness during quiet standing and cease immediately on walking', 'Orthostatic tremor: a subjective feeling of unsteadiness during quiet standing and cease immediately on walking'), ('_____ tremor: rhythmic movements of the soft palate that persists during sleep and may extend to the face and proximal upper extremities', 'Palatal tremor: rhythmic movements of the soft palate that persists during sleep and may extend to the face and proximal upper extremities'), ('_____ tremor: rest, postural, and intention tremor that is typically low amplitude at rest, but it becomes more violent as soon as the limbs are abducted slightly or attempts are made to hold a posture or perform a movement', 'Holmes/Rubral tremor: rest, postural, and intention tremor that is typically low amplitude at rest, but it becomes more violent as soon as the limbs are abducted slightly or attempts are made to hold a posture or perform a movement'), ('Essential tremor is _____, Dystonic tremor is _____', 'Essential tremor is regular, Dystonic tremor is irregular'), ('The _____cerebellum is responsible for regulation of muscle tone and coordination of skilled voluntary movement', 'The spinocerebellum is responsible for regulation of muscle tone and coordination of skilled voluntary movement'), ('The _____cerebellum is responsible for planning, modulation of voluntary activity, and storage of procedural memories', 'The cerebrocerebellum is responsible for planning, modulation of voluntary activity, and storage of procedural memories'), ('The _____cerebellum is responsible for maintence of balance and control of eye movements', 'The vestibulocerebellum is responsible for maintence of balance and control of eye movements'), ('Degeneration in Friedreich Ataxia involves the _____, _____, and _____', 'Degeneration in Friedreich Ataxia involves the spinocerebellar pathways, dorsal columns, and peripheral sensory pathways')]
FCIMG2Q = {"Which artery supplies the cerebellum at each brainstem level?": [
  "In the mid-medulla the cerebellum is supplied by _____", "In the rostral medulla the cerebellum is supplied by _____",
  "In the mid pons the cerebellum is supplied by _____", "In the rostral pons the cerebellum is supplied by _____"]}
