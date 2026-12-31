"""Build topic-specific animated illustrations for the expanded study notes.

Run from the repository root. Existing note text and unrelated figures are kept.
"""
from pathlib import Path
from html import escape
import re
from generate_note_diagrams import icon, path, circle, rect
from analogy_scenes import motif

ROOT = Path(__file__).resolve().parents[1]

# Each composition names its layout and the objects that explain the topic.
# The object positions are resolved separately for desktop and narrow screens.
SCENES = """
@Bones
axial-and-appendicular-skeleton|split|frame:Central frame|beam:Limbs|bracket:Attachment
bone-builders-and-recyclers|compare|clot:Old bone|polish:Osteoclast|repair:Osteoblast
compact-and-spongy-bone|zoom|beam:Compact shell|frame:Spongy struts|cushion:Marrow spaces
flat-and-irregular-bones|compare|plate:Flat bone|bracket:Irregular bone|shield:Protection
from-fracture-to-remodeling|steps|clot:Clot|frame:Callus|polish:Remodeling
hinge-and-ball-joints|compare|hinge:Hinge|pulley:Pivot|glide:Glide
long-and-short-bones|split|beam:Long bone|block:Short bone|lever:Leverage
mechanical-load-and-bone|cycle|lever:Loading|frame:Adaptation|polish:Remodeling
synovial-joint-parts|zoom|hinge:Joint space|cushion:Cartilage|vessel:Capsule
the-periosteum|zoom|beam:Bone surface|sheet:Periosteum|rope:Tendon
the-soft-callus|steps|clot:Fracture gap|frame:Soft callus|repair:Bony callus
what-bones-store|branch|block:Bone|volume:Minerals|bloodcell:Blood cells
@Cardiovascular
diffusion-across-capillaries|split|vessel:Capillary|diffusion:Exchange|cushion:Tissue
fluid-and-lymph-return|branch|vessel:Capillary|diffusion:Tissue fluid|hose:Lymph return
resistance-and-blood-flow|compare|hose:Wide vessel|vessel:Narrow vessel|flow:Resistance
systolic-and-diastolic-pressure|wave|pumpheart:Contraction|signal:Pressure peak|vessel:Relaxation
the-smallest-arteries-and-veins|branch|hose:Arteriole|diffusion:Capillary bed|vessel:Venule
the-two-circulation-loops|cycle|pumpheart:Heart|lungs:Pulmonary loop|vessel:Systemic loop
the-vessel-wall|zoom|tube:Vessel lumen|smooth:Muscle wall|rope:Outer support
vessel-direction-and-oxygen|split|pumpheart:Heart|hose:Artery away|vessel:Vein toward
why-the-left-ventricle-is-thick|compare|pumpheart:Right ventricle|heart:Left ventricle|muscle:Muscle wall
why-veins-have-valves|steps|vessel:Vein|gate:One-way valve|flow:Return flow
@Cells
atp-as-usable-energy|branch|power:ATP supply|pump:Cell transport|muscle:Movement
chromatin-and-chromosomes|zoom|rope:DNA thread|cell:Chromatin|block:Packed chromosome
diffusion-without-a-pump|split|diffusion:High concentration|membrane:Membrane|diffusion:Lower concentration
endoplasmic-reticulum|compare|sheet:Smooth ER|frame:Rough ER|vesicles:Transport vesicles
from-dna-to-messenger-rna|steps|recipe:DNA template|rope:RNA copy|letter:Message
from-messenger-rna-to-protein|steps|recipe:mRNA codons|chef:Protein assembly|rope:Protein chain
membrane-proteins|zoom|membrane:Lipid layer|gate:Channel|sensor:Receptor
osmosis-and-water-movement|split|diffusion:Water|membrane:Selective barrier|volume:Solute side
ribosomes-and-protein-building|steps|recipe:mRNA|chef:Ribosome|rope:Protein
sorting-cell-proteins|branch|golgi:Golgi stacks|parcel:Vesicle|vesicles:Destinations
the-inner-mitochondrial-membrane|zoom|power:Mitochondrion|sheet:Cristae|pump:ATP production
the-nuclear-envelope|zoom|cell:Nucleus|membrane:Double envelope|gate:Nuclear pore
the-phospholipid-bilayer|zoom|membrane:Bilayer|nodes:Heads and tails|gate:Membrane protein
vesicles-at-the-cell-surface|steps|vesicles:Vesicle|gate:Membrane fusion|diffusion:Release
@Heart
filling-and-ejection|cycle|vessel:Filling|pumpheart:Contraction|flow:Ejection
following-blood-through-the-heart|steps|pumpheart:Right heart|lungs:Lungs|heart:Left heart
heart-sounds-and-valve-closure|wave|gate:AV closure|signal:First sound|heart:Semilunar closure
pulmonary-and-systemic-vessels|branch|heart:Heart|lungs:Pulmonary vessels|vessel:Aorta
signals-through-the-ventricles|branch|signal:His bundle|branches:Bundle branches|sensor:Purkinje fibers
the-atrioventricular-valves|split|gate:Tricuspid valve|pumpheart:Heart chambers|gate:Mitral valve
the-av-node-delay|steps|signal:SA node|switch:AV delay|signal:Ventricle signal
the-semilunar-valves|compare|gate:Aortic valve|heart:Ventricles|gate:Pulmonary valve
@Lungs
bronchi-and-bronchioles|branch|tube:Trachea|branches:Bronchi|alveoli:Air sacs
hemoglobin-carries-oxygen|steps|alveoli:Oxygen in lungs|bloodcell:Red blood cell|vessel:Tissue delivery
mucus-and-airway-cilia|steps|sheet:Mucus layer|flow:Cilia sweep|tube:Throat
oxygen-unloading-in-tissues|split|bloodcell:Hemoglobin|diffusion:Oxygen release|cushion:Active tissue
pleural-fluid|zoom|sheet:Pleural layer|flow:Fluid film|sheet:Opposite layer
quiet-exhalation|cycle|lungs:Expanded lungs|bellows:Elastic recoil|flow:Air out
the-diaphragm-at-rest-and-work|compare|bellows:Relaxed dome|lungs:Chest space|flow:Air movement
two-pleural-membranes|zoom|lungs:Visceral pleura|sheet:Pleural space|frame:Parietal pleura
@Muscles
biceps-and-triceps|split|muscle:Biceps pull|hinge:Elbow joint|tug:Triceps pull
calcium-and-muscle-fibers|steps|signal:Calcium release|gate:Binding sites open|filaments:Cross-bridges
cardiac-and-smooth-muscle|compare|cardiac:Cardiac fibers|smooth:Smooth fibers|heart:Heart wall
levers-at-a-joint|zoom|beam:Bone lever|lever:Joint pivot|rope:Tendon pull
muscles-that-work-together|split|muscle:Prime mover|tug:Synergist|hinge:Joint stability
recruiting-motor-units|branch|neuron:Motor neuron|branches:Axon branches|muscle:Muscle fibers
skeletal-muscle-fibers|zoom|muscle:Muscle bundle|filaments:Fiber structure|signal:Motor signal
sliding-filaments|steps|filaments:Actin and myosin|tug:Myosin pull|glide:Sliding
small-and-large-motor-units|compare|neuron:Small unit|branches:Many branches|muscle:More fibers
tendons-transfer-pulling-force|steps|muscle:Muscle tension|rope:Tendon|beam:Bone movement
@Nerves
an-action-potential-begins|wave|switch:Threshold|signal:Voltage rise|tube:Axon
cells-that-make-myelin|split|cable:Schwann cell|myelin:Myelin wrapping|branches:Oligodendrocyte
dendrites-and-axons|branch|branches:Dendrites|neuron:Cell body|cable:Axon
excitation-and-inhibition|compare|signal:Excitation|switch:Receptor|gate:Inhibition
neurotransmitter-release|steps|signal:Terminal signal|vesicles:Release|gate:Receptors
nodes-of-ranvier|zoom|cable:Myelin segment|nodes:Node gap|signal:Renewed signal
sensory-and-motor-pathways|branch|sensor:Sensory input|neuron:Spinal circuit|muscle:Motor output
the-neuron-cell-body|zoom|branches:Incoming signals|cell:Cell body|cable:Axon
the-resting-membrane-voltage|split|membrane:Cell membrane|diffusion:Ion gradients|signal:Voltage difference
the-withdrawal-reflex|steps|sensor:Stimulus|neuron:Spinal circuit|muscle:Withdrawal
@Respiratory
airway-resistance|compare|tube:Wide airway|vessel:Narrow airway|flow:Airflow
many-small-air-sacs|branch|tube:Airway|branches:Branches|alveoli:Alveoli
muscles-between-the-ribs|zoom|frame:Ribs|muscle:Intercostals|bellows:Chest expansion
oxygen-and-carbon-dioxide-diffusion|split|alveoli:Alveolar air|diffusion:Gas movement|bloodcell:Capillary blood
pressure-during-exhalation|steps|bellows:Elastic recoil|signal:Pressure rises|flow:Air out
pressure-during-inhalation|steps|bellows:Chest expands|signal:Pressure falls|flow:Air in
residual-volume|zoom|volume:Air volume|volume-r:Residual air|lungs:After exhalation
surfactant-and-air-sacs|zoom|alveoli:Air sacs|sheet:Surfactant film|cushion:Reduced tension
the-respiratory-membrane|zoom|alveoli:Alveolar wall|sheet:Thin barrier|vessel:Capillary wall
tidal-volume|wave|lungs:Normal breathing|volume-t:Tidal volume|volume:Air volume
@Skin
building-new-tissue|steps|frame:Repair scaffold|hose:New vessels|polish:Collagen remodeling
early-wound-repair|steps|clot:Clot|sensor:Immune response|repair:Repair begins
eccrine-sweat-glands|flow|gland:Sweat gland|tube: sweat duct|diffusion:Evaporation
epidermal-cells-and-renewal|flow|cell:Basal cells|layers:Cell maturation|sheet:Surface shedding
inside-the-dermis|zoom|sheet:Papillary layer|rope:Collagen fibers|vessel:Blood vessels
light-touch-and-deep-pressure|compare|sensor:Light touch|layers:Skin depth|cushion:Deep pressure
skin-and-vitamin-d|steps|lamp:UVB light|layers:Skin reaction|pump:Further processing
skin-blood-flow-and-temperature|compare|vessel:Narrow vessel|thermostat:Temperature|hose:Wider vessel
temperature-and-pain-endings|branch|layers:Skin|sensor:Nerve endings|neuron:Sensory signal
the-skin-barrier|zoom|wall:Cells and lipids|shield:Barrier|diffusion:Water loss slowed
the-tissue-beneath-the-skin|zoom|layers:Skin|cushion:Fat tissue|rope:Loose tissue
"""

# Labels used in the scenes are drawn from original schematic pictograms.
EXTRA = {
    "nodes": lambda: path("M15 30 H105 M15 60 H105", "#aaa", 3) + "".join(circle(x,y,5,"#777") for x in range(20,105,12) for y in (30,60)),
    "myelin": lambda: path("M10 45 H110", "#aaa", 5) + "".join(rect(x,30,24,30,"#666",10) for x in (15,48,81)),
    "volume-r": lambda: rect(36,12,48,67,"#444",8) + rect(39,60,42,16,"#999",3),
    "volume-t": lambda: rect(36,12,48,67,"#444",8) + rect(39,39,42,14,"#999",3),
}
MOTIFS = {"rope", "sheet", "frame", "cable", "wall", "letter", "parcel", "lamp",
          "lever", "volume", "switch", "bellows", "branches"}


def art(kind):
    if kind in EXTRA:
        return EXTRA[kind]()
    if kind in MOTIFS:
        return motif(kind, icon)
    return icon(kind)


def scenes():
    subject = ""
    result = {}
    for line in SCENES.strip().splitlines():
        if line.startswith("@"):
            subject = line[1:].lower()
            continue
        slug, layout, *items = line.split("|")
        nodes = [tuple(part.strip() for part in item.split(":", 1)) for item in items]
        result[f"{subject}-{slug}"] = (layout, nodes)
    return result


POSITIONS = {
    # x, y and scale in the desktop canvas.
    "steps": [(65, 68, 1.25), (325, 68, 1.25), (585, 68, 1.25)],
    "flow": [(48, 100, 1.15), (325, 46, 1.4), (596, 100, 1.15)],
    "split": [(40, 84, 1.2), (333, 58, 1.35), (605, 84, 1.2)],
    "compare": [(55, 62, 1.2), (325, 62, 1.2), (595, 62, 1.2)],
    "zoom": [(40, 59, 1.65), (350, 82, 1.1), (585, 82, 1.1)],
    "branch": [(45, 87, 1.35), (380, 42, 1.15), (585, 133, 1.05)],
    "cycle": [(60, 99, 1.15), (333, 40, 1.35), (605, 99, 1.15)],
    "wave": [(50, 112, 1.05), (325, 43, 1.4), (600, 112, 1.05)],
}

def draw(title, layout, nodes, mobile=False):
    width, height = (380, 390) if mobile else (800, 300)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
           f'<title id="title">{escape(title)}</title>',
           f'<desc id="desc">{escape(", ".join(label for _, label in nodes))}. Simplified study illustration.</desc>',
           """<style>
           .part { transform-box:fill-box; transform-origin:center; animation: pulse 4s ease-in-out infinite; }
           .spark { animation: none; }
           @keyframes pulse { 0%,100% { opacity:.84 } 45% { opacity:1 } }
           @media (prefers-reduced-motion: reduce) { .part { animation:none } .spark { display:none } }
           </style>""",
           f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="13" fill="#262626" stroke="#777" stroke-width="2"/>']
    if mobile:
        # A vertical reading order keeps labels legible on small screens.
        positions = [(20, 48 + i * 105, 1) for i in range(len(nodes))]
        out.append('<text x="18" y="27" fill="#eee" font-family="system-ui" font-size="16" font-weight="600">Study illustration</text>')
        centers = [(x+60*s, y+38*s) for x,y,s in positions]
    else:
        positions = POSITIONS[layout]
        out.append(f'<text x="36" y="35" fill="#eee" font-family="system-ui" font-size="21" font-weight="600">{escape(title)}</text>')
        centers = [(x+60*s,y+40*s) for x,y,s in positions]
    routes = []
    if layout == "compare":
        # Comparisons have separate lanes and no implied flow between them.
        pass
    elif not mobile and layout == "branch":
        a,b,c = centers
        routes = [f"M{a[0]} {a[1]} Q{(a[0]+b[0])/2} {b[1]} {b[0]} {b[1]}",
                  f"M{a[0]} {a[1]} Q{(a[0]+c[0])/2} {c[1]} {c[0]} {c[1]}"]
    else:
        for (x,y),(u,v) in zip(centers,centers[1:]):
            routes.append(f"M{x} {y} Q{(x+u)/2} {y if mobile else min(y,v)-16} {u} {v}")
        if layout == "cycle" and not mobile:
            x,y = centers[-1]; u,v = centers[0]
            routes.append(f"M{x} {y} Q400 244 {u} {v}")
    for i, route in enumerate(routes):
        out.append(path(route, "#666", 2))
        out.append(f'<circle class="spark" r="4" fill="#eee"><animateMotion dur="{4+i}s" begin="-{i*1.3}s" repeatCount="indefinite" path="{route}"/></circle>')
    for i, ((kind, label), (x,y,scale)) in enumerate(zip(nodes,positions)):
        if layout in ("compare", "zoom"):
            if mobile:
                out.append(rect(12,y-3,352,94,"#303030",8))
            else:
                out.append(rect(x-13,y-10,120*scale+26,90*scale+39,"#303030",10))
        out.append(f'<g transform="translate({x} {y}) scale({scale})"><g class="part" style="animation-delay:-{i*.8}s">{art(kind)}</g></g>')
        if mobile:
            tx, ty, anchor = 153, y+48, "start"
        else:
            tx, ty, anchor = x+60*scale, y+90*scale+19, "middle"
        out.append(f'<text x="{tx}" y="{ty}" text-anchor="{anchor}" fill="#e4e4e4" font-family="system-ui" font-size="{15 if mobile else 16}">{escape(label)}</text>')
        if layout == "compare":
            cx,cy = centers[i]
            out.append(f'<circle class="spark" cx="{cx}" cy="{cy}" r="33" fill="none" stroke="#ddd" stroke-width="2" opacity="0"><animate attributeName="opacity" values="0;0;0.65;0;0" dur="4s" begin="-{i*1.3}s" repeatCount="indefinite"/></circle>')
    out.append("</svg>\n")
    return "".join(out)


def main():
    mapping = scenes()
    notes = ROOT / "src/content/notes"
    targets = {p.stem: p for p in notes.glob("*.md") if '"study notes"' in p.read_text(encoding="utf-8-sig")}
    if mapping.keys() != targets.keys():
        raise ValueError(f"Missing scenes: {targets.keys()-mapping.keys()}; missing notes: {mapping.keys()-targets.keys()}")
    for slug, (layout, nodes) in mapping.items():
        note = targets[slug]
        content = note.read_text(encoding="utf-8-sig")
        title = re.search(r'^title: "(.*)"', content, re.M).group(1)
        subject = re.search(r'^subject: "(.*)"', content, re.M).group(1).lower()
        folder = ROOT / "public/assets/notes" / subject
        folder.mkdir(parents=True, exist_ok=True)
        for mobile in (False, True):
            suffix = ".mobile.svg" if mobile else ".svg"
            (folder / (slug + suffix)).write_text(draw(title, layout, nodes, mobile), encoding="utf-8")
        image = f"/assets/notes/{subject}/{slug}"
        figure = f'<figure class="note-figure">\n  <picture>\n    <source media="(max-width: 520px)" srcset="{image}.mobile.svg" />\n    <img src="{image}.svg" alt="{escape(title, quote=True)} — animated study illustration" width="800" height="300" />\n  </picture>\n  <figcaption>Simplified illustration of {escape(title.lower())}.</figcaption>\n</figure>\n\n'
        if '<figure class="note-figure">' not in content:
            match = re.match(r'\A---\n.*?\n---\n', content, re.S)
            if not match:
                raise ValueError(note)
            content = content[:match.end()] + "\n" + figure + content[match.end():].lstrip()
            note.write_text(content, encoding="utf-8")
        elif f'src="{image}.svg"' in content and 'width="800" height="285"' in content:
            note.write_text(content.replace('width="800" height="285"', 'width="800" height="300"'), encoding="utf-8")
    print(f"Created {len(mapping)*2} SVGs for {len(mapping)} notes.")


if __name__ == "__main__":
    main()
