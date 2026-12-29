"""Contact sheets for robot results: 8 products per sheet, MAIN | BOX side by side, title + barcode above.
usage: python3 contact.py results/<job>.json [...]  -> runs/2026-12-29-b2/cs/sheet_NNN.jpg + cs/index.json"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
D = "runs/2026-12-29-b2/"
prod = []
T = {p["bc"]: p["title"] for p in json.load(open(D + "P.json"))}
for _m in [{"bc":p["bc"],"title":p["title"]} for p in json.load(open("runs/2026-12-29-b2/P.json"))+json.load(open("runs/2026-12-29-b1/P.json"))]:
    T.setdefault(_m["bc"], _m["title"])
T["8886467015588"]="Lifebuoy Professional Antibacterial Hand Wipes 150 Sheets"; T["3607346891964"]="Pierre Cardin Pour Femme L'Intense Body Lotion 150ml"
items = []
for f in sys.argv[1:]:
    items += json.load(open(f))["items"]
os.makedirs(D + "cs", exist_ok=True)
S, H = 360, 46
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
except Exception:
    font = ImageFont.load_default()
index = {}
n = 0
for s in range(0, len(items), 8):
    ch = items[s:s + 8]
    n += 1
    W = 2 * (2 * S + 30)
    sheet = Image.new("RGB", (W, 4 * (S + H) + 10), "#9a9a9a")
    d = ImageDraw.Draw(sheet)
    for i, it in enumerate(ch):
        x0 = (i % 2) * (2 * S + 30) + 5
        y0 = (i // 2) * (S + H) + 5
        bc = it["barcode"]
        d.text((x0 + 2, y0 + 2), f"#{s + i + 1} {bc}", fill="black", font=font)
        d.text((x0 + 2, y0 + 20), T.get(bc, "?")[:80], fill="black", font=font)
        for j, k in enumerate(["main", "box"]):
            im = it.get("images", {}).get(k)
            if not im or not os.path.exists(im["path"]):
                d.text((x0 + j * S + 120, y0 + H + 150), f"NO {k.upper()}", fill="red", font=font)
                continue
            I = Image.open(im["path"]).convert("RGB")
            I.thumbnail((S - 6, S - 6))
            sheet.paste(I, (x0 + j * S + 3, y0 + H))
            d.text((x0 + j * S + 6, y0 + H + 2), k.upper(), fill="blue", font=font)
        index[bc] = dict(n=s + i + 1, sheet=n, title=T.get(bc, "?"), has=[k for k in ("main", "box") if k in it.get("images", {})],
                         problems=it.get("problems", []))
    sheet.save(D + f"cs/sheet_{n:03d}.jpg", quality=80)
json.dump(index, open(D + "cs/index.json", "w"), ensure_ascii=False, indent=0)
print(n, "sheets,", len(items), "items")
