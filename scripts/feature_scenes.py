"""Larger cutaways and process drawings for selected analogy scenes."""
from analogy_scenes import p, c, r, LIGHT, MID, EDGE, FILL
from html import escape


def text(x, y, value, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{LIGHT}" font-size="14" font-family="system-ui">{escape(value)}</text>'


def leader(d):
    return p(d, stroke=EDGE, width=1.5)


def feature(key):
    """Return drawing, signal routes and label positions in scene coordinates."""
    if key == "chemical-synapses":
        art = (p("M8 12 H218 Q267 30 255 73 Q244 93 248 141 Q204 166 8 157 Z", FILL)
               + p("M710 10 H507 Q471 36 484 77 Q498 114 477 154 Q539 171 710 156 Z", FILL)
               + "".join(c(x,y,10,"#555") + c(x,y,2,LIGHT) for x,y in
                         ((182,40),(218,57),(185,91),(222,115),(213,25)))
               + "".join(p(f"M{y} 77 v-13 l-8 -7 M{y} 64 l8 -7", stroke=MID)
                         for y in (509,546,583,620))
               + "".join(f'<g class="particle" style="animation-delay:-{i*0.3}s">{c(x,y,3,LIGHT)}</g>'
                         for i,(x,y) in enumerate(((272,56),(296,75),(325,48),(354,83),(389,64),(425,82),(451,60)))))
        return art, ["M228 85 Q343 34 489 76"], [(30,184,"Sending cell"),(360,132,"Chemical messengers"),(690,184,"Receiving cell","end")]
    if key == "myelin-and-nodes":
        art = (p("M22 75 Q157 60 350 75 T695 75 L695 111 Q513 125 350 110 T22 110 Z", FILL)
               + "".join(r(x,61,111,65,"#555",25) + p(f"M{x+14} 72 Q{x+55} 62 {x+97} 72",stroke=MID,width=2)
                         for x in (34,164,294,424,554))
               + leader("M152 60 L138 28 H87 M283 128 L292 157 H353"))
        return art, ["M24 94 H697"], [(85,23,"Insulation","end"),(358,175,"Node gap"),(692,151,"Axon","end")]
    if key == "heart-valves":
        art = (p("M13 47 H706 V65 H13 Z M13 130 H706 V149 H13 Z", FILL)
               + '<g class="flap">' + p("M327 65 Q357 92 386 98 L378 109 Q346 104 319 70 Z", "#666") + '</g>'
               + p("M327 130 Q357 104 386 98 L378 87 Q346 91 319 125 Z", "#666")
               + leader("M365 105 L400 163 H464 M146 47 V22 H75")
               + p("M49 98 H142 M123 86 L142 98 L123 110",stroke=MID))
        return art, ["M15 98 H705"], [(75,17,"Vessel wall","middle"),(469,169,"Valve flaps"),(690,26,"Forward flow","end")]
    if key == "cardiac-cycle-basics":
        art = (p("M270 42 Q360 8 450 42 L450 132 Q360 170 270 132 Z", FILL)
               + p("M270 42 Q360 75 450 42 M270 132 Q360 101 450 132",stroke=MID)
               + r(328,2,64,45,"#555") + p("M360 8 V43 M287 88 H436",stroke=MID,width=2)
               + p("M39 82 H205 Q226 82 270 86 M450 86 H684",stroke=MID,width=13)
               + leader("M360 132 V179 M132 83 V48 M571 86 V48"))
        return art, ["M39 82 H204 Q230 82 272 86 Q360 131 451 86 H684",
                     "M680 90 Q560 183 360 184 Q149 183 39 87"], [(132,42,"Fill","middle"),(360,198,"Pump chamber","middle"),(571,42,"Eject","middle")]
    if key == "heart-conduction":
        art = (r(21,18,122,147,"#383838",8) + p("M40 133 H123 M54 132 V104 L76 68 L98 104 V132 M76 68 L110 33",stroke=LIGHT)
               + p("M180 34 H699 M180 66 H699 M180 98 H699 M180 130 H699",stroke=EDGE,width=2)
               + "".join(c(x,y,9,"#555") for x,y in ((238,66),(320,98),(411,66),(501,130),(596,98),(664,130)))
               + leader("M87 68 L142 9 H198"))
        return art, ["M109 34 Q177 20 238 66 L320 98 Q363 116 411 66 L501 130 L596 98 L664 130"], [(83,186,"Conductor","middle"),(423,164,"Timed groups","middle")]
    if key == "airway-path":
        art = (p("M345 7 H375 V55 L426 91 L415 106 L360 73 L305 106 L294 91 L345 55 Z",FILL)
               + p("M301 98 L255 120 L220 151 M301 98 L276 141 M420 98 L465 119 L499 149 M420 98 L444 141",
                   stroke=MID,width=9)
               + "".join(c(x,y,11,"#555") for x,y in ((208,152),(228,151),(218,168),(266,150),(283,150),(275,166),
                       (435,151),(452,150),(444,166),(491,149),(510,149),(502,167)))
               + leader("M346 31 H258 L222 15 M300 94 H162 M510 164 L552 182 H609"))
        return art, ["M360 8 V62 L301 98 L220 156","M360 8 V62 L420 98 L501 156"], [(219,13,"Trunk","end"),(158,98,"Branches","end"),(614,186,"Air sacs")]
    if key == "skin-layers-overview":
        art = (p("M67 52 L433 20 L572 45 L205 80 Z","#555")
               + p("M67 52 V66 L205 94 L572 59 V45 M205 80 V94","#414141")
               + p("M67 86 L433 54 L572 79 L205 114 Z","#494949")
               + p("M67 86 V103 L205 132 L572 97 V79 M205 114 V132","#353535")
               + p("M67 123 L433 91 L572 116 L205 151 Z","#414141")
               + p("M67 123 V141 L205 169 L572 134 V116 M205 151 V169","#303030")
               + "".join(c(x,137-(x-230)*.08,5,"#555",MID) for x in range(230,540,24))
               + leader("M500 35 L598 12 H705 M536 88 L611 84 H705 M551 135 L615 157 H705"))
        return art, ["M83 52 L433 24 L555 45 L205 76 Z"], [(703,9,"Barrier","end"),(703,80,"Support","end"),(703,154,"Padding","end")]
    if key == "skin-layers-hero":
        art = (p("M15 40 Q105 19 195 40 T375 40 T555 40 T705 40 L705 66 Q615 45 525 66 T345 66 T165 66 T15 66 Z","#555")
               + p("M15 66 Q105 45 195 66 T375 66 T555 66 T705 66 L705 124 Q615 103 525 124 T345 124 T165 124 T15 124 Z","#414141")
               + p("M15 124 Q105 103 195 124 T375 124 T555 124 T705 124 L705 163 Q615 142 525 163 T345 163 T165 163 T15 163 Z","#353535")
               + "".join(c(x,142+(i%2)*7,9,"#555",EDGE) for i,x in enumerate(range(40,690,26)))
               + p("M50 85 Q130 68 210 90 T370 90 T530 90 T680 90",stroke=MID,width=2))
        routes = ["M23 48 Q107 25 195 48 T375 48 T555 48 T699 48"] if key.endswith("hero") else ["M22 98 Q113 76 195 98 T375 98 T555 98 T698 98"]
        return art, routes, [(20,22,"Outer barrier"),(360,105,"Support layer","middle"),(700,190,"Cushioning","end")]
    if key == "heart-chambers-hero":
        art = (p("M225 19 Q360 -2 491 19 V153 Q360 174 225 153 Z","#414141")
               + p("M225 81 H491 M357 13 V163 M238 24 H478 V146 H238 Z",stroke=MID,width=2)
               + p("M225 54 H190 V35 H124 M225 120 H170 V146 H108 M491 54 H535 V31 H610 M491 119 H553 V145 H633",
                   stroke=MID,width=7)
               + leader("M286 44 L160 14 H65 M425 116 L551 176 H668"))
        return art, ["M121 35 H190 V54 H286 V117 H168 V146 H108",
                     "M610 31 H535 V54 H425 V119 H553 V145 H633"], [(63,12,"Right side","end"),(671,181,"Left side"),(360,192,"Four chambers","middle")]
    if key == "golgi-and-vesicles":
        art = (p("M211 40 Q345 5 455 44 Q359 30 231 62 Z","#555")
               + p("M220 69 Q347 32 464 71 Q360 57 238 90 Z","#555")
               + p("M231 97 Q353 60 468 99 Q364 85 250 117 Z","#555")
               + p("M249 125 Q360 89 466 124 Q367 112 270 144 Z","#555")
               + "".join(c(x,y,9,"#555") for x,y in ((50,78),(89,103),(127,78),(166,102),(515,58),(551,40),(588,59),(550,116),(608,131),(666,109)))
               + leader("M348 34 L346 8 H285 M105 115 L80 155 H12 M594 62 L635 19 H706"))
        return art, ["M28 85 Q122 64 220 79 Q360 37 469 77 Q547 36 681 53",
                     "M469 104 Q555 122 690 113"], [(280,10,"Sorting stacks","end"),(12,172,"Incoming parcels"),(705,16,"Dispatch","end")]
    if key == "passive-transport":
        art = (p("M268 16 V156 M292 16 V156 M430 16 V156 M454 16 V156",stroke=MID,width=8)
               + r(312,49,98,66,"#444",8) + c(360,82,10,"#777")
               + p("M360 82 L393 63 M360 82 L328 62 M360 82 V110",stroke=LIGHT,width=4)
               + "".join(c(x,y,7,"#777") for x,y in ((35,35),(65,48),(98,26),(132,54),(45,79),(81,89),(120,87),(166,75),
                         (32,124),(66,134),(107,121),(147,132),(195,110),(216,46),(515,44),(584,84),(660,122))))
        return art, ["M166 75 Q245 55 313 82 H408 Q473 82 584 84"], [(10,181,"Crowded side"),(362,178,"Turnstile","middle"),(707,181,"Open space","end")]
    if key == "bone-remodeling":
        art = (p("M10 105 H225 L238 115 L249 103 H467 L482 96 H709 V142 H10 Z","#444")
               + p("M10 127 H709 M24 138 H690",stroke=EDGE,width=2)
               + p("M66 105 l16 13 14 -13 M308 104 l13 13 20 -13 M481 97 H708",stroke=MID,width=3)
               + p("M282 78 L345 31 L361 37 L301 91 Z","#555") + r(317,23,52,20,"#555")
               + p("M307 91 L324 103 M287 94 L280 104",stroke=MID))
        return art, ["M21 115 H221 Q291 115 320 105 H478 L706 107"], [(14,164,"Worn surface"),(347,16,"Repair crew","middle"),(705,163,"Renewed surface","end")]
    if key == "breathing-hero":
        art = ('<g class="accordion">' + p("M28 43 H477 L490 63 L477 127 H28 Z","#414141")
               + p("M49 55 L72 116 L99 51 L126 120 L153 48 L180 121 L207 46 L234 122 L261 46 L288 122 L315 46 L342 122 L369 46 L396 122 L423 46 L450 122 L477 51",stroke=MID,width=4)
               + r(18,34,18,102,"#555") + r(474,34,18,102,"#555") + '</g>' + p("M492 85 H705",stroke=MID,width=12)
               + leader("M245 46 L245 12 H176 M592 85 V157 H666"))
        return art, ["M26 85 H486 H697","M695 95 H485 Q260 173 29 95"], [(172,15,"Folding bellows","end"),(668,162,"Airflow")]
    if key == "motor-units":
        art = (r(15,43,118,75,"#414141",10) + r(46,56,56,43,"#555",8)
               + p("M72 63 V91",stroke=LIGHT,width=7)
               + p("M133 80 H277 V35 H436 M277 80 H436 M277 80 V131 H436",stroke=MID,width=3)
               + "".join(c(473,y,25,"#555") + p(f"M458 {y+10} l15 -19 15 19",stroke=LIGHT,width=2)
                         + p(f"M500 {y} H693",stroke=MID,width=4) for y in (35,80,131))
               + p("M510 24 H690 M510 46 H690 M510 69 H690 M510 91 H690 M510 120 H690 M510 142 H690",stroke=EDGE,width=1))
        return art, ["M79 80 H277 V35 H473","M79 80 H473","M79 80 H277 V131 H473"], [(73,141,"One switch","middle"),(601,165,"Muscle fiber groups","middle")]
    if key == "blood-pressure-hero":
        art = (p("M12 68 Q164 68 250 68 T488 68 H706 V127 H488 Q377 127 250 127 T12 127 Z","#414141")
               + p("M15 81 H706 M15 114 H706",stroke=EDGE,width=2)
               + p("M25 34 H106 V68 H25 Z","#555") + r(44,17,44,19,"#555")
               + c(559,36,24,"#444") + p("M559 36 L572 23 M559 60 V68",stroke=LIGHT,width=3)
               + leader("M261 68 L294 27 H382"))
        return art, ["M12 98 Q137 98 232 89 Q334 73 420 98 T704 98"], [(62,13,"Pump","middle"),(385,30,"Pressure wave"),(591,29,"Reading")]
    if key == "arteries-and-veins":
        art = (p("M90 76 Q248 2 509 42 L626 79 M626 113 Q422 194 235 147 L90 112",stroke=MID,width=12)
               + p("M90 76 Q248 2 509 42 L626 79 M626 113 Q422 194 235 147 L90 112",stroke="#444",width=6)
               + r(18,64,83,64,"#444",12) + c(59,96,18,"#555")
               + p("M627 52 L661 30 L697 52 V117 H627 Z","#444") + r(652,75,22,42,"#555")
               + p("M321 42 L344 20 H389 M328 153 L349 178 H402",stroke=EDGE,width=2))
        return art, ["M95 76 Q248 2 509 42 L627 79","M627 113 Q422 194 235 147 L95 112"], [(60,150,"Central station","middle"),(392,18,"Outward route"),(405,183,"Return route"),(663,140,"Body","middle")]
    if key == "lung-volumes-hero":
        art = (p("M220 14 H493 V158 H220 Z","#383838")
               + p("M221 122 H492 V157 H221 Z","#555") + p("M221 93 H492 V122 H221 Z","#626262")
               + p("M221 48 H492 V93 H221 Z","#494949") + p("M221 15 H492 V48 H221 Z","#414141")
               + p("M221 48 H492 M221 93 H492 M221 122 H492",stroke=MID,width=2)
               + leader("M493 31 H550 M493 70 H550 M493 108 H550 M493 140 H550 M220 108 H145"))
        return art, ["M188 108 H263 V72 H410 V31 H466 V142"], [(140,113,"Normal sip","end"),(557,35,"Extra inhale"),(557,74,"Extra air"),(557,112,"Normal breath"),(557,145,"Air left")]
    if key == "mitochondria-hero":
        art = (p("M19 139 V77 L64 50 V77 L109 50 V77 H162 V139 Z","#444")
               + r(150,21,25,118,"#555") + "".join(r(x,99,20,21,"#555") for x in (34,70,106))
               + p("M175 106 H251 L272 88 H342 L362 106 H450",stroke=MID,width=5)
               + r(271,58,87,58,"#555",9) + r(358,76,10,22,"#555")
               + p("M306 69 l-12 23 h17 l-9 16 27 -30 h-18 l8 -9 Z",LIGHT)
               + r(493,51,168,91,"#444",10) + c(535,97,19,"#555") + p("M567 81 H641 M567 96 H625 M567 111 H638",stroke=MID))
        return art, ["M158 106 H269","M370 106 H498"], [(91,164,"Power plant","middle"),(317,143,"Charged ATP","middle"),(578,165,"Cell work","middle")]
    if key == "contraction-hero":
        art = (p("M66 20 V151 M655 20 V151",stroke=LIGHT,width=8)
               + p("M68 48 H384 M68 120 H384 M336 79 H654",stroke=MID,width=7)
               + "".join(p(f"M{x} 79 l-10 -16 M{x} 79 l-10 16",stroke=LIGHT,width=4) for x in range(360,491,26))
               + p("M344 54 H530 M344 104 H530",stroke=EDGE,width=2)
               + leader("M186 48 V19 H119 M418 104 L451 151 H516"))
        return art, ["M512 79 H361","M205 48 H335"], [(113,16,"Actin","end"),(522,157,"Myosin"),(360,179,"Sliding shortens the unit","middle")]
    if key == "skin-functions-hero":
        art = (p("M12 76 H708 V142 H12 Z","#414141")
               + p("M12 94 H708 M12 117 H708 M12 140 H708",stroke=EDGE,width=2)
               + "".join(p(f"M{x} 76 V94 M{x+26} 94 V117 M{x+8} 117 V140",stroke=EDGE,width=2) for x in range(20,675,53))
               + p("M12 76 V57 H40 V76 H67 V57 H95 V76 H122 V57 H150 V76",stroke=LIGHT)
               + c(353,48,19,"#555") + p("M353 67 V76 M345 48 H361 M353 40 V56",stroke=MID)
               + p("M552 55 Q568 36 584 55 T616 55 T648 55 M552 40 Q568 21 584 40 T616 40 T648 40",stroke=MID))
        return art, ["M52 129 H686"], [(79,37,"Barrier","middle"),(354,22,"Sensation","middle"),(606,16,"Heat release","middle")]
    if key == "reflex-arc":
        art = (r(17,47,111,83,"#444",10) + c(72,85,22,"#555")
               + r(290,12,130,132,"#414141",12) + p("M311 37 H399 M311 119 H399 M354 37 V119",stroke=MID)
               + p("M128 85 H290 M420 85 H575",stroke=MID,width=5)
               + p("M575 61 Q619 28 698 61 V109 Q622 142 575 109 Z","#444")
               + p("M589 76 H682 M589 94 H682",stroke=MID,width=2))
        return art, ["M72 85 H354 V42 H399 V85 H643"], [(72,151,"Doorbell","middle"),(355,166,"Local circuit","middle"),(637,153,"Light / response","middle")]
    if key == "bone-shapes-hero":
        art = (p("M14 52 L119 29 L142 45 L37 69 Z M37 69 V91 L142 67 V45 M14 52 V75 L37 91","#444")
               + p("M173 75 L206 58 L241 75 L208 93 Z M173 75 V100 L208 117 L241 100 V75 M208 93 V117","#444")
               + p("M268 52 L353 33 L390 48 L301 69 Z M301 69 V78 L390 57 V48","#555")
               + p("M421 61 H449 Q437 38 457 35 Q477 33 473 58 H501 V83 Q523 70 526 87 Q528 103 501 98 V116 H421 Z","#444")
               + p("M575 110 L620 65 L665 110 Z","#444") + p("M558 60 L699 44",stroke=LIGHT,width=8) + c(621,53,5,"#777"))
        return art, ["M18 103 Q146 151 208 120 Q272 87 331 88 Q418 159 474 126 Q562 83 698 105"], [(76,130,"Long","middle"),(207,140,"Short","middle"),(331,102,"Flat","middle"),(474,140,"Irregular","middle"),(634,140,"Sesamoid","middle")]
    if key == "long-bone-structure":
        art = (p("M20 48 Q42 13 85 26 L137 51 H552 L598 26 Q658 8 696 48 L696 119 Q654 152 599 129 L550 106 H138 L84 131 Q42 145 20 119 Z",FILL)
               + p("M116 62 H566 V96 H116 Z","#555")
               + "".join(p(f"M{x} 64 l18 30 m-18 0 l18 -30",stroke=MID,width=1.5) for x in range(130,550,34))
               + leader("M335 63 V25 H408 M65 105 L96 168 H161 M590 107 L622 168 H685"))
        return art, ["M23 84 H696"], [(414,29,"Hollow shaft"),(166,173,"Spongy end"),(690,173,"Outer shell","end")]
    if key == "breathing-pressure":
        art = (r(180,38,407,83,"#383838",9) + '<g class="plunger">' + r(49,60,159,38,"#555")
               + r(15,48,21,61,"#555") + p("M36 80 H158",stroke=LIGHT,width=9)
               + r(153,45,19,69,"#666") + '</g>' + p("M587 79 H700",stroke=MID,width=10)
               + p("M228 39 V55 M267 39 V55 M306 39 V55 M345 39 V55 M384 39 V55 M423 39 V55 M462 39 V55 M501 39 V55 M540 39 V55",stroke=MID,width=2)
               + leader("M153 111 L124 164 H58 M365 120 V168 H427"))
        return art, ["M548 80 H198", "M699 79 H555"], [(54,169,"Pull plunger"),(432,173,"More space"),(699,52,"Air enters","end")]
    if key == "alveolar-surface":
        art = (p("M22 111 Q94 84 168 111 L214 83 M214 83 L254 46 M214 83 L255 121",stroke=MID,width=9)
               + "".join(c(x,y,22,"#555") for x,y in ((285,38),(320,48),(350,30),(373,59),(288,83),(327,90),(365,102),(401,80),(404,41),(305,127),(342,136),(383,145)))
               + p("M255 153 Q294 177 337 163 T410 151 Q443 117 469 90 T534 55 H699",stroke=MID,width=10)
               + "".join(c(x,y,5,LIGHT) for x,y in ((286,163),(320,166),(362,159),(419,143),(454,106),(505,69),(561,55),(614,55)))
               + leader("M323 23 L276 9 H218 M541 55 L557 20 H633"))
        return art, ["M254 153 Q294 177 337 163 T410 151 Q443 117 469 90 T534 55 H699"], [(213,13,"Air sacs","end"),(639,24,"Blood flow"),(28,151,"Airway")]
    if key == "cell-nucleus":
        art = (p("M20 18 H264 V153 H20 Z","#383838") + p("M30 60 H253 M30 102 H253 M30 144 H253",stroke=MID)
               + "".join(r(x,y,20,32,"#555",2) for y in (24,66,108) for x in (39,70,101,132,163,194,225))
               + p("M270 16 V68 M270 101 V158 M287 16 V68 M287 101 V158",stroke=MID,width=5)
               + p("M508 52 Q553 38 591 60 Q628 38 687 52 V123 Q630 108 591 135 Q551 108 508 123 Z M591 60 V135","#444")
               + leader("M279 68 L317 31 H366"))
        return art, ["M228 85 H280 Q362 85 400 96 T591 85"], [(142,178,"Original plans","middle"),(369,35,"Controlled doorway"),(600,160,"Copy","middle")]
    if key == "dna-to-protein-hero":
        art = (p("M19 33 Q83 18 145 38 Q203 18 261 33 V131 Q201 112 145 140 Q81 112 19 131 Z","#444")
               + p("M145 38 V140 M36 56 L120 62 M36 78 L120 85 M168 62 L242 56 M168 85 L242 78",stroke=MID)
               + p("M440 151 V65 L493 32 V65 L547 32 V65 H628 V151 Z","#444")
               + r(633,20,31,131,"#555") + "".join(r(x,92,23,29,"#555") for x in (461,501,541,581))
               + r(303,67,74,43,"#555") + p("M311 75 L340 95 L369 75",stroke=LIGHT,width=2))
        return art, ["M235 83 Q269 53 339 87 Q401 112 469 89"], [(140,165,"Original page","middle"),(340,132,"Copied message","middle"),(556,177,"Assembly","middle")]
    if key == "skin-sweat":
        art = (p("M8 110 Q120 97 230 110 T450 110 T710 110 V154 H8 Z","#414141")
               + p("M8 111 Q120 98 230 111 T450 111 T710 111",stroke=LIGHT)
               + p("M220 112 V129 Q198 150 220 157 Q252 166 256 142 Q254 130 239 130 Q223 130 223 145",stroke=MID,width=5)
               + "".join(p(f"M{x} {y} q-8 10 0 16 q8 -6 0 -16 Z","#777",MID,2) for x,y in ((220,75),(267,57),(318,34),(369,14),(415,42),(463,21)))
               + leader("M237 147 L294 180 H360 M463 21 L510 8 H582"))
        return art, ["M225 140 Q214 104 222 83 Q293 65 372 20"], [(365,184,"Sweat gland"),(586,12,"Evaporation")]
    return None
