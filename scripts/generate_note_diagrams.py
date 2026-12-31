"""Generate the original, schematic illustrations used by the study notes."""
from pathlib import Path
from html import escape
from analogy_scenes import render_scene, SCENES
from study_note_data import TOPICS

ROOT = Path(__file__).resolve().parents[1] / "public/assets/notes"
INK = "#313131"
TEAL = "#656565"
BLUE = "#656565"
CORAL = "#757575"
GOLD = "#898989"


def rect(x, y, w, h, fill, r=8, stroke="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


def circle(x, y, r, fill, stroke="none"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


def path(d, color=INK, width=3, fill="none"):
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'


def label(x, y, value, size=17, color=INK):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="system-ui, sans-serif" font-size="{size}" fill="{color}">{escape(value)}</text>'


def arrow(x, y, dx=32, color=TEAL):
    return path(f"M{x} {y} h{dx} m-8 -7 l8 7 -8 7", color)


def icon(kind):
    # Each pictogram is drawn in a 120 by 90 coordinate space.
    if kind == "signal":
        return path("M12 49 H38 L48 21 L60 70 L72 31 L81 49 H108", BLUE, 4) + circle(38, 49, 4, GOLD)
    if kind == "myelin":
        return path("M10 45 H110", BLUE, 4) + "".join(rect(x, 32, 22, 26, "#d6d6d6", 9, TEAL) for x in (16, 49, 82))
    if kind == "nodes":
        return "".join(rect(x, 31, 32, 28, "#d6d6d6", 8, BLUE) for x in (12, 44, 76)) + circle(46, 45, 4, INK) + circle(78, 45, 4, INK)
    if kind == "flow":
        return path("M12 28 H108 M12 62 H108", BLUE, 3) + arrow(25, 45, 65)
    if kind == "vesicles":
        return "".join(circle(x, y, r, "#e7e7e7", BLUE) + circle(x, y, 2, INK) for x,y,r in [(34,38,13),(63,57,15),(86,31,11)])
    if kind == "golgi":
        return "".join(path(f"M22 {23+i*11} Q58 {43+i*8} 97 {23+i*11}", BLUE, 5) for i in range(4)) + circle(105, 61, 5, TEAL)
    if kind == "bloodcell":
        return circle(60, 45, 27, "#d6d6d6", CORAL) + circle(60, 45, 15, "#eeeeee", CORAL)
    if kind == "tube":
        return path("M49 13 V74 M71 13 V74", BLUE, 5) + path("M49 24 H71 M49 36 H71 M49 48 H71 M49 60 H71", TEAL, 2)
    if kind == "branch":
        return path("M60 12 V40 L28 67 M60 40 L92 67 M28 67 L15 79 M28 67 L40 79 M92 67 L80 79 M92 67 L106 79", BLUE, 5)
    if kind == "tendon":
        return path("M15 45 Q36 18 55 41 L82 41 Q93 25 105 30 L105 60 Q93 65 82 49 H55 Q36 72 15 45 Z", BLUE, 3, "#e7e7e7") + path("M55 45 H83", TEAL, 4)
    if kind == "gland":
        return path("M58 12 V39 Q28 43 34 64 Q43 82 64 70 Q84 58 65 47 Q45 37 44 59 Q47 73 62 61", BLUE, 5) + arrow(68, 18, 22)
    if kind == "gate":
        return rect(14, 18, 92, 58, "#e7e7e7") + rect(45, 23, 30, 53, "#fff", 3, BLUE) + arrow(27, 50, 60)
    if kind == "turnstile":
        return rect(24, 30, 72, 40, "#e7e7e7") + circle(60, 43, 9, TEAL) + path("M60 43 l-26 14 M60 43 l26 14 M60 43 v28", BLUE, 5)
    if kind == "diffusion":
        return "".join(circle(x, y, 5, BLUE) for x, y in [(26,30),(34,43),(22,52),(40,60),(48,34),(57,48),(73,29),(87,47),(99,60)]) + arrow(48, 75, 42)
    if kind == "pump":
        return path("M15 70 H40 V52 H70 V25 H104", BLUE, 9) + circle(53, 52, 15, "#dadada", GOLD) + arrow(72, 25, 28)
    if kind == "layers":
        return rect(13, 18, 94, 14, CORAL, 3) + rect(13, 34, 94, 22, "#c1c1c1", 3) + rect(13, 58, 94, 20, "#d6d6d6", 3) + circle(35, 45, 4, BLUE) + circle(77, 45, 4, BLUE)
    if kind == "shield":
        return path("M60 12 L98 25 V47 Q94 68 60 82 Q26 68 22 47 V25 Z", BLUE, 3, "#e7e7e7") + path("M44 45 l12 12 23 -27", TEAL, 5)
    if kind == "thermostat":
        return rect(47, 12, 26, 53, "#fff", 13, CORAL) + circle(60, 66, 15, CORAL) + path("M60 29 V65", CORAL, 6) + path("M78 25 h13 M78 40 h9", GOLD)
    if kind == "sensor":
        return circle(60, 45, 10, TEAL) + path("M42 28 Q25 45 42 62 M78 28 Q95 45 78 62 M33 17 Q4 45 33 73 M87 17 Q116 45 87 73", BLUE)
    if kind == "cushion":
        return rect(14, 22, 92, 53, "#d6d6d6") + "".join(circle(x,y,8,"#f0f0f0",GOLD) for x in (32,60,88) for y in (37,60))
    if kind == "beam":
        return path("M19 61 L99 27", BLUE, 12) + path("M52 74 L63 52 L75 74 Z", TEAL, 2, "#dcdcdc")
    if kind == "block":
        return rect(27, 28, 66, 47, "#dcdcdc", 4, TEAL) + rect(35, 19, 20, 10, "#dcdcdc", 3, TEAL) + rect(65, 19, 20, 10, "#dcdcdc", 3, TEAL)
    if kind == "plate":
        return path("M15 59 Q60 19 105 59 L100 70 Q60 36 20 70 Z", BLUE, 3, "#e7e7e7")
    if kind == "bracket":
        return path("M25 19 V72 H97 V55 H45 V19 Z", BLUE, 3, "#e7e7e7") + circle(35, 32, 4, "#fff", BLUE) + circle(82, 63, 4, "#fff", BLUE)
    if kind == "pulley":
        return circle(60, 44, 23, "#e7e7e7", BLUE) + circle(60, 44, 7, TEAL) + path("M37 75 V44 A23 23 0 0 1 83 44 V75", GOLD, 5)
    if kind == "clot":
        return path("M13 40 H43 L53 65 H67 L77 40 H107", BLUE, 4) + path("M43 40 Q60 24 77 40 L67 58 H53 Z", CORAL, 2, "#c0c0c0")
    if kind == "frame":
        return path("M18 67 H102 M29 67 V25 H91 V67 M29 42 H91 M45 25 V67 M75 25 V67", GOLD, 5)
    if kind == "repair":
        return rect(16, 34, 88, 35, "#e7e7e7") + rect(42, 34, 36, 35, "#dcdcdc", 3, TEAL) + path("M42 51 H78", TEAL, 2)
    if kind == "polish":
        return rect(16, 39, 88, 30, "#dcdcdc", 5, TEAL) + path("M75 15 v14 M68 22 h14 M94 25 v10 M89 30 h10", GOLD)
    if kind == "bellows":
        return path("M16 26 L88 20 L103 43 L88 69 L16 63 Z", BLUE, 3, "#e7e7e7") + path("M26 29 l10 31 10 -34 10 35 10 -38 10 39 10 -40", TEAL) + arrow(91, 45, 20)
    if kind == "market":
        return rect(16, 34, 88, 40, "#e7e7e7") + path("M13 34 L24 19 H96 L107 34 Z", BLUE, 3, "#dcdcdc") + circle(43, 51, 7, CORAL) + circle(76, 51, 7, TEAL)
    if kind == "pumpheart":
        return rect(20, 20, 36, 50, "#e7e7e7", 12, BLUE) + rect(64, 20, 36, 50, "#d8d8d8", 12, CORAL) + arrow(27, 45, 21, BLUE) + arrow(70, 45, 21, CORAL)
    if kind == "hose":
        return path("M15 64 H39 Q60 64 60 42 V27 H91", BLUE, 13) + path("M15 64 H39 Q60 64 60 42 V27 H91", "#bebebe", 5) + arrow(91, 27, 18)
    if kind == "vessel":
        return rect(14, 25, 92, 40, "#d8d8d8", 15, CORAL) + rect(14, 36, 92, 18, "#fff", 8) + arrow(32, 45, 50, CORAL)
    if kind == "recipe":
        return rect(26, 13, 68, 64, "#f5f5f5", 5, GOLD) + path("M40 30 H79 M40 41 H79 M40 52 H68", GOLD)
    if kind == "chef":
        return rect(36, 38, 48, 37, "#e7e7e7", 8, BLUE) + circle(60, 28, 13, "#d6d6d6") + path("M38 20 Q42 7 53 14 Q61 3 70 14 Q84 8 84 23 H38 Z", BLUE, 2, "#fff")
    if kind == "power":
        return rect(16, 34, 88, 40, "#e7e7e7", 5, BLUE) + rect(35, 13, 14, 34, "#dcdcdc", 3, TEAL) + path("M71 24 l-10 22 h13 l-8 19 24 -28 H75 l8 -13 Z", GOLD, 2, "#d6d6d6")
    if kind == "muscle":
        return path("M14 45 Q37 15 60 37 Q83 15 106 45 Q83 75 60 53 Q37 75 14 45 Z", CORAL, 3, "#d8d8d8") + path("M28 45 H92 M39 36 H81 M39 54 H81", CORAL, 2)
    if kind == "filaments":
        return path("M12 26 H76 M44 63 H108", BLUE, 5) + path("M38 63 l8 -16 8 16 M60 63 l8 -16 8 16", CORAL, 4) + arrow(74, 26, 34)
    if kind == "tug":
        return path("M15 45 H105", GOLD, 6) + circle(30, 45, 10, BLUE) + circle(90, 45, 10, CORAL) + path("M45 25 H16 m8 -7 l-8 7 8 7 M75 65 H104 m-8 -7 l8 7 -8 7", TEAL)
    if kind == "volume":
        return rect(37, 10, 46, 70, "#fff", 7, BLUE) + rect(39, 48, 42, 30, "#bebebe", 4) + path("M38 32 H82 M38 48 H82 M38 64 H82", BLUE, 2)
    if kind.startswith("volume-"):
        selected = {"volume-i": 0, "volume-t": 1, "volume-e": 2, "volume-r": 3}[kind]
        bands = [(12, 27), (39, 10), (49, 13), (62, 17)]
        return "".join(rect(41, y, 38, h, TEAL if i == selected else "#e7e7e7", 2, BLUE)
                       for i, (y,h) in enumerate(bands)) + arrow(17, bands[selected][0]+bands[selected][1]/2, 20)
    if kind == "neuron":
        return circle(37, 44, 13, "#dcdcdc", TEAL) + path("M25 38 l-12 -9 M24 46 l-13 6 M31 33 l-5 -13 M50 44 H99 l9 -9 M99 44 l9 10", BLUE, 3) + rect(57, 38, 15, 12, "#d6d6d6", 5, GOLD) + rect(76, 38, 15, 12, "#d6d6d6", 5, GOLD)
    if kind == "hinge":
        return rect(29, 20, 22, 52, "#e7e7e7", 4, BLUE) + rect(65, 20, 22, 52, "#e7e7e7", 4, BLUE) + circle(58, 46, 12, "#d6d6d6", GOLD) + path("M45 15 Q74 7 94 23 m-10 0 l10 0 -3 -9", TEAL)
    if kind == "glide":
        return rect(20, 29, 63, 18, "#e7e7e7", 5, BLUE) + rect(37, 50, 63, 18, "#dcdcdc", 5, TEAL) + arrow(50, 19, 30)
    if kind == "cell":
        return circle(60, 45, 32, "#e7e7e7", BLUE) + circle(55, 43, 13, "#dcdcdc", TEAL) + circle(78, 57, 5, CORAL) + circle(39, 57, 4, GOLD)
    if kind == "lungs":
        return path("M56 22 V41 L42 48 M64 22 V41 L78 48", BLUE, 5) + path("M49 31 Q24 37 20 66 Q33 79 51 65 Z M71 31 Q96 37 100 66 Q87 79 69 65 Z", CORAL, 3, "#d8d8d8")
    if kind == "heart":
        return path("M60 77 Q16 49 26 28 Q38 11 60 29 Q82 11 94 28 Q104 49 60 77 Z", CORAL, 3, "#d8d8d8") + path("M60 29 V66 M32 43 H87", CORAL, 2)
    if kind == "alveoli":
        return path("M60 12 V30 L42 41 M60 30 L78 41", BLUE, 5) + "".join(circle(x,y,12,"#d8d8d8",CORAL) for x,y in [(38,46),(57,48),(78,45),(47,65),(69,65),(87,61)])
    if kind == "membrane":
        return "".join(circle(x,y,5,"#bebebe",TEAL) + path(f"M{x} {y+5} v9", TEAL, 2) for x in range(20,103,13) for y in (25,56)) + rect(51, 22, 19, 40, "#e7e7e7", 6, BLUE) + arrow(54, 43, 11)
    if kind == "cardiac":
        return path("M15 50 Q36 24 58 45 L79 22 M58 45 Q80 32 105 51 M58 45 L78 72", CORAL, 10) + path("M32 35 l5 23 M47 33 l5 23 M77 39 l-3 21 M85 28 l8 10", INK, 2)
    if kind == "smooth":
        return "".join(path(f"M19 {y} Q44 {y-16} 61 {y} Q83 {y+16} 101 {y} Q83 {y-16} 61 {y} Q44 {y+16} 19 {y} Z", TEAL, 2, "#dcdcdc") + circle(60,y,4,BLUE) for y in (26,46,66))
    return circle(60, 45, 24, "#dcdcdc", TEAL)


# Title, explanatory note, and panels with pictogram and biological label.
DIAGRAMS = {
    "cells/membrane-hero": ("The membrane as a gate", "The gate represents selective movement across the membrane.", [("gate","Simple diffusion"),("turnstile","Transport protein"),("membrane","Cell membrane"),("pump","Active transport")]),
    "cells/dna-to-protein-hero": ("From blueprint to product", "A recipe is copied and then used to assemble a product.", [("recipe","DNA blueprint"),("recipe","mRNA copy"),("chef","Protein assembly")]),
    "cells/mitochondria-hero": ("Mitochondria as power plants", "Mitochondria help transfer energy from nutrients to ATP.", [("power","Mitochondrion"),("pump","Energy transfer"),("muscle","Cell work")]),
    "bones/bone-shapes-hero": ("Bone shapes and their jobs", "The objects suggest functions; actual bones have more complex shapes.", [("beam","Long: lever"),("block","Short: support"),("plate","Flat: cover"),("bracket","Irregular: fit"),("pulley","Sesamoid: leverage")]),
    "bones/bone-healing-hero": ("Bone repair as rebuilding", "Repair progresses from an initial clot through callus formation and remodeling.", [("clot","Hematoma"),("frame","Soft callus"),("repair","Hard callus"),("polish","Remodeling")]),
    "bones/joint-types-hero": ("Ways joints move", "A fixed connection, a small glide and a hinge illustrate different mobility.", [("bracket","Fixed"),("glide","Small glide"),("hinge","Hinge")]),
    "cardiovascular/blood-pressure-hero": ("Pressure in a vessel", "Pressure changes as the heart contracts and relaxes.", [("hose","Systolic peak"),("vessel","Diastolic low")]),
    "cardiovascular/blood-vessels-hero": ("Vessels as delivery routes", "Wall structure and flow differ across the circulation.", [("hose","Artery"),("vessel","Vein"),("diffusion","Capillary exchange")]),
    "cardiovascular/heart-chambers-hero": ("The heart as a double pump", "The right side pumps to the lungs and the left side pumps to the body.", [("pumpheart","Right heart"),("lungs","Lungs"),("pumpheart","Left heart"),("vessel","Body tissues")]),
    "muscles/antagonistic-pairs-hero": ("Muscles as opposing teams", "Opposing muscles can produce opposite movements at a joint.", [("tug","Biceps / triceps"),("beam","Elbow lever")]),
    "muscles/contraction-hero": ("Sliding filaments", "Myosin pulls actin toward the center of the sarcomere.", [("filaments","Actin and myosin"),("tug","Repeated pulls")]),
    "muscles/muscle-types-hero": ("Three kinds of muscle", "These tissues differ in structure, location and control.", [("muscle","Skeletal"),("cardiac","Cardiac"),("smooth","Smooth")]),
    "respiratory/breathing-hero": ("Breathing as bellows", "The diaphragm changes chest volume during breathing.", [("bellows","Inhale: expand"),("bellows","Exhale: recoil")]),
    "respiratory/gas-exchange-hero": ("Gas exchange at a thin wall", "Oxygen moves into blood and carbon dioxide moves toward alveolar air.", [("alveoli","Alveolar air"),("diffusion","Thin barrier"),("vessel","Capillary blood")]),
    "respiratory/lung-volumes-hero": ("Lung volumes as a container", "The highlighted bands are schematic and are not to scale.", [("volume-i","Inspiratory reserve"),("volume-t","Tidal volume"),("volume-e","Expiratory reserve"),("volume-r","Residual air")]),
    "skin/skin-functions-hero": ("Skin as a protective wall", "Skin provides a barrier, sensation and temperature regulation.", [("shield","Protection"),("sensor","Sensation"),("thermostat","Temperature")]),
    "skin/skin-layers-hero": ("Skin as layered clothing", "The layers provide a barrier, support and cushioning.", [("plate","Epidermis"),("layers","Dermis"),("cushion","Hypodermis")]),
    "skin/wound-healing-hero": ("Wound repair as renovation", "Healing phases overlap as the wound closes and tissue remodels.", [("clot","Hemostasis"),("frame","Inflammation"),("repair","Proliferation"),("polish","Remodeling")]),
    "bones/bones-overview": ("The skeleton as a framework", "Bones provide support, protection and leverage.", [("beam","Support"),("shield","Protection"),("pulley","Leverage")]),
    "cardiovascular/cardiovascular-overview": ("Circulation as a delivery loop", "The heart drives blood through pulmonary and systemic circuits.", [("pumpheart","Heart"),("lungs","Lungs"),("vessel","Body vessels")]),
    "cells/cell-biology-fundamentals": ("A cell as a working unit", "The membrane encloses organelles that perform different jobs.", [("cell","Cell"),("gate","Membrane"),("power","Energy supply")]),
    "muscles/muscles-overview": ("Muscle as a pulling system", "Muscles generate tension that can move bones at joints.", [("muscle","Muscle"),("tug","Tension"),("hinge","Joint movement")]),
    "nerves/neuroscience-basics": ("Neurons as signal lines", "Neurons carry signals and communicate across synapses.", [("neuron","Neuron"),("sensor","Signal"),("neuron","Next neuron")]),
    "respiratory/respiratory-physiology": ("Breathing and gas exchange", "Air reaches the lungs, where gases exchange with blood.", [("bellows","Ventilation"),("lungs","Lungs"),("vessel","Blood")]),
    "skin/skin-layers-overview": ("Skin as layered protection", "The layers support barrier function and cushioning.", [("plate","Epidermis"),("layers","Dermis"),("cushion","Hypodermis")]),
}


for slug, subject, title, intro, process, analogy, question, answer, panels in TOPICS:
    DIAGRAMS[f"{subject.lower()}/{slug}"] = (title, intro, panels)


def main():
    for name, (title, description, panels) in DIAGRAMS.items():
        target = ROOT / (name + ".svg")
        target.parent.mkdir(parents=True, exist_ok=True)
        for mobile in (False, True):
            path = target.with_suffix(".mobile.svg") if mobile else target
            key = name.rsplit("/", 1)[-1]
            path.write_text(render_scene(key, title, description, mobile, icon), encoding="utf-8")


if __name__ == "__main__":
    main()
