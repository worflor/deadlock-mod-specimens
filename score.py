"""Compare a tool's answers with the labels of this set.

    python score.py answers.json        the score by group, and every answer that differs
    python score.py --blind DIR         copy the downloads into DIR under numbers, with an answers.json to fill in

answers.json holds one entry for each case: its id (or its number from --blind), and "install", "install-with-warning",
"clean-up-and-install" or "refuse". An entry can also be {"manager": ..., "fault": ...}, with a word from SCHEMA.md or
null for nothing wrong. A case that is left out counts as not answered.
"""
import hashlib
import json
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ANSWERS = ("install", "install-with-warning", "clean-up-and-install", "refuse")


def load():
    cases = json.loads((HERE / "index.json").read_text(encoding="utf-8"))["cases"]
    # a number that says nothing about the group: the order of the ids' checksums
    order = sorted(cases, key=lambda c: hashlib.sha256(c["id"].encode()).hexdigest())
    return cases, {"%03d" % n: c for n, c in enumerate(order, 1)}


def blind(into):
    into = pathlib.Path(into)
    if into.exists() and any(into.iterdir()):
        sys.exit("%s has files in it: give an empty folder" % into)
    numbered = load()[1]
    for number, case in numbered.items():
        (into / number).mkdir(parents=True)
        for n, name in enumerate(case["zips"], 1):
            shutil.copyfile(HERE / case["id"] / name, into / number / ("download-%d%s" % (n, pathlib.Path(name).suffix)))
    (into / "answers.json").write_text(json.dumps({n: "" for n in numbered}, indent=2) + "\n", encoding="utf-8")
    print("%d cases -> %s" % (len(numbered), into))


def score(path):
    cases, numbered = load()
    given = json.loads(pathlib.Path(path).read_text(encoding="utf-8-sig"))
    known = {c["id"]: c["id"] for c in cases}
    known.update((n, c["id"]) for n, c in numbered.items())
    answers = {}
    for key, value in given.items():
        if key not in known:
            sys.exit("%s: no case is called %s" % (path, key))
        value = value if isinstance(value, dict) else {"manager": value}
        if value.get("manager") and value["manager"] not in ANSWERS:
            sys.exit("%s: %s is answered %r, which is not one of %s" % (path, key, value["manager"], ", ".join(ANSWERS)))
        answers[known[key]] = value
    groups, wrong = {}, []
    for c in cases:
        a = answers.get(c["id"], {})
        row = groups.setdefault(c.get("group") or c["id"].split("/")[0], [0, 0, 0, 0, 0])
        row[0] += 1
        row[1] += a.get("manager") == c["manager"]
        row[2] += c["manager"] == "install"
        if "fault" in a:
            row[3] += 1
            row[4] += a["fault"] == c["fault"]
        if not a.get("manager"):
            wrong.append("%s: not answered, it is %s" % (c["id"], c["manager"]))
        elif a["manager"] != c["manager"]:
            wrong.append("%s: %s, it is %s" % (c["id"], a["manager"], c["manager"]))
        if "fault" in a and a["fault"] != c["fault"]:
            wrong.append("%s: fault %s, it is %s" % (c["id"], a["fault"] or "none", c["fault"] or "none"))
    line = "%-14s %9s %16s %9s"
    print(line % ("group", "right", "always install", "faults"))
    for name, row in list(groups.items()) + [("all", [sum(r[i] for r in groups.values()) for i in range(5)])]:
        faults = "%d/%d" % (row[4], row[3]) if row[3] else "-"
        print(line % (name, "%d/%d" % (row[1], row[0]), "%d/%d" % (row[2], row[0]), faults))
    print("\n" + "\n".join(wrong) if wrong else "\nEvery answer fits.")
    return 1 if wrong else 0


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--blind":
        blind(sys.argv[2])
    elif len(sys.argv) == 2 and not sys.argv[1].startswith("-"):
        sys.exit(score(sys.argv[1]))
    else:
        sys.exit(__doc__)
