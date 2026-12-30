"""Writes the two pages as Webflow clipboard data (home.json, subscribe.json) for pasting into the Designer.
Class names match the component names in the design."""
import json, uuid

SITE, CDN = "6b33bf693db6e17f08689587", "https://cdn.prod.website-files.com/6b33bf693db6e17f08689587"
ART = {"hero": "6b33bfbe31efb91cb16ff9f8", "quiet-harbor": "6b33bfbe7f3172b9ed78cf33", "high-meadow": "6b33bfbe6458f7fe8ada96a8", "morning-tide": "6b33bfbe70384575c73de5f5"}
INK, CREAM, PAPER, RUST, SAGE, GOLD = "#1f2a24", "#f4eee2", "#fffaf0", "#b5532f", "#8a9a82", "#d9a45b"
LINE, SOFT = "rgba(31,42,36,0.12)", "rgba(31,42,36,0.75)"
SERIF, SANS = "Fraunces, sans-serif", "Inter, sans-serif"

def sides(prop, *v):
    v = (v * 4)[:4] if len(v) == 1 else (v[0], v[1], v[0], v[1]) if len(v) == 2 else v
    return {f"{prop}-{s}": x for s, x in zip(("top", "right", "bottom", "left"), v)}
pad = lambda *v: sides("padding", *v)
mar = lambda *v: sides("margin", *v)
def radius(r): return {f"border-{c}-radius": r for c in ("top-left", "top-right", "bottom-right", "bottom-left")}
def border(w, colour, where=("top", "right", "bottom", "left")):
    return {f"border-{s}-{k}": v for s in where for k, v in (("width", w), ("style", "solid"), ("color", colour))}
def flex(direction="row", gap="0px", **extra): return {"display": "flex", "flex-direction": direction, "grid-column-gap": gap, "grid-row-gap": gap, **extra}
def grid(cols, gap): return {"display": "grid", "grid-template-columns": cols, "grid-template-rows": "auto", "grid-column-gap": gap, "grid-row-gap": gap}
def head(size, **extra): return {"font-family": SERIF, "font-weight": "600", "font-size": size, "line-height": "1.1", **mar("0px"), **extra}
def box(maxw="1148px", **extra): return {"width": "100%", "max-width": maxw, "margin-left": "auto", "margin-right": "auto", "padding-left": "24px", "padding-right": "24px", **extra}

BUTTON = {"display": "inline-block", **pad("13px", "28px"), **radius("999px"), **border("2px", RUST), "background-color": RUST, "color": "#ffffff", "font-size": "16px", "font-weight": "600", "line-height": "1.3", "text-align": "center", "text-decoration": "none"}

# name: (desktop styles, {breakpoint: styles})   medium <= 991px, small <= 767px
CSS = {
 "page": ({"background-color": CREAM, "color": INK, "font-family": SANS, "font-size": "17px", "line-height": "1.65"}, {}),
 "navbar": ({"position": "sticky", "top": "0px", "z-index": "5", "background-color": CREAM, **border("1px", LINE, ("bottom",))}, {}),
 "navbar-inner": ({**box(), **flex(gap="32px", **{"align-items": "center"}), "height": "76px"}, {}),
 "logo": ({**head("25px"), "margin-right": "auto", "color": INK, "text-decoration": "none"}, {}),
 "nav-link": ({"color": INK, "font-size": "15px", "font-weight": "500", "text-decoration": "none"}, {"small": {"display": "none"}}),
 "button": (BUTTON, {}),
 "button-outline": ({**BUTTON, "background-color": "transparent", "color": INK, **border("2px", INK)}, {}),
 "button-light": ({**BUTTON, "background-color": CREAM, "color": INK, **border("2px", CREAM)}, {}),
 "hero": ({**box(), **grid("1.1fr 1fr", "48px"), "align-items": "center", "padding-top": "64px", "padding-bottom": "88px"}, {"medium": {"grid-template-columns": "1fr", "padding-top": "40px"}}),
 "eyebrow": ({"color": RUST, "font-size": "13px", "font-weight": "600", "letter-spacing": "2px", "text-transform": "uppercase", **mar("0px", "0px", "16px", "0px")}, {}),
 "eyebrow-gold": ({"color": GOLD, "font-size": "13px", "font-weight": "600", "letter-spacing": "2px", "text-transform": "uppercase", **mar("0px", "0px", "16px", "0px")}, {}),
 "hero-title": (head("76px"), {"medium": {"font-size": "60px"}, "small": {"font-size": "42px"}}),
 "lead": ({"font-size": "19px", "color": SOFT, "max-width": "520px", **mar("24px", "0px", "32px", "0px")}, {}),
 "actions": (flex(gap="14px", **{"flex-wrap": "wrap"}), {}),
 "facts": ({**flex(gap="36px", **{"flex-wrap": "wrap"}), "margin-top": "40px", "padding-top": "28px", **border("1px", LINE, ("top",))}, {}),
 "fact-title": (head("21px"), {}),
 "fact-text": ({"font-size": "14px"}, {}),
 "hero-art": ({"width": "100%"}, {}),
 "section": ({"padding-top": "88px", "padding-bottom": "88px"}, {"small": {"padding-top": "64px", "padding-bottom": "64px"}}),
 "section-dark": ({"padding-top": "88px", "padding-bottom": "88px", "background-color": INK, "color": CREAM}, {"small": {"padding-top": "64px", "padding-bottom": "64px"}}),
 "container": (box(), {}),
 "container-narrow": (box("868px"), {}),
 "section-title": ({**head("46px"), "margin-bottom": "44px"}, {"small": {"font-size": "30px"}}),
 "coffee-grid": (grid("1fr 1fr 1fr", "28px"), {"medium": {"grid-template-columns": "1fr", "max-width": "460px", "margin-left": "auto", "margin-right": "auto"}}),
 "coffee-card": ({"background-color": PAPER, **radius("28px"), **pad("14px", "14px", "26px", "14px")}, {}),
 "coffee-art": ({"width": "100%", "display": "block"}, {}),
 "coffee-body": (pad("20px", "12px", "0px", "12px"), {}),
 "card-title": (head("24px"), {}),
 "coffee-notes": ({"color": SOFT, "font-size": "16px", **mar("8px", "0px", "18px", "0px")}, {}),
 "coffee-meta": ({**flex(**{"justify-content": "space-between", "align-items": "center"}), "padding-top": "16px", "font-size": "14px", **border("1px", LINE, ("top",))}, {}),
 "coffee-price": ({"font-size": "17px", "font-weight": "600"}, {}),
 "step-grid": (grid("1fr 1fr 1fr", "28px"), {"medium": {"grid-template-columns": "1fr"}}),
 "step": ({"padding-top": "24px", **border("1px", "rgba(244,238,226,0.2)", ("top",))}, {}),
 "step-number": ({**head("44px"), "color": GOLD, "font-weight": "500", "margin-bottom": "14px"}, {}),
 "step-text": ({"color": "rgba(244,238,226,0.75)", **mar("10px", "0px", "0px", "0px")}, {}),
 "faq-item": ({**pad("20px", "0px"), **border("1px", LINE, ("bottom",))}, {}),
 "faq-question": ({"font-size": "18px", "font-weight": "600"}, {}),
 "faq-answer": ({"color": SOFT, **mar("10px", "0px", "0px", "0px")}, {}),
 "cta": ({"background-color": RUST, "color": "#ffffff", "text-align": "center", **radius("32px"), **pad("64px", "32px")}, {}),
 "cta-title": (head("46px"), {"small": {"font-size": "30px"}}),
 "cta-text": (mar("14px", "0px", "28px", "0px"), {}),
 "footer": ({"margin-top": "88px", **pad("40px", "0px"), "font-size": "15px", **border("1px", LINE, ("top",))}, {}),
 "footer-inner": ({**box(), **flex(gap="20px", **{"justify-content": "space-between", "align-items": "center", "flex-wrap": "wrap"})}, {}),
 "intro": ({**box(), "text-align": "center", "padding-top": "72px"}, {}),
 "intro-text": ({"font-size": "19px", "color": SOFT, **mar("20px", "0px", "0px", "0px")}, {}),
 "plan-grid": ({**grid("1fr 1fr 1fr", "28px"), "padding-top": "8px"}, {"medium": {"grid-template-columns": "1fr", "max-width": "460px", "margin-left": "auto", "margin-right": "auto"}}),
 "plan-card": ({**flex("column"), "background-color": PAPER, **radius("28px"), **pad("36px", "30px")}, {}),
 "plan-card-featured": ({**flex("column"), "background-color": INK, "color": CREAM, **radius("28px"), **pad("36px", "30px")}, {"medium": {"order": "-1"}}),
 "plan-badge": ({"align-self": "flex-start", "background-color": GOLD, "color": INK, **radius("999px"), **pad("4px", "14px"), "font-size": "13px", "font-weight": "600", "margin-bottom": "12px"}, {}),
 "plan-price": ({**head("52px"), **mar("18px", "0px", "0px", "0px")}, {}),
 "plan-period": ({"font-size": "15px", "margin-bottom": "18px"}, {}),
 "plan-feature": ({**pad("9px", "0px"), **border("1px", "rgba(138,154,130,0.35)", ("top",))}, {}),
 "plan-action": ({"margin-top": "auto", "padding-top": "30px", **flex("column")}, {}),
 "signup-panel": ({"background-color": PAPER, "text-align": "center", **radius("32px"), **pad("48px", "32px")}, {}),
}

uid = lambda *k: str(uuid.uuid5(uuid.NAMESPACE_URL, "emberfold/" + "/".join(map(str, k))))
less = lambda d: " ".join(f"{k}: {v};" for k, v in d.items())

def page(tree, name):
    nodes, used, count = [], [], [0]
    def add(item):
        count[0] += 1
        nid = uid(name, count[0])
        if isinstance(item, str):
            nodes.append({"_id": nid, "text": True, "v": item}); return nid
        kind, tag, cls, kids, extra = item
        if cls not in used: used.append(cls)
        node = {"_id": nid, "type": kind, "tag": tag, "classes": [uid("style", cls)], "children": [], "data": {"tag": tag, "text": bool(kids) and all(isinstance(k, str) for k in kids), **extra}}
        nodes.append(node)
        node["children"] = [add(k) for k in kids]
        return nid
    add(tree)
    styles = [{"_id": uid("style", c), "fake": False, "type": "class", "name": c, "namespace": "", "comb": "", "styleLess": less(CSS[c][0]), "variants": {b: {"styleLess": less(v)} for b, v in CSS[c][1].items()}, "children": []} for c in used]
    return {"type": "@webflow/XscpData", "payload": {"nodes": nodes, "styles": styles, "assets": [], "ix1": [], "ix2": {"interactions": [], "events": [], "actionLists": []}}, "meta": {"unlinkedSymbolCount": 0, "droppedLinks": 0, "dynBindRemovedCount": 0, "dynListBindRemovedCount": 0, "paginationRemovedCount": 0}}

div = lambda cls, *kids, id=None: ("Block", "div", cls, list(kids), {"attr": {"id": id}} if id else {})
section = lambda cls, *kids, id=None: ("Section", "section", cls, list(kids), {"attr": {"id": id}} if id else {})
h = lambda level, cls, t: ("Heading", f"h{level}", cls, [t], {})
p = lambda cls, t: ("Paragraph", "p", cls, [t], {})
link = lambda cls, t, url: ("Link", "a", cls, [t], {"button": False, "block": "", "link": {"mode": "external", "url": url}})
def img(cls, art, alt):
    return ("Image", "img", cls, [], {"img": {"id": ART[art]}, "attr": {"src": f"{CDN}/{ART[art]}_{art}.svg", "alt": alt, "loading": "eager", "width": "auto", "height": "auto"}, "srcsetDisabled": True, "sizes": []})

NAV = div("navbar", div("navbar-inner", link("logo", "Emberfold", "/"), link("nav-link", "Coffees", "/#coffees"), link("nav-link", "How it works", "/#how"), link("nav-link", "Questions", "/#questions"), link("button", "Subscribe", "/subscribe")))
FOOTER = div("footer", div("footer-inner", link("logo", "Emberfold", "/"), div("fact-text", "Small-batch coffee, roasted to order."), div("fact-text", "© 2026 Emberfold Coffee")))

def coffee(art, name, notes, roast, price):
    return div("coffee-card", img("coffee-art", art, f"Bag of {name} coffee"), div("coffee-body", h(3, "card-title", name), p("coffee-notes", notes), div("coffee-meta", div("fact-text", f"{roast} roast"), div("coffee-price", price))))
step = lambda n, title, text: div("step", div("step-number", n), h(3, "card-title", title), p("step-text", text))
faq = lambda q, a: div("faq-item", div("faq-question", q), p("faq-answer", a))
fact = lambda t, s: div("fact", div("fact-title", t), div("fact-text", s))
CSS["fact"] = ({"display": "block"}, {})

HOME = div("page", NAV,
  div("hero", div("hero-copy", p("eyebrow", "Small-batch coffee subscription"), h(1, "hero-title", "Coffee roasted the week you drink it."), p("lead", "Three coffees, roasted to order and sent to your door as often as you like."),
        div("actions", link("button", "Choose a plan", "/subscribe"), link("button-outline", "See the coffees", "#coffees")),
        div("facts", fact("Roasted to order", "Not from a shelf"), fact("Whole or ground", "Your choice"), fact("No lock-in", "Pause any time"))),
      img("hero-art", "hero", "A bag of Emberfold coffee beside a steaming cup")),
  section("section", div("container", p("eyebrow", "The line-up"), h(2, "section-title", "Three coffees, one for each mood"),
      div("coffee-grid", coffee("morning-tide", "Morning Tide", "Chocolate and orange. An easy first cup.", "Medium", "$14"), coffee("quiet-harbor", "Quiet Harbor", "Caramel and hazelnut. Rich with milk.", "Dark", "$15"), coffee("high-meadow", "High Meadow", "Berry and honey. Bright and clean.", "Light", "$16"))), id="coffees"),
  section("section-dark", div("container", p("eyebrow-gold", "How it works"), h(2, "section-title", "From roaster to cup in three steps"),
      div("step-grid", step("01", "Choose", "Pick a coffee and how often you want it."), step("02", "We roast", "Your beans are roasted in the week they ship."), step("03", "You brew", "The bag arrives at your door, ready to open."))), id="how"),
  section("section", div("container-narrow", p("eyebrow", "Questions"), h(2, "section-title", "Before you subscribe"),
      faq("Can I pause or cancel?", "Yes, at any time. There is no minimum term."), faq("Whole beans or ground?", "Either. Tell us how you brew and we grind to match."), faq("Can I switch coffees?", "Yes. Change your coffee before the next bag is roasted.")), id="questions"),
  div("container", div("cta", h(2, "cta-title", "Better mornings, on repeat."), p("cta-text", "Start with one bag a month and change it whenever you like."), link("button-light", "See the plans", "/subscribe"))),
  FOOTER)
CSS["hero-copy"] = ({"display": "block"}, {})

def plan(name, price, features, featured=False):
    badge = [div("plan-badge", "Recommended")] if featured else []
    return div("plan-card-featured" if featured else "plan-card", *badge, h(3, "card-title", name), div("plan-price", price), div("plan-period", "a month"), *[div("plan-feature", f) for f in features], div("plan-action", link("button" if featured else "button-outline", f"Choose {name.lower()}", "#signup")))

SUBSCRIBE = div("page", NAV,
  div("intro", p("eyebrow", "Plans"), h(1, "hero-title", "Pick your rhythm."), p("intro-text", "Every plan is roasted to order. Pause or cancel any time.")),
  section("section", div("container", div("plan-grid", plan("One bag", "$14", ["250 g, once a month", "Any of the three coffees", "Whole beans or ground"]), plan("Two bags", "$26", ["250 g, every two weeks", "Mix your coffees", "Whole beans or ground"], True), plan("Office", "$48", ["1 kg, once a month", "Mix your coffees", "Ground for your machine"])))),
  div("container-narrow", div("signup-panel", h(2, "section-title", "Sign-ups open soon"), p("faq-answer", "We are not taking orders yet. Have a look at the coffees in the meantime."), div("actions-centred", link("button", "See the coffees", "/#coffees"))), id="signup"),
  FOOTER)
CSS["actions-centred"] = ({"margin-top": "24px"}, {})

for name, tree in (("home", HOME), ("subscribe", SUBSCRIBE)):
    data = page(tree, name)
    json.dump(data, open(f"{name}.json", "w"))
    print(name, len(data["payload"]["nodes"]), "nodes,", len(data["payload"]["styles"]), "classes")
