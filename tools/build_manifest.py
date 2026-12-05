import os, json, hashlib
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
banks = {}
us = os.path.join(root, "us")
for b in sorted(os.listdir(us)):
    h = hashlib.sha1(); n = 0
    for dp, dn, fn in os.walk(os.path.join(us, b)):
        dn.sort()
        for f in sorted(fn):
            if f == ".gitkeep": continue
            p = os.path.join(dp, f); n += 1
            h.update(os.path.relpath(p, us).encode()); h.update(open(p, "rb").read())
    banks["us/" + b] = {"rev": h.hexdigest()[:10], "files": n}
old = {}
mp = os.path.join(root, "manifest.json")
if os.path.exists(mp): old = json.load(open(mp))
ver = old.get("version", 0)
if old.get("banks") != banks: ver += 1
json.dump({"version": ver, "banks": banks}, open(mp, "w"), indent=1, sort_keys=True)
print("manifest version", ver, "banks", len(banks))
