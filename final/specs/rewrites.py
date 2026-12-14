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
