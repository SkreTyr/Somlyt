"""Illustrated analogy scenes. Coordinates are in a 720 by 210 drawing space."""
from html import escape
from textwrap import wrap

LIGHT = "#e4e4e4"
MID = "#a5a5a5"
EDGE = "#777"
FILL = "#414141"


def p(d, fill="none", stroke=LIGHT, width=3):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def c(x, y, r, fill=FILL, stroke=LIGHT):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


def r(x, y, w, h, fill=FILL, radius=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{MID}" stroke-width="2"/>'


def motif(name, medical_icon):
    """Draw familiar objects for the analogy, in a 120 by 90 space."""
    if name == "tree":
        return (p("M54 80 V47 L31 29 M65 80 V46 L88 25 M59 50 V19", stroke=MID, width=7)
                + p("M22 39 Q4 25 25 17 Q32 3 50 13 Q62 0 76 12 Q101 5 103 23 Q120 38 97 43 Z", FILL))
    if name == "cable":
        return (r(9, 32, 102, 25) + p("M10 45 H111", stroke=LIGHT)
                + "".join(r(x, 29, 20, 31, "#555") for x in (20, 48, 76)))
    if name == "desk":
        return p("M9 38 H111 L102 50 H18 Z M25 50 V77 M95 50 V77", FILL) + r(34, 24, 40, 12, "#555")
    if name == "letter":
        return r(22, 23, 76, 45, "#555") + p("M24 26 L60 49 L96 26 M24 65 L47 46 M96 65 L73 46")
    if name == "bell":
        return (r(26, 12, 68, 66) + c(60, 44, 21) + c(60, 44, 10, MID)
                + p("M15 30 Q7 44 15 58 M105 30 Q113 44 105 58", stroke=MID))
    if name == "lamp":
        return p("M37 44 Q19 25 40 14 Q60 0 80 14 Q101 25 83 44 L72 57 H48 Z", FILL) + p("M48 63 H72 M51 70 H69 M60 10 V3")
    if name == "door":
        return r(29, 8, 62, 73) + p("M36 16 L76 22 V76 L36 78 Z", "#555") + c(67, 49, 3, LIGHT)
    if name == "pump":
        return (r(22, 30, 76, 43) + r(35, 36, 48, 29, "#555") + p("M59 36 V11 H92 M52 11 H76", stroke=LIGHT, width=5)
                + p("M8 53 H22 M98 53 H112", stroke=MID, width=5))
    if name == "conductor":
        return (c(49, 18, 10) + p("M37 32 L28 65 H68 L61 32 Z M36 37 L17 48 M60 36 L83 27 L100 8", FILL)
                + p("M28 74 H78 M40 65 V74 M60 65 V74", stroke=MID))
    if name == "music":
        return r(18, 14, 84, 60) + p("M25 29 H95 M25 39 H95 M25 49 H95 M25 59 H95", stroke=EDGE, width=1) + c(45, 49, 5, LIGHT) + p("M50 49 V23") + c(73, 39, 5, LIGHT) + p("M78 39 V16")
    if name == "branches":
        return p("M60 82 V49 L35 28 L17 13 M60 49 L85 28 L104 13 M35 28 L20 37 M85 28 L101 37", stroke=LIGHT, width=7) + "".join(c(x,y,5) for x,y in ((17,13),(20,37),(104,13),(101,37)))
    if name == "sheet":
        return p("M10 31 Q35 15 60 29 T110 28 L110 49 Q85 65 60 49 T10 52 Z", FILL) + p("M14 40 Q38 25 60 39 T106 38", stroke=MID)
    if name == "seat":
        return p("M31 19 V55 Q31 65 43 65 H88 V51 H46 V19 Z", FILL) + p("M43 65 V78 M79 65 V78", stroke=MID)
    if name == "library":
        return (r(17, 13, 86, 65) + p("M20 43 H100 M20 72 H100", stroke=MID)
                + "".join(r(x,y,10,23,"#555",2) for y in (19,47) for x in (25,39,54,70,84)))
    if name == "book":
        return p("M12 19 Q36 12 60 25 Q84 12 108 19 V67 Q84 60 60 75 Q36 60 12 67 Z", FILL) + p("M60 25 V75 M22 32 L49 38 M71 38 L98 32 M22 43 L49 49 M71 49 L98 43", stroke=MID, width=2)
    if name == "parcel":
        return p("M22 30 L60 13 L98 30 V63 L60 80 L22 63 Z M22 30 L60 47 L98 30 M60 47 V80 M41 21 L80 38", FILL)
    if name == "turnstile":
        return r(24, 35, 22, 43) + c(46, 43, 6) + p("M46 43 L94 31 M46 43 L75 66 M46 43 L16 26", stroke=LIGHT, width=5)
    if name == "beam":
        return p("M10 30 L95 19 L111 30 L26 43 Z M26 43 V61 L111 48 V30 M10 30 V48 L26 61", FILL) + p("M34 48 L102 37", stroke=MID)
    if name == "road":
        return p("M11 70 L42 14 H83 L110 70 Z", FILL) + p("M61 65 V55 M61 45 V35 M61 25 V18", stroke=LIGHT)
    if name == "lever":
        return p("M35 71 L59 39 L83 71 Z", FILL) + p("M10 38 L110 25", stroke=LIGHT, width=8) + c(60, 34, 5)
    if name == "rope":
        return p("M10 48 Q25 29 40 48 T70 48 T100 48 L110 41", stroke=LIGHT, width=7) + p("M18 40 l10 12 M41 40 l10 12 M64 40 l10 12 M87 40 l10 12", stroke=EDGE, width=2)
    if name == "switch":
        return r(26, 17, 68, 57) + r(43, 28, 34, 32, "#555", 8) + p("M50 35 H70", stroke=LIGHT)
    if name == "grapes":
        return p("M59 24 Q62 11 77 8 M60 19 Q40 4 29 17 Q39 30 60 19", FILL) + "".join(c(x,y,10) for x,y in ((39,32),(58,32),(77,32),(48,48),(68,48),(86,48),(58,64),(76,64),(66,78)))
    if name == "syringe":
        return (r(35, 28, 62, 32) + r(14, 36, 25, 16, "#555")
                + p("M13 26 V62 M97 44 H114 M51 29 V37 M64 29 V37 M77 29 V37", stroke=LIGHT))
    if name == "bellows":
        return p("M12 26 L102 16 L112 44 L102 72 L12 62 Z", FILL) + p("M25 28 l9 34 10 -37 10 39 10 -42 10 44 10 -47 10 49 M112 44 H119", stroke=MID)
    if name == "hose":
        return p("M8 61 Q34 61 43 33 T76 30 Q89 55 111 33", stroke=MID, width=15) + p("M8 61 Q34 61 43 33 T76 30 Q89 55 111 33", stroke=FILL, width=9)
    if name == "house":
        return p("M15 38 L60 8 L105 38 V77 H15 Z", FILL) + r(49, 48, 22, 29) + r(24, 42, 17, 15) + r(79, 42, 17, 15)
    if name == "wall":
        return r(12, 20, 96, 56) + p("M13 38 H107 M13 57 H107 M39 20 V38 M76 20 V38 M28 38 V57 M62 38 V57 M91 38 V57 M44 57 V76 M80 57 V76", stroke=MID, width=2)
    if name == "coat":
        return p("M45 12 L28 19 L9 48 L25 57 L36 40 L32 79 H88 L84 40 L95 57 L111 48 L92 19 L75 12 Q60 26 45 12 Z M60 24 V78", FILL)
    if name == "cloth":
        return p("M12 25 Q39 14 61 28 T108 25 L101 69 Q77 78 57 63 T19 69 Z", FILL) + p("M24 35 Q42 26 60 38 T96 36 M24 47 Q42 38 60 50 T96 48", stroke=MID, width=2)
    if name == "lightbulbs":
        return "".join(c(x,35,13) + p(f"M{x-7} 48 l3 10 h8 l3 -10 M{x-5} 63 h10", stroke=MID) for x in (25,60,95)) + p("M25 71 H95 M60 63 V71", stroke=MID)
    if name == "sensor":
        return r(33, 6, 54, 77, "#555", 9) + r(39, 15, 42, 54, FILL) + c(60, 43, 10) + c(60, 43, 3, LIGHT)
    if name == "tool":
        return p("M18 69 L69 28 Q65 15 81 10 L79 23 L92 28 L104 18 Q107 36 87 40 L32 79 Z", FILL) + c(29,71,4)
    if name == "puzzle":
        return p("M15 27 H44 Q35 11 50 10 Q65 11 56 27 H81 V43 Q99 35 103 49 Q105 64 81 58 V77 H15 Z", FILL)
    if name == "puppet":
        return (p("M24 10 H96 M39 10 L43 36 M80 10 L77 36 M60 10 V27", stroke=MID, width=2)
                + c(60,35,8) + p("M53 45 H67 L72 61 H48 Z M49 47 L36 42 M70 47 L83 42 M53 61 L45 78 M66 61 L76 78", FILL))
    if name == "battery":
        return r(16, 28, 88, 37) + r(104, 38, 7, 17) + "".join(r(x,35,13,23,"#888",2) for x in (24,43,62,81))
    if name == "factory":
        return p("M12 75 V40 L38 25 V40 L63 25 V40 H86 V75 Z M88 75 V13 H103 V75 Z", FILL) + "".join(r(x,50,11,12) for x in (23,42,61))
    if name == "market":
        return p("M15 31 L25 14 H95 L105 31 Z M20 35 V76 H100 V35 M15 31 Q25 43 35 31 Q45 43 55 31 Q65 43 75 31 Q85 43 95 31 Q105 42 105 31", FILL) + r(28,49,64,20)
    if name == "radiator":
        return "".join(r(x,19,13,54) for x in (20,37,54,71,88)) + p("M14 27 H107 M14 65 H107", stroke=MID)
    return '<g class="medical-icon">' + medical_icon(name) + '</g>'


# Each scene specifies its own objects, positions and paths. Object positions
# are top-left corners. Labels describe the analogy, with anatomy in the caption.
SCENES = {
    "neuron-parts": (
        [("tree", 12, 12, 1.65, "Branches"), ("cable", 310, 52, 1.9, "Long cable")],
        ["M170 89 Q244 89 321 133 Q450 137 547 137"]),
    "myelin-and-nodes": (
        [("cable", 105, 32, 3.4, "Insulated cable"), ("sensor", 548, 8, 1.25, "Gaps")],
        ["M123 128 H455 Q520 128 568 68"]),
    "chemical-synapses": (
        [("desk", 20, 40, 1.6, "Sending desk"), ("letter", 282, 25, 1.1, "Message"), ("desk", 508, 40, 1.6, "Receiving desk")],
        ["M146 104 Q360 12 575 104"]),
    "reflex-arc": (
        [("bell", 20, 65, 1.25, "Doorbell"), ("switch", 280, 8, 1.3, "Local circuit"), ("lamp", 520, 65, 1.35, "Light")],
        ["M105 108 L230 108 Q250 108 280 64 L340 64 Q390 64 416 108 H554"]),
    "heart-valves": (
        [("hose", 12, 59, 1.5, "Pressure"), ("door", 300, 4, 1.8, "One-way door"), ("flow", 540, 60, 1.2, "Forward flow")],
        ["M130 115 Q230 115 320 77 H478 Q520 77 570 115"]),
    "cardiac-cycle-basics": (
        [("pump", 255, 27, 1.55, "Pump"), ("vessel", 15, 52, 1.25, "Fill"), ("flow", 542, 52, 1.25, "Eject")],
        ["M105 105 Q175 18 290 56 L407 57 Q520 18 599 104 Q530 159 365 151 Q180 167 105 105"]),
    "heart-conduction": (
        [("conductor", 20, 28, 1.65, "Conductor"), ("music", 275, 6, 1.1, "Cue"), ("lightbulbs", 469, 48, 1.9, "Timed groups")],
        ["M165 74 Q232 14 300 49 Q410 19 535 107"]),
    "airway-path": (
        [("tree", 262, 0, 1.65, "Branching tree"), ("tube", 22, 53, 1.25, "Trunk"), ("grapes", 563, 43, 1.15, "Air sacs")],
        ["M113 108 Q206 106 315 125 Q428 45 571 86"]),
    "pleura-and-lungs": (
        [("sheet", 87, 15, 3.0, "Smooth sheets"), ("lungs", 529, 31, 1.4, "Lung motion")],
        ["M122 102 Q236 49 350 103 T509 103"]),
    "oxygen-and-hemoglobin": (
        [("grapes", 18, 22, 1.5, "Lung air"), ("seat", 268, 37, 1.25, "Oxygen seat"), ("bloodcell", 490, 26, 1.7, "Red cell")],
        ["M100 65 Q225 13 347 72 T601 73"]),
    "cell-nucleus": (
        [("library", 18, 12, 2.1, "Original plans"), ("door", 317, 32, 1.25, "Controlled doorway"), ("book", 529, 38, 1.3, "Copy")],
        ["M192 98 Q254 98 345 91 H440 Q493 91 568 91"]),
    "golgi-and-vesicles": (
        [("parcel", 13, 44, 1.3, "Incoming parcels"), ("library", 256, 4, 1.65, "Sorting office"), ("parcel", 515, 17, 1.0, "Dispatch"), ("parcel", 574, 71, 1.0, "Dispatch")],
        ["M110 104 Q213 104 280 80 H439 Q489 80 563 61", "M430 87 Q501 87 620 110"]),
    "passive-transport": (
        [("crowd", 18, 22, 1.6, "Crowded side"), ("turnstile", 291, 19, 1.55, "Passage"), ("crowd", 554, 40, 0.9, "Open space")],
        ["M151 88 Q235 22 316 63 H441 Q506 93 594 91"]),
    "long-bone-structure": (
        [("beam", 24, 17, 3.05, "Hollow support"), ("block", 497, 5, 1.7, "Internal framework")],
        ["M58 134 L347 99 Q417 91 515 81"]),
    "bone-remodeling": (
        [("road", 14, 32, 1.35, "Worn surface"), ("tool", 285, 6, 1.45, "Repair crew"), ("road", 518, 32, 1.35, "Renewed surface")],
        ["M100 133 Q218 155 321 112 Q422 70 563 131"]),
    "motor-units": (
        [("switch", 17, 43, 1.3, "One switch"), ("lightbulbs", 329, 20, 2.65, "A group of lights")],
        ["M113 100 H243 Q266 100 286 83 H353", "M243 100 Q265 135 335 135 H540"]),
    "tendons-and-muscles": (
        [("rope", 112, 38, 2.4, "Tension in rope"), ("lever", 470, 0, 1.75, "Bone lever"), ("muscle", 10, 47, 1.2, "Pull")],
        ["M92 102 H465 Q500 102 537 77"]),
    "skin-sweat": (
        [("cloth", 18, 36, 1.7, "Damp cloth"), ("diffusion", 301, 5, 1.45, "Evaporation"), ("sensor", 525, 33, 1.3, "Cool surface")],
        ["M95 112 Q212 61 318 58 Q416 30 568 94"]),
    "skin-touch": (
        [("sensor", 25, 10, 2.1, "Phone sensors"), ("signal", 317, 32, 1.35, "Signal"), ("neuron", 512, 37, 1.4, "Nerve")],
        ["M164 86 Q240 43 343 84 H477 Q516 84 569 95"]),
    "arteries-and-veins": (
        [("house", 530, 24, 1.4, "Body"), ("pump", 11, 24, 1.55, "Central station"), ("road", 274, 0, 1.25, "Outward route"), ("road", 274, 80, 1.0, "Return route")],
        ["M135 67 Q324 -12 555 62", "M576 119 Q341 200 132 103"]),
    "capillary-exchange": (
        [("house", 16, 0, 1.2, "Doorstep"), ("road", 218, 27, 2.25, "Delivery lane"), ("house", 550, 47, 1.2, "Tissue")],
        ["M109 64 Q227 65 345 104 T601 113"]),
    "breathing-pressure": (
        [("syringe", 75, 15, 3.15, "Pull the plunger"), ("bellows", 500, 38, 1.35, "More space")],
        ["M100 108 H437 Q485 108 539 91"]),
    "alveolar-surface": (
        [("grapes", 86, 3, 2.0, "Many small surfaces"), ("alveoli", 376, 13, 1.9, "Air sacs"), ("vessel", 549, 77, 1.0, "Blood")],
        ["M217 90 Q332 20 434 85 Q518 129 581 122"]),
    "antagonistic-pairs-hero": (
        [("rope", 178, 42, 3.0, "Tug of war"), ("muscle", 10, 35, 1.55, "Biceps"), ("muscle", 526, 35, 1.55, "Triceps")],
        ["M340 118 H110", "M380 118 H611"]),
    "blood-pressure-hero": (
        [("hose", 138, 18, 3.2, "Pressure wave"), ("pump", 10, 51, 1.3, "Pump"), ("sensor", 564, 20, 1.3, "Pressure reading")],
        ["M112 115 Q240 65 360 111 T595 105"]),
    "blood-vessels-hero": (
        [("hose", 15, 10, 2.2, "Thick wall"), ("door", 289, 6, 1.3, "Valve"), ("hose", 460, 59, 1.9, "Return pipe")],
        ["M175 82 Q252 30 321 68", "M340 115 Q430 166 546 137"]),
    "bone-healing-hero": (
        [("road", 11, 30, 1.5, "Crack"), ("tool", 243, 4, 1.6, "Repair work"), ("wall", 454, 35, 2.0, "Rebuilt surface")],
        ["M111 115 Q215 151 301 92 Q414 41 559 111"]),
    "bone-shapes-hero": (
        [("beam", 12, 7, 1.2, "Long"), ("block", 158, 39, 1.0, "Short"), ("plate", 280, 2, 1.2, "Flat"), ("puzzle", 420, 40, 1.1, "Irregular"), ("lever", 558, 9, 1.15, "Sesamoid")],
        ["M74 118 Q210 149 350 111 T628 119"]),
    "bones-overview": (
        [("beam", 22, 20, 1.55, "Support"), ("wall", 272, 0, 1.65, "Protection"), ("lever", 500, 24, 1.6, "Leverage")],
        ["M113 118 L356 120 L596 118"]),
    "joint-types-hero": (
        [("puzzle", 15, 36, 1.45, "Fixed fit"), ("sheet", 265, 4, 1.5, "Glide"), ("lever", 500, 36, 1.5, "Hinge")],
        ["M108 94 Q231 28 337 66", "M390 88 Q477 136 584 89"]),
    "cardiovascular-overview": (
        [("pump", 12, 42, 1.6, "Central pump"), ("road", 245, 0, 1.45, "Lung route"), ("house", 522, 45, 1.4, "Body tissues")],
        ["M133 79 Q325 -8 562 76", "M570 121 Q341 208 132 123"]),
    "heart-chambers-hero": (
        [("house", 229, 4, 2.0, "Four rooms"), ("grapes", 17, 53, 1.2, "Lungs"), ("house", 534, 53, 1.2, "Body")],
        ["M113 113 Q172 66 266 85", "M406 85 Q477 60 574 108"]),
    "cell-biology-fundamentals": (
        [("factory", 220, 5, 2.2, "Working cell"), ("door", 16, 48, 1.25, "Boundary"), ("battery", 541, 30, 1.3, "Energy supply")],
        ["M113 111 Q184 80 272 88", "M410 82 Q486 64 591 87"]),
    "membrane-hero": (
        [("door", 282, 0, 1.85, "Selective gate"), ("house", 20, 47, 1.3, "Outside"), ("cell", 513, 45, 1.4, "Inside")],
        ["M111 112 Q229 89 332 81 H435 Q500 88 575 113"]),
    "dna-to-protein-hero": (
        [("book", 17, 12, 1.65, "Original page"), ("letter", 295, 55, 1.25, "Copied message"), ("factory", 503, 6, 1.65, "Assembly")],
        ["M143 84 Q221 38 321 103 Q435 165 555 78"]),
    "mitochondria-hero": (
        [("factory", 19, 14, 1.75, "Power plant"), ("battery", 285, 35, 1.45, "Charged ATP"), ("switch", 520, 15, 1.4, "Cell work")],
        ["M155 98 H284", "M441 98 Q490 56 575 81"]),
    "muscles-overview": (
        [("rope", 15, 23, 2.4, "Muscle tension"), ("lever", 411, 5, 2.25, "Bone lever")],
        ["M81 109 Q271 125 487 76"]),
    "contraction-hero": (
        [("rope", 12, 5, 1.4, "Pulling rope"), ("filaments", 220, 2, 2.0, "Sliding fibers"), ("lever", 501, 37, 1.65, "Bone movement")],
        ["M108 71 H244", "M411 84 Q462 125 570 105"]),
    "muscle-types-hero": (
        [("puppet", 20, 0, 1.65, "Skeletal control"), ("pump", 281, 36, 1.45, "Automatic pump"), ("hose", 512, 5, 1.55, "Wall movement")],
        ["M105 119 Q223 168 339 110", "M377 99 Q460 38 568 78"]),
    "neuroscience-basics": (
        [("tree", 13, 14, 1.5, "Receiving branches"), ("cable", 220, 36, 2.1, "Signal cable"), ("letter", 528, 0, 1.25, "Message")],
        ["M117 75 Q197 88 252 102 H425 Q489 101 576 55"]),
    "breathing-hero": (
        [("bellows", 165, 8, 3.0, "Bellows expand and recoil"), ("flow", 540, 44, 1.15, "Air moves")],
        ["M114 105 Q303 105 473 105 H604", "M590 129 Q324 162 133 124"]),
    "gas-exchange-hero": (
        [("market", 14, 14, 1.75, "Air side"), ("sheet", 281, 0, 1.4, "Thin barrier"), ("vessel", 482, 48, 1.75, "Blood side")],
        ["M123 78 Q255 22 351 52 Q471 93 569 94", "M566 121 Q433 147 343 91 Q229 52 129 111"]),
    "lung-volumes-hero": (
        [("syringe", 8, 26, 1.65, "Small sip"), ("syringe", 208, 6, 2.0, "Deep breath"), ("volume", 492, 0, 1.8, "Air left over")],
        ["M101 112 Q232 142 308 106 Q431 52 571 97"]),
    "respiratory-physiology": (
        [("bellows", 14, 38, 1.5, "Air movement"), ("grapes", 257, 0, 1.8, "Air sacs"), ("vessel", 495, 30, 1.7, "Blood flow")],
        ["M119 103 Q241 54 326 88 Q430 124 567 102"]),
    "skin-functions-hero": (
        [("wall", 16, 20, 1.75, "Protective wall"), ("sensor", 277, 2, 1.4, "Touch sensors"), ("radiator", 495, 35, 1.7, "Heat release")],
        ["M113 115 Q226 136 345 86 Q443 39 564 111"]),
    "skin-layers-hero": (
        [("coat", 17, 6, 1.7, "Outer coat"), ("cloth", 231, 38, 1.8, "Support fabric"), ("cushion", 483, 18, 1.9, "Soft padding")],
        ["M111 83 Q220 65 303 110 Q410 151 570 90"]),
    "skin-layers-overview": (
        [("coat", 17, 31, 1.5, "Barrier"), ("cloth", 229, 4, 1.9, "Support"), ("cushion", 488, 39, 1.65, "Cushioning")],
        ["M109 102 Q228 57 319 76 Q454 116 573 110"]),
    "wound-healing-hero": (
        [("wall", 14, 35, 1.5, "Damaged wall"), ("tool", 224, 3, 1.4, "Repair"), ("beam", 386, 37, 1.25, "New structure"), ("house", 541, 7, 1.3, "Remodel")],
        ["M110 112 Q206 144 282 75 Q348 26 441 92 Q521 154 607 72"]),
}


# Alternate compositions place the analogy's focal object at the center, in
# a cutaway, or on a route. Positions follow the object order in SCENES.
COMPOSITIONS = {
    "neuron-parts": ([(20, 0, 1.95), (275, 75, 2.15)], ["M155 78 Q240 42 300 124 H520"]),
    "myelin-and-nodes": ([(20, 48, 4.0), (523, 0, 1.45)], ["M50 123 H490 Q535 123 581 63"]),
    "chemical-synapses": ([(8, 48, 1.9), (308, 5, 0.9), (493, 48, 1.9)], ["M145 104 Q356 -8 571 104"]),
    "reflex-arc": ([(8, 65, 1.35), (287, 0, 1.5), (552, 65, 1.35)], ["M105 112 Q225 112 304 65 L365 65 Q470 112 585 112"]),
    "heart-valves": ([(5, 73, 1.3), (270, 0, 2.15), (548, 73, 1.2)], ["M93 119 Q220 119 310 68 H470 Q530 68 596 115"]),
    "cardiac-cycle-basics": ([(250, 22, 1.8), (27, 55, 1.3), (535, 55, 1.3)], ["M113 103 C143 0 577 0 612 103 C590 181 130 181 113 103"]),
    "heart-conduction": ([(12, 34, 1.75), (267, 0, 1.2), (450, 66, 2.1)], ["M154 67 Q220 6 310 46 Q395 33 510 119"]),
    "airway-path": ([(265, 0, 1.75), (21, 68, 1.3), (550, 0, 1.3)], ["M120 113 Q230 113 323 130 Q442 35 596 48"]),
    "pleura-and-lungs": ([(25, 10, 3.1), (505, 35, 1.7)], ["M92 101 Q240 24 390 99 T568 99"]),
    "oxygen-and-hemoglobin": ([(12, 12, 1.6), (280, 74, 1.1), (465, 0, 2.0)], ["M100 62 Q255 -5 355 113 Q465 147 573 78"]),
    "cell-nucleus": ([(14, 0, 2.2), (340, 75, 1.1), (534, 10, 1.35)], ["M180 90 Q273 85 389 118 Q481 133 596 65"]),
    "golgi-and-vesicles": ([(12, 50, 1.25), (245, 10, 1.8), (536, 0, 1.1), (565, 77, 1.1)], ["M105 102 Q219 102 300 84 H417 Q503 80 590 51", "M419 90 Q498 92 619 128"]),
    "passive-transport": ([(8, 0, 1.75), (292, 57, 1.4), (555, 17, 1.0)], ["M122 74 Q209 36 337 106 Q477 134 600 71"]),
    "long-bone-structure": ([(12, 44, 3.3), (510, 0, 1.6)], ["M65 148 Q265 157 410 102 L560 75"]),
    "bone-remodeling": ([(8, 0, 1.6), (293, 77, 1.25), (500, 0, 1.7)], ["M115 67 Q252 4 360 120 Q470 153 594 75"]),
    "motor-units": ([(15, 52, 1.3), (355, 0, 2.8)], ["M109 109 H250 Q290 109 355 46", "M248 109 Q286 140 421 143"]),
    "tendons-and-muscles": ([(170, 65, 2.2), (470, 0, 1.9), (8, 41, 1.3)], ["M104 102 Q250 158 439 111 L553 74"]),
    "skin-sweat": ([(15, 65, 1.6), (290, 0, 1.5), (523, 51, 1.4)], ["M111 118 Q227 97 349 44 Q430 11 571 103"]),
    "skin-touch": ([(20, 0, 2.25), (305, 79, 1.15), (511, 18, 1.55)], ["M158 70 Q237 69 340 122 Q441 144 583 86"]),
    "arteries-and-veins": ([(533, 37, 1.4), (12, 37, 1.6), (276, 0, 1.25), (276, 80, 1.0)], ["M130 72 Q335 -10 580 66", "M583 113 Q344 203 130 102"]),
    "capillary-exchange": ([(12, 3, 1.45), (180, 76, 2.1), (555, 0, 1.35)], ["M104 68 Q205 53 300 124 H444 Q516 101 606 62"]),
    "breathing-pressure": ([(12, 27, 3.6), (530, 0, 1.4)], ["M54 104 Q229 42 444 103 Q520 127 599 61"]),
    "alveolar-surface": ([(13, 0, 2.0), (315, 21, 1.8), (543, 87, 1.15)], ["M127 70 Q254 14 399 91 Q506 136 600 137"]),
    "antagonistic-pairs-hero": ([(200, 55, 2.7), (8, 0, 1.7), (518, 0, 1.7)], ["M340 117 Q246 148 101 83", "M380 117 Q485 148 610 83"]),
    "blood-pressure-hero": ([(164, 0, 3.1), (8, 73, 1.25), (563, 63, 1.25)], ["M102 117 Q230 55 361 81 T609 113"]),
    "blood-vessels-hero": ([(10, 0, 2.2), (310, 66, 1.3), (472, 0, 2.0)], ["M144 77 Q239 3 340 108", "M366 112 Q442 151 565 77"]),
    "bone-healing-hero": ([(10, 70, 1.45), (262, 0, 1.6), (457, 54, 2.0)], ["M100 124 Q226 146 326 64 Q430 33 563 117"]),
    "bone-shapes-hero": ([(4, 0, 1.3), (176, 83, .95), (284, 10, 1.2), (425, 82, 1.0), (561, 3, 1.15)], ["M72 92 Q162 165 232 142 Q308 15 355 87 Q425 179 483 139 Q556 24 628 81"]),
    "bones-overview": ([(9, 53, 1.55), (255, 0, 1.9), (494, 53, 1.6)], ["M102 108 Q230 106 348 69 Q459 104 591 108"]),
    "joint-types-hero": ([(12, 0, 1.6), (266, 72, 1.3), (502, 0, 1.65)], ["M113 61 Q240 45 339 124 Q450 159 600 70"]),
    "cardiovascular-overview": ([(11, 43, 1.7), (248, 0, 1.5), (510, 47, 1.45)], ["M124 89 Q318 -10 572 72 Q665 152 490 167 Q263 207 124 116"]),
    "heart-chambers-hero": ([(205, 0, 2.35), (15, 64, 1.25), (551, 64, 1.25)], ["M111 113 Q171 104 251 81", "M400 81 Q487 104 600 112"]),
    "cell-biology-fundamentals": ([(198, 0, 2.5), (10, 65, 1.2), (557, 64, 1.15)], ["M100 114 Q176 117 275 81", "M415 81 Q489 118 597 110"]),
    "membrane-hero": ([(278, 0, 1.95), (14, 55, 1.4), (516, 55, 1.4)], ["M112 110 Q239 111 342 73 H410 Q507 111 591 110"]),
    "dna-to-protein-hero": ([(12, 0, 1.85), (291, 80, 1.1), (505, 0, 1.75)], ["M140 69 Q231 47 326 124 Q450 155 555 72"]),
    "mitochondria-hero": ([(13, 0, 1.95), (271, 75, 1.35), (515, 0, 1.5)], ["M158 76 Q236 54 326 125 Q457 166 587 70"]),
    "muscles-overview": ([(12, 40, 2.3), (405, 0, 2.5)], ["M109 109 Q279 143 499 68"]),
    "contraction-hero": ([(8, 0, 1.5), (203, 58, 2.1), (500, 0, 1.7)], ["M110 67 Q199 40 282 116 Q450 164 591 74"]),
    "muscle-types-hero": ([(13, 0, 1.75), (280, 75, 1.4), (510, 0, 1.6)], ["M119 67 Q233 55 340 124 Q463 150 575 65"]),
    "neuroscience-basics": ([(9, 0, 1.8), (226, 74, 2.0), (536, 0, 1.35)], ["M128 73 Q236 34 320 122 Q467 156 597 65"]),
    "breathing-hero": ([(9, 32, 3.8), (530, 57, 1.4)], ["M71 98 Q285 21 467 108 H596", "M594 132 Q299 182 101 124"]),
    "gas-exchange-hero": ([(10, 0, 1.8), (291, 64, 1.35), (499, 0, 1.75)], ["M117 70 Q231 14 351 108 Q470 133 566 71", "M562 94 Q466 157 346 131 Q222 44 119 99"]),
    "lung-volumes-hero": ([(10, 71, 1.25), (190, 0, 1.85), (490, 0, 1.95)], ["M103 114 Q219 153 292 65 Q410 11 559 81"]),
    "respiratory-physiology": ([(12, 65, 1.5), (255, 0, 1.95), (498, 52, 1.75)], ["M114 112 Q238 126 337 64 Q462 35 577 111"]),
    "skin-functions-hero": ([(10, 0, 1.9), (290, 78, 1.25), (492, 0, 1.8)], ["M123 79 Q226 38 352 127 Q461 151 568 72"]),
    "skin-layers-hero": ([(15, 0, 2.2), (280, 70, 1.8), (500, 12, 1.8)], ["M145 80 Q236 33 347 121 Q458 164 574 82"]),
    "skin-layers-overview": ([(18, 45, 1.6), (211, 0, 2.1), (461, 48, 2.1)], ["M112 112 Q224 145 318 71 Q442 28 574 115"]),
    "wound-healing-hero": ([(10, 70, 1.4), (209, 0, 1.6), (386, 74, 1.25), (554, 0, 1.25)], ["M104 119 Q194 147 271 66 Q342 17 453 126 Q524 147 610 52"]),
}

# Quiet structural lines give each drawing its own setting. These sit behind
# the objects and moving signals, like the scaffolding of a printed diagram.
SCENERY = {
    "neuron-parts": "M10 136 Q83 158 170 130 M153 108 Q220 63 294 115 M288 139 Q430 164 553 133",
    "myelin-and-nodes": "M13 104 H505 Q533 104 549 69 M13 145 H512 Q538 145 569 86 M535 25 L558 9 L598 9 L622 25",
    "chemical-synapses": "M9 142 H218 V154 H9 Z M493 142 H708 V154 H493 Z M239 36 V143 M473 36 V143",
    "reflex-arc": "M58 127 H242 V45 H475 V127 H619 M244 151 H475 M270 31 H448",
    "heart-valves": "M8 95 H286 M8 133 H286 M452 95 H710 M452 133 H710 M285 62 V141 M453 62 V141",
    "cardiac-cycle-basics": "M120 93 C144 3 554 3 601 93 M601 132 C534 202 195 202 120 132",
    "heart-conduction": "M10 151 H216 M228 153 H425 M440 158 H711 M249 26 L355 5 L444 26",
    "airway-path": "M321 121 Q305 60 328 7 M337 117 Q430 70 514 36 M320 118 Q255 60 225 16 M334 127 Q434 141 521 109",
    "pleura-and-lungs": "M18 80 Q158 8 316 72 T474 72 M18 132 Q158 60 316 124 T474 124 M18 143 Q158 71 316 135 T474 135",
    "oxygen-and-hemoglobin": "M12 92 Q99 155 219 105 M250 145 H440 M456 28 Q567 -4 695 41 M462 151 Q572 191 699 146",
    "cell-nucleus": "M9 152 H263 V163 H9 Z M274 25 V157 M297 25 V157 M320 150 H467 M492 150 H705",
    "golgi-and-vesicles": "M10 134 H218 M225 40 Q265 11 333 29 T469 31 M224 132 Q308 166 391 141 T485 131 M478 72 Q518 43 707 48 M478 106 Q557 157 704 154",
    "passive-transport": "M8 132 H270 M271 22 V152 M290 22 V152 M444 22 V152 M463 22 V152 M473 132 H709",
    "long-bone-structure": "M12 68 L407 23 L445 42 L44 91 Z M44 91 V148 L445 97 V42 M12 68 V121 L44 148 M465 46 H703 M465 118 H703",
    "bone-remodeling": "M9 103 L182 103 M188 103 L210 113 L235 100 M478 105 H710 M9 139 H235 M478 139 H710",
    "motor-units": "M17 135 H192 V57 H347 M192 135 H348 M192 135 V177 H347 M352 19 H697 M352 164 H697",
    "tendons-and-muscles": "M9 130 H162 M166 142 Q295 180 433 140 M446 42 V150 M449 151 H699",
    "skin-sweat": "M8 135 Q189 121 352 135 T710 135 M8 149 Q189 135 352 149 T710 149 M285 89 Q349 42 414 80",
    "skin-touch": "M8 159 H223 M242 140 Q357 156 462 139 M473 139 H710 M255 24 Q359 3 462 25",
    "arteries-and-veins": "M95 87 Q330 -8 580 69 M584 122 Q335 203 102 119 M177 94 Q325 52 488 87 M181 124 Q330 169 487 135",
    "capillary-exchange": "M8 131 Q165 115 280 149 T490 140 Q584 102 709 126 M8 142 Q165 126 280 160 T490 151 Q584 113 709 137",
    "breathing-pressure": "M11 56 H445 V139 H11 Z M12 67 H428 V128 H12 M465 24 Q582 4 702 28 M465 137 Q582 160 702 135",
    "alveolar-surface": "M9 108 Q146 170 259 111 M298 151 Q415 176 511 146 M526 170 Q614 181 707 148",
    "antagonistic-pairs-hero": "M10 140 H175 M545 140 H710 M178 113 Q360 176 541 113 M178 124 Q360 187 541 124",
    "blood-pressure-hero": "M114 44 H549 M114 144 H549 M122 52 H541 M122 136 H541 M555 24 V150",
    "blood-vessels-hero": "M9 105 H241 M245 105 Q342 164 452 113 M462 105 H707 M9 120 H241 M462 120 H707",
    "bone-healing-hero": "M8 131 H139 L151 142 L160 127 M185 143 H421 M441 126 H711 M441 140 H711",
    "bone-shapes-hero": "M8 145 Q90 170 170 151 T319 144 Q380 122 442 147 T556 140 Q621 115 710 137",
    "bones-overview": "M8 146 H712 M249 14 H480 V144 H249 Z M259 32 H470 M259 48 H470",
    "joint-types-hero": "M9 137 H222 M254 161 H438 M491 135 H709 M493 124 Q591 160 707 124",
    "cardiovascular-overview": "M104 82 Q304 -14 581 71 Q695 136 523 175 Q290 217 107 124",
    "heart-chambers-hero": "M9 136 H194 M193 29 H492 V153 H193 Z M204 86 H480 M344 32 V151 M510 137 H710",
    "cell-biology-fundamentals": "M181 18 Q348 -3 499 18 V151 Q347 177 181 151 Z M191 29 Q348 10 489 29 M8 147 H170 M520 147 H710",
    "membrane-hero": "M8 136 H267 M267 12 Q294 74 267 151 M449 12 Q423 74 449 151 M449 136 H710",
    "dna-to-protein-hero": "M8 143 H193 M207 147 Q321 191 431 151 M490 140 H710 M491 148 H710",
    "mitochondria-hero": "M9 142 H233 M244 162 H440 M487 143 H710 M490 151 H710",
    "muscles-overview": "M8 148 H298 M307 145 L529 112 L698 132 M307 157 L529 124 L698 144",
    "contraction-hero": "M10 124 H178 M196 47 H453 M196 147 H453 M483 151 H710",
    "muscle-types-hero": "M8 143 H213 M244 174 H451 M493 143 H710 M493 153 H710",
    "neuroscience-basics": "M9 141 Q98 167 199 132 M216 140 H473 M220 151 H473 M513 114 Q608 160 710 113",
    "breathing-hero": "M11 77 H488 M11 151 H488 M497 65 Q611 20 709 65 M497 151 Q611 196 709 151",
    "gas-exchange-hero": "M9 133 H244 M261 43 Q316 63 370 43 T473 43 M261 62 Q316 82 370 62 T473 62 M483 145 H710",
    "lung-volumes-hero": "M9 156 H167 M179 136 H426 M476 11 H711 V151 H476 Z M488 140 H700",
    "respiratory-physiology": "M9 146 H214 M246 145 Q355 181 478 139 M491 148 H709",
    "skin-functions-hero": "M8 143 Q162 122 313 143 T710 143 M8 156 Q162 135 313 156 T710 156 M270 17 V139 M467 17 V139",
    "skin-layers-hero": "M9 148 Q123 128 241 148 T474 148 T710 148 M9 160 Q123 140 241 160 T474 160 T710 160 M9 173 Q123 153 241 173 T474 173 T710 173",
    "skin-layers-overview": "M9 140 Q156 166 293 140 T567 140 T710 140 M9 154 Q156 180 293 154 T567 154 T710 154 M9 168 Q156 194 293 168 T567 168 T710 168",
    "wound-healing-hero": "M8 149 H146 L160 161 L178 149 H710 M8 162 H145 M184 162 H710 M199 25 V140 M375 25 V140 M537 25 V140",
}


def caption_positions(objects):
    """Place labels near their objects while keeping neighboring art clear."""
    occupied = [(x + 7 * s, y + 8 * s, x + 113 * s, y + 80 * s)
                for _, x, y, s, _ in objects]
    result = []
    for _, x, y, s, caption in objects:
        half = len(caption) * 3.8 + 3
        center = x + 60 * s
        candidates = [(center, y + 90 * s + 14), (center, y - 3),
                      (x + 120 * s + half + 5, y + 44 * s),
                      (x - half - 5, y + 44 * s)]
        for cx, baseline in candidates:
            cx = max(half + 3, min(717 - half, cx))
            baseline = max(12, min(238, baseline))
            box = (cx - half, baseline - 12, cx + half, baseline + 3)
            if not any(box[0] < a[2] and box[2] > a[0] and
                       box[1] < a[3] and box[3] > a[1] for a in occupied):
                break
        occupied.append(box)
        result.append((round(cx, 1), round(baseline, 1)))
    return result


def render_scene(key, title, description, mobile, medical_icon):
    from feature_scenes import feature, text
    objects, routes = SCENES[key]
    if key in COMPOSITIONS:
        positions, routes = COMPOSITIONS[key]
        objects = [(name, x, y, scale, caption)
                   for (name, _, _, _, caption), (x, y, scale) in zip(objects, positions)]
    width, height = (380, 270) if mobile else (800, 300)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
           f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
           '''<style>
           .traveler { offset-rotate: 0deg; animation: travel 5s linear infinite; }
           .object { transform-box: fill-box; transform-origin: center; animation: breathe 4s ease-in-out infinite; }
           .flap { transform-box: fill-box; transform-origin: left center; animation: flap 3s ease-in-out infinite; }
           .plunger { animation: plunger 3.8s ease-in-out infinite; }
           .accordion { transform-box: fill-box; transform-origin: right center; animation: accordion 4s ease-in-out infinite; }
           .particle { animation: particle 3s ease-in-out infinite; }
           text { paint-order: stroke; stroke: #262626; stroke-width: 3px; stroke-linejoin: round; }
           @keyframes travel { from { offset-distance: 0%; } to { offset-distance: 100%; } }
           @keyframes breathe { 0%,100% { transform: scale(1); } 50% { transform: scale(1.025); } }
           @keyframes flap { 0%,100% { transform: rotate(0); } 45% { transform: rotate(12deg); } }
           @keyframes plunger { 0%,100% { transform: translateX(0); } 50% { transform: translateX(-28px); } }
           @keyframes accordion { 0%,100% { transform: scaleX(1); } 50% { transform: scaleX(.92); } }
           @keyframes particle { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-7px); } }
           @media (prefers-reduced-motion: reduce) { .traveler, .object, .flap, .plunger, .accordion, .particle { animation: none; } }
           </style>''',
           r(1, 1, width-2, height-2, "#262626", 13)]
    if mobile:
        for i, line in enumerate(wrap(title, 33)):
            out.append(f'<text x="15" y="{23+i*18}" fill="{LIGHT}" font-size="15" font-family="system-ui" font-weight="600">{escape(line)}</text>')
        out.append('<g transform="translate(10 48) scale(.5)">')
    else:
        out.append(f'<text x="36" y="35" fill="{LIGHT}" font-size="22" font-family="system-ui" font-weight="600">{escape(title)}</text>')
        out.append('<g transform="translate(40 48)">')
    featured = feature(key)
    if featured:
        art, routes, labels = featured
        out.append(art)
        if not mobile:
            for label in labels:
                out.append(text(*label))
    else:
        out.append(p(SCENERY[key], stroke="#505050", width=2))
        for route in routes:
            out.append(p(route, stroke="#686868", width=2))
        labels = caption_positions(objects)
        for i, (name, x, y, scale, caption) in enumerate(objects):
            out.append(f'<g transform="translate({x} {y}) scale({scale})"><g class="object" style="animation-delay:-{i*0.7}s">{motif(name, medical_icon)}</g></g>')
            if not mobile:
                cx, cy = labels[i]
                out.append(text(cx, cy, caption, "middle"))
    for i, route in enumerate(routes):
        out.append(f'''<g style="offset-path:path('{route}');animation-delay:-{i*1.6}s" class="traveler"><circle r="5" fill="#fafafa" stroke="#888" stroke-width="2"/></g>''')
    out.append('</g>')
    if mobile:
        for i, (_, _, _, _, caption) in enumerate(objects):
            x, y = 15 + (i % 2)*180, 179 + (i//2)*24
            out.append(f'<text x="{x}" y="{y}" fill="{LIGHT}" font-size="12" font-family="system-ui">{escape(caption)}</text>')
    out.append('</svg>\n')
    return "".join(out)
