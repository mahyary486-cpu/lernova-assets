# lernova-assets
Figures (SVG) and formulas (LaTeX text) for Lernova questions.
Folder per bank: us/<bank-id>/ (same ids as lernova-content/banks; g9-chN math, g9c chemistry, g9p physics).
- figures/<id>.svg : 2D figures
- formulas.json : {"<id>": "<LaTeX>"}
- map.json : {"<question number>": {"fig": "<figure id>", "when": "q" or "after", "formulas": ["<id>", ...]}}
  question number = line number among the questions of the bank (header line not counted), starting at 1.
  when = "q": show with the question. when = "after": show only after the student answers (it would reveal the answer).
manifest.json : per-bank revision, rebuilt by tools/build_manifest.py
