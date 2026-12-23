"""Is the set what its index says? Every case is a folder with a label and a page, the index and the label agree, no
download got into the repository, and the scorer gives the labels themselves full marks.

    python .github/check.py
"""
import json
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
wrong = []
index = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))
ids = [c["id"] for c in index["cases"]]
if index["count"] != len(ids) or len(set(ids)) != len(ids):
    wrong.append("index.json: the count is off, or a case is in it twice")
for c in index["cases"]:
    here = ROOT / c["id"]
    if not (here / "case.json").is_file() or not (here / "README.md").is_file():
        wrong.append("%s: no case.json or no README.md" % c["id"])
        continue
    case = json.loads((here / "case.json").read_text(encoding="utf-8"))
    truth = case["truth"]
    if (case["id"], truth["effect"], truth.get("fault"), truth["manager"], [case["zip"]["name"]]) != (c["id"], c["effect"], c.get("fault"), c["manager"], c["zips"]):
        wrong.append("%s: the index and the label say different things" % c["id"])
    if not all(re.fullmatch("[0-9a-f]{64}", x) for x in (case["zip"]["sha256"], case["made"]["from_sha256"])):
        wrong.append("%s: a checksum is not one" % c["id"])
folders = {p.parent.relative_to(ROOT).as_posix() for p in ROOT.glob("*/*/case.json")}
wrong += ["%s is not in index.json" % f for f in sorted(folders - set(ids))]
mods = {c["mod"] for c in index["cases"]}
for p in index["pairs"]:
    named = p.get("mods") or [p["broken"], p["fixed"]]
    wrong += ["the pair of %s names a release with no case" % n for n in named if n not in mods]
wrong += ["%s is a download, and the repository holds labels only" % p.relative_to(ROOT) for p in ROOT.rglob("*") if p.suffix in (".zip", ".vpk") and ".git" not in p.parts]
with tempfile.TemporaryDirectory() as tmp:
    answers = pathlib.Path(tmp) / "answers.json"
    answers.write_text(json.dumps({c["id"]: {"manager": c["manager"], "fault": c.get("fault")} for c in index["cases"]}))
    if subprocess.run([sys.executable, str(ROOT / "score.py"), str(answers)], stdout=subprocess.DEVNULL).returncode:
        wrong.append("score.py: the labels' own answers do not get full marks")
print("\n".join(wrong) or "%d cases, and every one is what the index says" % len(ids))
sys.exit(bool(wrong))
