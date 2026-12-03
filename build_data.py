"""Build compact dictionary data for the PWA.

Output: app/data.json
  {
    "w": { headword: [level, [[pos, thai, [alt_thai...], en_synonyms], ...]] },
    "f": { inflected_form: lemma }
  }
level: 0 = unknown, 1..6 = A1..C2
"""
import json
import re
from collections import OrderedDict

from cefrpy import CEFRAnalyzer
from lemminflect import getAllInflections

SRC = "/home/claude/data/Yaitron/data/yaitron.ndjson"
OUT = "/home/claude/app/data.json"

LEVELS = {"A1": 1, "A2": 2, "B1": 3, "B2": 4, "C1": 5, "C2": 6}

words = OrderedDict()
with open(SRC, encoding="utf-8") as fh:
    for line in fh:
        d = json.loads(line)
        if d["lang"] != "en":
            continue
        hw = d["headword"].strip().lower()
        th = (d.get("translation") or {}).get("text", "").strip()
        if not hw or not th:
            continue
        alts = [s["text"].strip() for s in d.get("similar_translations", [])
                if s.get("lang") == "th" and s.get("text", "").strip()]
        syn = "; ".join(s.strip() for s in d.get("synonyms", []) if s.strip())
        sense = [d.get("pos", "") or "", th, alts, syn]
        senses = words.setdefault(hw, [])
        # Merge senses with the same Thai meaning (e.g. vt + vi -> v)
        dup = next((s for s in senses if s[1] == sense[1]), None)
        if dup is None:
            senses.append(sense)
        elif dup[0] != sense[0]:
            if dup[0].startswith("v") and sense[0].startswith("v"):
                dup[0] = "v"
            else:
                senses.append(sense)
        else:
            dup[2] = dup[2] + [a for a in alts if a not in dup[2]]

analyzer = CEFRAnalyzer()
out_w = {}
leveled = 0
for hw, senses in words.items():
    lvl = 0
    if re.fullmatch(r"[a-z][a-z'-]*", hw):
        try:
            label = analyzer.get_average_word_level_CEFR(hw)
            lvl = LEVELS.get(str(label), 0)
        except Exception:
            lvl = 0
    if lvl:
        leveled += 1
    # Drop empty fields to save space
    compact = []
    for pos, th, alts, syn in senses:
        item = [pos, th]
        if alts or syn:
            item.append(alts)
        if syn:
            item.append(syn)
        compact.append(item)
    out_w[hw] = [lvl, compact]

# Map inflected forms to their lemma (only for single-word headwords)
forms = {}
for hw in words:
    if not re.fullmatch(r"[a-z]+", hw):
        continue
    for tag, infl in getAllInflections(hw).items():
        for f in infl:
            f = f.lower()
            if f != hw and f not in forms:
                forms[f] = hw

with open(OUT, "w", encoding="utf-8") as fh:
    json.dump({"w": out_w, "f": forms}, fh, ensure_ascii=False, separators=(",", ":"))

print(f"headwords={len(out_w)} with_level={leveled} forms={len(forms)}")
