"""Self-contained animated SVG cards for note illustrations."""

from html import escape
from textwrap import wrap

MOTION = """<style>
  .art { transform-box: fill-box; transform-origin: center; animation: art-float 3.6s ease-in-out infinite; }
  .art-pumpheart, .art-heart, .art-cell, .art-bloodcell, .art-pump { animation-name: art-pulse; }
  .art-flow, .art-signal, .art-diffusion, .art-branch, .art-neuron,
  .art-glide, .art-gate, .art-turnstile { animation-name: art-slide; }
  .art-lungs, .art-bellows { animation-name: art-breathe; }
  .focus { animation: focus-step 6s ease-in-out infinite; animation-delay: var(--delay); }
  .meter { transform-box: fill-box; transform-origin: left center; animation: meter-step 6s ease-in-out infinite; animation-delay: var(--delay); }
  @keyframes art-float { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-3px); } }
  @keyframes art-pulse { 0%,100% { transform: scale(1); } 40% { transform: scale(1.07); } 65% { transform: scale(1); } }
  @keyframes art-slide { 0%,100% { transform: translateX(-2px); } 50% { transform: translateX(3px); } }
  @keyframes art-breathe { 0%,100% { transform: scale(0.94,0.97); } 50% { transform: scale(1.04,1.03); } }
  @keyframes focus-step { 0%,24%,100% { opacity: 0; } 5%,17% { opacity: 1; } }
  @keyframes meter-step { 0%,100% { transform: scaleX(0.15); } 17%,75% { transform: scaleX(1); } }
  @media (prefers-reduced-motion: reduce) {
    .art, .focus, .meter { animation: none !important; }
    .focus { opacity: 0; }
    .meter { transform: none; }
  }
</style>"""


def render_svg(title, description, panels, mobile, icon, rect, label):
    rows = (len(panels) + 1) // 2
    width = 360 if mobile else 800
    height = 84 + rows * 116 if mobile else 250
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
             f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
             MOTION, rect(1, 1, width-2, height-2, "#242424", 14, "#555")]
    if mobile:
        for j, line in enumerate(wrap(title, 29)):
            parts.append(label(180, 25+j*21, line, 18, "#f5f5f5"))
    else:
        parts.append(label(400, 37, title, 23, "#f5f5f5"))
    for i, (kind, caption) in enumerate(panels):
        delay = round(i * 6 / len(panels), 2)
        if mobile:
            x, y, w, h = 12+(i%2)*168, 68+(i//2)*116, 164, 108
            art_x, art_y, scale = x+37, y+1, .75
            text_y, meter_y = y+91, y+98
        else:
            step = 740 / len(panels)
            x, y, w, h = round(34+i*step, 2), 57, round(step-8, 2), 165
            art_x, art_y, scale = round(x+(w-120)/2, 2), 69, 1
            text_y, meter_y = 194, 207
        parts.append(rect(x, y, w, h, "#f2f2f2", 11, "#bcbcbc"))
        parts.append(f'<rect class="focus" style="--delay:-{delay}s" x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" rx="9" fill="none" stroke="#555" stroke-width="3"/>')
        parts.append(f'<g transform="translate({art_x} {art_y}) scale({scale})"><g class="art art-{kind}">{icon(kind)}</g></g>')
        parts.append(label(round(x+w/2, 2), text_y, caption, 14 if mobile else 15 if len(panels)>4 else 17))
        mw = round(w * .58, 2)
        mx = round(x+(w-mw)/2, 2)
        parts.append(rect(mx, meter_y, mw, 3, "#d2d2d2", 2))
        parts.append(f'<rect class="meter" style="--delay:-{delay}s" x="{mx}" y="{meter_y}" width="{mw}" height="3" rx="2" fill="#777"/>')
    return "".join(parts) + "</svg>\n"
