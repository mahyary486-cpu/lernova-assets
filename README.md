# lernova-assets
Figures (SVG) and formulas (LaTeX text) for Lernova questions and lessons.
Folder per bank: us/<bank-id>/ (same ids as lernova-content/banks, e.g. g9-ch1 = math, g9c = chemistry, g9p = physics).
- figures/<id>.svg : 2D figures
- formulas.json : {"<id>": "<LaTeX>"}
- map.json : {"<question number>": "<figure id>"}  (question number = line number among questions, starting at 1)
manifest.json : per-bank revision, rebuilt by tools/build_manifest.py
