import os, json, hashlib
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
us = os.path.join(root, "us")
banks = {}
for b in sorted(os.listdir(us)):
    h = hashlib.sha1(); files = {}
    base = os.path.join(us, b)
    for dp, dn, fn in os.walk(base):
        dn.sort()
        for f in sorted(fn):
            if f == ".gitkeep": continue
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, base).replace(os.sep, "/")
            data = open(p, "rb").read()
            files[rel] = hashlib.sha1(data).hexdigest()[:10]
            h.update(rel.encode()); h.update(data)
    banks["us/" + b] = {"rev": h.hexdigest()[:10], "files": files}
old = {}
mp = os.path.join(root, "manifest.json")
if os.path.exists(mp): old = json.load(open(mp))
ver = old.get("version", 0)
if old.get("banks") != banks: ver += 1
json.dump({"version": ver, "banks": banks}, open(mp, "w"), indent=1, sort_keys=True)
print("manifest version", ver, "banks", len(banks))
