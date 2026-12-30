"""Merged listings: add a new size / shade to a listing that already exists, instead of drafting a new product.
See RUNBOOK.md, "Step M". Pure helpers: nothing here talks to Shopify, Sheets or Drive.

  key(title)                          -> (base key, size, shade) used to recognise the same product in another size
  detect(items, website, ebay=())     -> which new items belong to a listing that is already on the website
  merged_title(title)                 -> title without its size / shade
  merged_copy(product, options, kind) -> title, descriptionHtml, seo for the merged listing (size details only)
  order(options)                      -> options smallest to largest (sizes) or as given (shades)
"""
import html as _html, re, unicodedata

SIZE = re.compile(r"\b\d+(?:\.\d+)? ?(?:ml|gr?|kg|l|oz)\b", re.I)
SKIP = {"spray", "natural", "perfumes", "parfums", "the", "and", "for", "travel", "refillable"}
SAME = {"men": "man", "women": "woman"}

def key(t):
    """Same rules as the 30/12/2026 match of the supplier's unrated list. Gift sets return shade='giftset'."""
    t = unicodedata.normalize("NFD", t.replace(" – ", " - ").replace(" — ", " - "))
    t = re.sub(r"\s+", " ", re.sub(r"[\u0300-\u036f]", "", t).lower())
    if re.search(r"gift ?set", t):
        return _words(re.split(r"gift ?set", t)[0] + " giftset"), "", "giftset"
    m = re.match(r"^(.*?\S) - +(.+)$", t)
    t, shade = (m.group(1), m.group(2)) if m else (t, "")
    size = "+".join(x.replace(" ", "") for x in SIZE.findall(t + " " + shade))
    return _words(SIZE.sub(" ", t)), size, re.sub(r"[^a-z0-9./ ]", "", SIZE.sub("", shade)).strip()

def _words(t):
    t = re.sub(r"[^a-z0-9]+", " ", re.sub(r"['’?`]", "", t))
    return " ".join(sorted(SAME.get(w, w) for w in t.split() if w not in SKIP))

def detect(items, website, ebay=()):
    """items = [{barcode, name}], website = [{title, pid}] (every non-archived listing: Pre-Claude Listings D+F and
    Drafts Stock and Price Changes B+E), ebay = titles Listed on eBay.
    Returns [{barcode, name, action, pids, size, shade, why}], action one of:
      new        nothing like it on the website: draft it as normal
      duplicate  same size and shade already listed
      merge      joins exactly one listing (pids[0])
      hold       that listing is live on eBay: leave alone (owner's rule)
      decide     several separate listings, or a gift set: the owner chooses"""
    idx = {}
    for w in website:
        k, size, shade = key(w["title"])
        idx.setdefault(k, []).append((size, shade, str(w["pid"])))
    eb = {key(t)[0] for t in ebay}
    out = []
    for it in items:
        k, size, shade = key(it["name"])
        hits = idx.get(k, [])
        pids = sorted({h[2] for h in hits})
        if not hits: a, why = "new", ""
        elif shade == "giftset": a, why = "decide", "gift set of a line already listed: check it is not the same set"
        elif any(h[0] == size and h[1] == shade for h in hits): a, why = "duplicate", "same size and shade already listed"
        elif k in eb: a, why = "hold", "listing is live on eBay"
        elif len(pids) > 1: a, why = "decide", f"{len(pids)} separate listings exist"
        else: a, why = "merge", ""
        out.append({"barcode": it["barcode"], "name": it["name"], "action": a, "pids": pids, "size": size, "shade": shade, "why": why})
    return out

def merged_title(title, drop_size=True):
    """Shade / option listings whose options are all the same size keep that size in the title (drop_size=False)."""
    t = re.split(r" [–—-] ", title)[0]
    return re.sub(r"\s+", " ", SIZE.sub("", t) if drop_size else t).strip(" –-,")

def _ml(s):
    m = re.match(r"(\d+(?:\.\d+)?) ?(ml|gr?|kg|l|oz)", s, re.I)
    if not m: return None
    return float(m.group(1)) * {"l": 1000, "kg": 1000}.get(m.group(2).lower(), 1)

def order(options):
    return sorted(options, key=_ml) if all(_ml(o) is not None for o in options) else list(options)

def join(xs, last="and"):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]

def _size_answer(opts, fragrance):
    bands = [[], [], []]
    for o in opts:
        v = _ml(o); bands[0 if v <= 35 else 1 if v < 75 else 2].append(o)
    if not fragrance:
        return f"It comes in {join(opts)}. The smaller size is handy for trying it or for travel, and the larger size suits regular use. Tap a size to see its photos and price."
    say = [("is the travel size, small enough for a handbag or hand luggage", "are the travel sizes, small enough for a handbag or hand luggage"),
           ("is a handy everyday size that is easy to carry or keep at work", "are handy everyday sizes that are easy to carry or keep at work"),
           ("is the full-size bottle for regular wear", "are the full-size bottles for regular wear")]
    s = " ".join(f"{join(b)} {say[i][len(b) > 1]}." for i, b in enumerate(bands) if b)
    return s + " Tap a size to see its photos and price."

FAQ_OLD = re.compile(r"<h3>\s*(?:Which (?:size|shade|option) should I choose\?|Is the scent the same in every size\?|Which (?:shades|options) are available\?)\s*</h3>\s*<p>.*?</p>\s*", re.S | re.I)

def merged_copy(p, options, kind="size", fragrance=True):
    """p = {title, descriptionHtml, seo:{title, description}} as read live. options = every option after the merge.
    Only size / shade details change: scent, ingredients, claims and tone stay as they are.
    'check' lists places that still name one size: edit those by hand before sending."""
    opts = order(options) if kind == "size" else list(options)
    drop = kind == "size" or any(SIZE.search(o) for o in opts)  # e.g. "Mohra 450ml" next to 300ml scents
    title, d = merged_title(p["title"], drop), p["descriptionHtml"]
    if kind == "size":
        d, n = re.subn(r"(<strong>\s*(?:Volume|Size|Net weight|Weight)\s*:\s*</strong>)[^<]*", lambda m: f"{m.group(1)} {join(opts)}", d, flags=re.I)
        spec = f"<li><strong>Volume:</strong> {join(opts)}</li>"
        faqs = [("Which size should I choose?", _size_answer(opts, fragrance))]
        if fragrance:
            faqs.append(("Is the scent the same in every size?", f"Yes. The fragrance is the same in {join(opts)}. Only the size of the bottle changes, so you can start small and move up later."))
    else:
        d, n = re.subn(r"(<strong>\s*(?:Shades?|Colou?rs?|Options?|Scents?)\s*:\s*</strong>)[^<]*", lambda m: f"{m.group(1)} {_html.escape(join(opts))}", d, flags=re.I)
        word = "Shades" if kind == "shade" else "Options"
        spec = f"<li><strong>{word}:</strong> {_html.escape(join(opts))}</li>"
        faqs = [(f"Which {word.lower()} are available?", f"{_html.escape(join(opts))}. Tap one to see its photos and price.")]
    if not n:  # no such line yet: put it at the end of Product Specifications / Key details
        d, n = re.subn(r"(<h2>\s*(?:Product Specifications|Key details)\s*</h2>\s*<ul>.*?)(</ul>)", lambda m: m.group(1) + spec + m.group(2), d, count=1, flags=re.S | re.I)
    # "... Eau de Parfum 100ml is ..." -> "... Eau de Parfum is ..." in running text (not in the spec line or FAQs above)
    head, sep, tail = d.partition("<h2")
    if drop: head = re.sub(r"(?<=[A-Za-z)]) \d+(?:\.\d+)? ?(?:ml|g)\b(?= (?:is|for|by|from|with|opens|brings|captures|blends|combines)\b|[,.<])", "", head)
    d = FAQ_OLD.sub("", head + sep + tail)
    add = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in faqs)
    if re.search(r"<h2>\s*(?:Frequently Asked Questions|FAQ)", d, re.I): d = d.rstrip() + add
    else: d = d.rstrip() + "<h2>Frequently Asked Questions</h2>" + add
    strip = lambda s: re.sub(r"\s+([,.|])", r"\1", re.sub(r"\s{2,}", " ", SIZE.sub("", s or "") if drop else s or "")).replace("|", " |").replace("  ", " ").strip(" |–-")
    seo = p.get("seo") or {}
    st = strip(seo.get("title")) or title
    if kind != "size": st = re.sub(r"\s+", " ", re.split(r" [–—] ", st)[0]).strip()
    out = {"title": title, "descriptionHtml": d, "seo": {"title": st, "description": strip(seo.get("description"))}, "options": opts, "check": []}
    body = re.sub(r"<li>\s*<strong>\s*(?:Volume|Size|Net weight|Weight)\s*:.*?</li>", "", d.replace(add, ""), flags=re.S | re.I)
    for m in SIZE.finditer(re.sub(r"<[^>]+>", " ", body)) if drop else ():
        t = re.sub(r"<[^>]+>", " ", body); out["check"].append("description: …" + t[max(0, m.start() - 45):m.end() + 30].strip() + "…")
    if len(out["seo"]["title"]) > 60: out["check"].append("SEO title over 60 characters")
    if not 120 <= len(out["seo"]["description"]) <= 160: out["check"].append(f"meta description is {len(out['seo']['description'])} characters (aim 140-155)")
    if not n: out["check"].append("no specification list found: add the sizes by hand")
    return out
