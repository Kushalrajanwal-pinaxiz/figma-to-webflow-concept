"""Original flat artwork for the site. Run: python3 art.py"""
INK, CREAM, RUST, SAGE, GOLD = "#1F2A24", "#F4EEE2", "#B5532F", "#8A9A82", "#D9A45B"

def svg(name, w, h, body, label):
    open(f"art/{name}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{body}</svg>\n')

def bean(x, y, s=1, angle=0, fill="#5A3424"):
    return (f'<g transform="translate({x} {y}) rotate({angle}) scale({s})"><ellipse rx="15" ry="21" fill="{fill}"/>'
            f'<path d="M1-19C-9-8 10 7-1 19" stroke="#2E1A12" stroke-width="3.5" fill="none" stroke-linecap="round"/></g>')

def bag(x, y, colour, name, motif, accent=CREAM):
    art = {
        "tide": f'<circle cx="110" cy="150" r="30" fill="{GOLD}"/>' + "".join(
            f'<path d="M62 {y0}q12-10 24 0t24 0 24 0 24 0" stroke="{colour}" stroke-width="5" fill="none" stroke-linecap="round"/>' for y0 in (160, 173, 186)),
        "harbor": f'<path d="M110 112l34 62H76z" fill="{colour}"/><path d="M110 118v66" stroke="{GOLD}" stroke-width="4"/><path d="M62 186q24 14 48 0t48 0" stroke="{colour}" stroke-width="5" fill="none" stroke-linecap="round"/>',
        "meadow": f'<path d="M56 188q32-58 62-22 18-32 46 22z" fill="{colour}"/><circle cx="142" cy="130" r="17" fill="{GOLD}"/>',
    }[motif]
    return (f'<g transform="translate({x} {y})">'
            f'<ellipse cx="110" cy="318" rx="104" ry="12" fill="#000" opacity=".12"/>'
            f'<path d="M24 34h172l14 262q1 18-18 18H28q-19 0-18-18z" fill="{colour}"/>'
            f'<path d="M24 34h30L44 314H28q-19 0-18-18z" fill="#fff" opacity=".08"/>'
            f'<path d="M28 8h164l4 34H24z" fill="{colour}"/><path d="M28 8h164l4 34H24z" fill="#000" opacity=".18"/>'
            f'<path d="M34 20h152" stroke="{accent}" stroke-width="3" stroke-dasharray="3 7" opacity=".6"/>'
            f'<rect x="42" y="88" width="136" height="180" rx="68" fill="{CREAM}"/>{art}'
            f'<g fill="{INK}" text-anchor="middle" font-family="Georgia,serif"><text x="110" y="220" font-size="17" font-weight="700">{name}</text>'
            f'<text x="110" y="240" font-size="10" letter-spacing="3" font-family="Helvetica,Arial,sans-serif">EMBERFOLD</text></g></g>')

BAGS = [("morning-tide", RUST, "Morning Tide", "tide", "#F6D9C4"), ("quiet-harbor", INK, "Quiet Harbor", "harbor", "#E8D9B5"), ("high-meadow", "#6F8268", "High Meadow", "meadow", "#E3EBDD")]
for slug, colour, name, motif, tint in BAGS:
    svg(slug, 360, 380, f'<rect width="360" height="380" rx="24" fill="{tint}"/>{bag(70, 34, colour, name, motif)}'
        + bean(52, 326, .9, -35) + bean(310, 344, .75, 40) + bean(322, 70, .6, 20), f"Bag of {name} coffee")

cup = (f'<ellipse cx="420" cy="470" rx="112" ry="16" fill="#000" opacity=".12"/><path d="M478 370q58-4 48 36t-62 36" stroke="{CREAM}" stroke-width="20" fill="none"/>'
       f'<path d="M340 350h156l-12 92q-8 30-66 30t-66-30z" fill="{CREAM}"/><ellipse cx="418" cy="350" rx="78" ry="17" fill="#fff"/><ellipse cx="418" cy="352" rx="64" ry="11" fill="#6B3F2A"/>'
       + "".join(f'<path d="M{x} 322q-20-24 0-46t0-46" stroke="{CREAM}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>' for x in (392, 430)))
svg("hero", 560, 560, f'<circle cx="280" cy="280" r="268" fill="{SAGE}"/><circle cx="280" cy="280" r="214" fill="#9DAB95"/>'
    f'<circle cx="398" cy="150" r="66" fill="{GOLD}"/>' + bag(96, 118, RUST, "Morning Tide", "tide") + cup
    + bean(92, 462, 1.2, -30) + bean(136, 494, .95, 55) + bean(512, 250, 1, 30) + bean(58, 196, .8, -50), "A bag of Emberfold coffee beside a steaming cup")
