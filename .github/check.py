"""Is the set what its index says? Every case is a folder with a label and a page, the index and the label agree, every
claim that a pak was looked at has its line in seen.tsv, no download got into the repository, and the scorer gives the
labels themselves full marks.

    python .github/check.py
"""
import json
import pathlib
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote

ROOT = pathlib.Path(__file__).resolve().parent.parent
wrong = []
index = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))
ids = [c["id"] for c in index["cases"]]
if index["count"] != len(ids) or len(set(ids)) != len(ids):
    wrong.append("index.json: the count is off, or a case is in it twice")
rows = [l.split("\t") for l in (ROOT / "seen.tsv").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
looks = {(case.split("/")[1], sha): build for case, sha, build, _ in rows}
labels = {}
for c in index["cases"]:
    here = ROOT / c["id"]
    if not (here / "case.json").is_file() or not (here / "README.md").is_file():
        wrong.append("%s: no case.json or no README.md" % c["id"])
        continue
    case = json.loads((here / "case.json").read_text(encoding="utf-8"))
    truth, made, known = case["truth"], case["made"], case["evidence"]
    labels[c["id"]] = case
    if known["kind"] == "game" and looks.get((c["case"], made["pak_sha256"])) != known["build"]:
        wrong.append("%s: it says somebody looked, and seen.tsv has no such line" % c["id"])
    if (known["kind"] == "game-alike") != (known["like"] in {r[0] for r in rows}):
        wrong.append("%s: it says another mod was looked at, and seen.tsv has no such line" % c["id"])
    if c["case"] == "as-released" and c["downloads"][0]["sha256"] != made["from_sha256"]:
        wrong.append("%s: the download is not the file that was released" % c["id"])
    wrong += ["%s: %s has no files.json" % (c["id"], m) for m in truth["result"] or [] if not (ROOT / m / "files.json").is_file()]
    if len(truth["result"] or []) > len(c["downloads"]):
        wrong.append("%s: more paks should come out of it than there are downloads" % c["id"])
    same = ("effect", "fault", "also_wrong", "manager", "also_fine")
    if [case["id"], case["mods"], case["hazard"], case["downloads"], case["evidence"]["kind"], *(truth[k] for k in same)] != [c["id"], c["mods"], c["hazard"], c["downloads"], c["evidence"], *(c[k] for k in same)]:
        wrong.append("%s: the index and the label say different things" % c["id"])
    if not all(re.fullmatch("[0-9a-f]{64}", d["sha256"]) for d in c["downloads"]):
        wrong.append("%s: a checksum is not one" % c["id"])
folders = {p.parent.relative_to(ROOT).as_posix() for p in ROOT.glob("*/*/case.json")}
wrong += ["%s is not in index.json" % f for f in sorted(folders - set(ids))]
# one file is one checksum, and the same bytes are never two different cases
files, by_sha = {}, {}
for c in index["cases"]:
    for d in c["downloads"]:
        if files.setdefault(d["file"], d["sha256"]) != d["sha256"]:
            wrong.append("%s has two checksums" % d["file"])
        by_sha.setdefault(d["sha256"], set()).add(d["file"])
wrong += ["%s are the same bytes" % " and ".join(sorted(f)) for f in by_sha.values() if len(f) > 1]
mods = {m for c in index["cases"] for m in c["mods"]}
half = {k: {h for c in index["cases"] if c["split"] == k for h in c["heroes"]} for k in ("dev", "test")}
wrong += ["%s is in both halves of the set" % h for h in sorted(half["dev"] & half["test"])]
kinds = {k: {c["case"] for c in index["cases"] if c["split"] == k and c["group"] != "conflicts"} for k in ("dev", "test")}
wrong += ["%s is only in one half of the set, and SCHEMA.md says that every way to break one mod is in both" % k for k in sorted(kinds["dev"] ^ kinds["test"])]
wrong += ["the update of %s names a release with no case" % u["broken"] for u in index["updates"] if not {u["broken"], u["fixed"]} <= mods]
# the pages written by hand point at cases that are there
here = "https://github.com/worflor/deadlock-mod-specimens/"
links = [re.sub("^%s(tree|blob)/main/" % re.escape(here), "", unquote(x)) for x in re.findall(r"\]\(([^)#]+)\)", (ROOT / "README.md").read_text(encoding="utf-8"))]
wrong += ["README.md links to %s, which is not there" % x for x in links if not x.startswith("http") and not (ROOT / x).exists()]
wrong += ["%s is a download, and the repository holds labels only" % p.relative_to(ROOT) for p in ROOT.rglob("*") if p.suffix in (".zip", ".vpk") and not {".git", ".cache"} & set(p.parts)]
# every look is of a case that is still made, or of one with other bytes by now that a label leans on
used = {(c["case"], labels[c["id"]]["made"].get("pak_sha256")) for c in index["cases"] if c["id"] in labels}
leant = {l["evidence"]["like"] for l in labels.values()}
wrong += ["seen.tsv: %s is a look that no label uses" % r[0] for r in rows if (r[0].split("/")[1], r[1]) not in used and r[0] not in leant]
with tempfile.TemporaryDirectory() as tmp:
    answers = pathlib.Path(tmp) / "answers.json"
    answers.write_text(json.dumps({c["id"]: {"manager": c["manager"], "fault": c.get("fault")} for c in index["cases"]}))
    if subprocess.run([sys.executable, str(ROOT / "score.py"), str(answers)], stdout=subprocess.DEVNULL).returncode:
        wrong.append("score.py: the labels' own answers do not get full marks")
if subprocess.run([sys.executable, str(ROOT / ".github" / "test_update.py")]).returncode:
    wrong.append("update.py: the links in README.md would not follow a new release")
print("\n".join(wrong) or "%d cases, and every one is what the index says" % len(ids))
sys.exit(bool(wrong))
