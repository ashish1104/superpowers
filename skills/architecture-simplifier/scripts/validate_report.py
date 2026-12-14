#!/usr/bin/env python3
"""Mechanical validator for architecture-simplification reports.
Usage: python validate_report.py REPORT.md [--repo-root .]
Exit code 1 if any ERROR. Does not judge quality; it checks structure, traceability, and citations."""
import argparse, re, sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("report")
ap.add_argument("--repo-root", default=".")
a = ap.parse_args()
root = Path(a.repo_root).resolve()
text = Path(a.report).read_text(encoding="utf-8")
errors, warns = [], []
E = errors.append
W = warns.append

REQ_FIELDS = ["Priority", "Size", "Evidence status", "Traces to", "Problem and evidence",
              "Proposed end state", "Preserved requirements and contracts", "Affected paths",
              "Preconditions", "Risk and blast radius", "Validation plan", "Rollback",
              "Priority rationale"]
P1_FIELDS = ["Status-quo cost", "Key assumption and failure impact", "Revert reverses data effects"]

def meta(label):
    m = re.search(r"\*\*" + re.escape(label) + r":\*\*\s*(.+)", text)
    return m.group(1).strip() if m else None

status = meta("Report status")
if not status or "post-gate" not in status:
    E("Report status must be 'post-gate' after Step 10.")
indep = meta("Gate independence") or ""
conf = meta("Overall confidence") or ""
if not indep:
    E("Missing 'Gate independence' in metadata.")
if "self-run" in indep and conf.startswith("High"):
    E("Overall confidence cannot be High with a self-run gate.")
if not conf:
    E("Missing 'Overall confidence' in metadata.")

req = {}
for line in text.splitlines():
    m = re.match(r"^\|\s*((?:FR|NFR|INV)-\d+)\s*\|(.*)\|\s*$", line)
    if m:
        cells = [c.strip() for c in m.group(2).split("|")]
        st = next((c for c in cells if re.fullmatch(r"(Verified|Inferred|Unknown)", c)), None)
        if not st:
            E(f"{m.group(1)}: status must be exactly Verified, Inferred, or Unknown.")
        req[m.group(1)] = st
if not req:
    E("No FR/NFR/INV rows found in the requirements model.")

unknown_ids = set(re.findall(r"\bU-\d+\b", text))

blocks = re.split(r"(?m)^### (ASR-\d+)\b", text)
asrs = {}
for i in range(1, len(blocks), 2):
    asrs[blocks[i]] = blocks[i + 1]
if not asrs:
    E("No ASR recommendations found.")

def field(body, name):
    m = re.search(r"\*\*" + re.escape(name) + r":\*\*\s*(.*?)(?=\n\*\*[A-Z][^*\n]*:\*\*|\n#{1,3} |\Z)", body, re.S)
    return m.group(1).strip() if m else None

p1_ids = []
for aid, body in asrs.items():
    for f in REQ_FIELDS:
        v = field(body, f)
        if v is None or not v or v.lower() in ("tbd", "todo"):
            E(f"{aid}: missing or empty field '{f}'.")
    pr = field(body, "Priority") or ""
    prio = re.match(r"(P[0-3])", pr)
    if not prio:
        E(f"{aid}: Priority must be one of P0-P3.")
        continue
    ev = field(body, "Evidence status") or ""
    tr = field(body, "Traces to") or ""
    ids = re.findall(r"\b(?:FR|NFR|INV)-\d+\b", tr)
    if not ids:
        E(f"{aid}: 'Traces to' must list at least one FR/NFR/INV ID.")
    for rid in ids:
        if rid not in req:
            E(f"{aid}: traces to unknown requirement {rid}.")
    if prio.group(1) == "P1":
        p1_ids.append(aid)
        for f in P1_FIELDS:
            v = field(body, f)
            if not v or v.lower() in ("tbd", "todo"):
                E(f"{aid} (P1): missing or empty field '{f}'.")
        if not re.match(r"Verified", ev):
            E(f"{aid} (P1): Evidence status must be Verified (is '{ev or 'missing'}').")
        for rid in ids:
            if req.get(rid) in ("Inferred", "Unknown"):
                E(f"{aid} (P1): depends on {rid} which is {req.get(rid)}. Downgrade or gather evidence.")
        if "[HYPOTHESIS]" in body:
            E(f"{aid} (P1): contains [HYPOTHESIS]; not allowed outside the gate and Unknowns.")
        rv = (field(body, "Revert reverses data effects") or "").lower()
        if rv and not re.match(r"(yes|no|partly)", rv):
            E(f"{aid} (P1): 'Revert reverses data effects' must start with yes, no, or partly.")

if "## 11a" not in text:
    E("Missing section '11a. Blind-spot review'.")
else:
    s = text.split("## 11a", 1)[1]
    s = re.split(r"\n## (?!11a)", s)[0]
    n = len(re.findall(r"(?mi)^\W*Finding\s*[:\-]", s))
    if n > 3:
        E(f"Blind-spot review has {n} findings; maximum is 3.")
    if n == 0 and "No material additional concerns found" not in s:
        E("Blind-spot review has no findings and lacks the no-concerns statement.")
    if not re.search(r"(?i)bottom line", s):
        E("Blind-spot review lacks a 'Bottom line'.")
    if n and not re.search(r"(?i)(changes recommendation|warrants precaution|accepted uncertainty)", s):
        W("Findings present but no disposition (Changes recommendation / Warrants precaution / Accepted uncertainty) found in 11a.")

m = re.search(r"\n## \d*\.?\s*Disposition summary(.*?)(?=\n## |\Z)", text, re.S)
if "[HYPOTHESIS]" in text:
    allowed = text.split("## 11a", 1)[1] if "## 11a" in text else ""
    outside = text.replace(allowed, "")
    for hit in re.finditer(r"\[HYPOTHESIS\]", outside):
        ctx = outside[max(0, hit.start() - 300):hit.start()]
        if "Unknowns" not in ctx and "U-" not in ctx:
            W("[HYPOTHESIS] appears outside the gate section and Unknowns.")
            break

tick = re.findall(r"`([^`\n]+)`", text)
checked = set()
for tok in tick:
    t = tok.strip()
    if t in checked or t.startswith(("http", "-", "$", "git ", "python ", "npm ", "make ")):
        continue
    base = re.sub(r":\d+(?:-\d+)?$", "", t)
    if not re.fullmatch(r"[\w@./\\-]+", base):
        continue
    if "/" not in base and not re.search(r"\.\w{1,6}$", base):
        continue
    if re.search(r"\.(com|org|io|net|dev)$", base):
        continue
    checked.add(t)
    p = root / base
    if not p.exists():
        idx = text.find("`" + tok + "`")
        after = text[idx + len(tok) + 2: idx + len(tok) + 20].lower()
        if "(new)" in after or "(proposed)" in after:
            continue
        E(f"Cited path does not exist: {base}")
    m2 = re.search(r":(\d+)(?:-(\d+))?$", t)
    if m2 and (root / base).is_file():
        try:
            n_lines = sum(1 for _ in open(root / base, encoding="utf-8", errors="ignore"))
            if int(m2.group(1)) > n_lines:
                E(f"Cited line beyond end of file: {t} (file has {n_lines} lines).")
        except OSError:
            pass

for w in warns:
    print("WARN:", w)
for e in errors:
    print("ERROR:", e)
print(f"\n{len(errors)} error(s), {len(warns)} warning(s); {len(asrs)} ASR(s), {len(p1_ids)} P1(s), {len(req)} requirement row(s).")
sys.exit(1 if errors else 0)
