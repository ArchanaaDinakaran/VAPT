import glob, importlib, json, sys, os, collections, re
sys.path.insert(0, os.path.dirname(__file__))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import qb
from meta import UNITS, MODULES

for f in sorted(glob.glob("m[0-9]*.py")):
    importlib.import_module(f[:-3])

errors = []
seen = {}
counters = collections.Counter()
mods = {m["id"] for m in MODULES}
for q in qb.BANK:
    m = q["module"]
    if m not in mods: errors.append(f"bad module {m}: {q['q'][:50]}")
    key = re.sub(r"\W+", " ", q["q"].lower()).strip()
    if key in seen and q["type"] != "match":
        errors.append(f"DUP: {q['q'][:70]}")
    seen[key] = 1
    t = q["type"]
    if t in ("mcq", "output"):
        if not (0 <= q["a"] < len(q["opts"])): errors.append(f"bad answer idx: {q['q'][:60]}")
        if len(set(q["opts"])) != len(q["opts"]): errors.append(f"dup opts: {q['q'][:60]}")
        if len(q["opts"]) < 2: errors.append("few opts")
    if t == "multi":
        if not q["a"] or max(q["a"]) >= len(q["opts"]): errors.append(f"bad multi: {q['q'][:60]}")
    if t == "order" and len(q["items"]) < 3: errors.append(f"short order: {q['q'][:60]}")
    if t == "match":
        L = [p[0] for p in q["pairs"]]; R = [p[1] for p in q["pairs"]]
        if len(set(L)) != len(L) or len(set(R)) != len(R): errors.append(f"dup match: {q['q'][:60]}")
    if t == "spot" and (not q["a"] or max(q["a"]) >= len(q["lines"])): errors.append(f"bad spot: {q['q'][:60]}")
    if t == "term" and not q["answers"]: errors.append("no answers")
    if not q["exp"]: errors.append(f"no exp: {q['q'][:60]}")

# ids
for i, q in enumerate(qb.BANK):
    counters[q["module"]] += 1
    q["id"] = f"{q['module']}-{counters[q['module']]:03d}"

# answer position balance check for mcq (not tf)
pos = collections.Counter(q["a"] for q in qb.BANK if q["type"] in ("mcq", "output") and not q.get("tf"))
print("mcq answer positions (app shuffles anyway):", dict(pos))

if errors:
    print("\n".join(errors)); print(len(errors), "ERRORS"); sys.exit(1)

data = {"version": "1.0.0", "units": UNITS, "modules": MODULES, "questions": qb.BANK}
total_cards = sum(len(m["cards"]) for m in MODULES)
out = "window.VAPT_DATA = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
os.makedirs("../www", exist_ok=True)
open("../www/data.js", "w", encoding="utf-8").write(out)
print("questions:", len(qb.BANK), "cards:", total_cards, "bytes:", len(out))
print(dict(counters))
print(collections.Counter(q["type"] for q in qb.BANK))
print(collections.Counter(q["d"] for q in qb.BANK))
