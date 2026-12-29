"""Make the set again, from every release on GitHub and for the game as it is installed here.

    python update.py --zips DIR           make the whole set with its downloads in DIR (about 10 GB)
    python update.py --check              say what is out of date and change nothing (exit 1 when something is)
    python update.py                      make the labels in this folder again (what the repository holds)
    python update.py --starter FILE.zip   one of every kind of case, the smallest there is
    python update.py --publish            for the one who keeps the set: new labels, commit, push, and a release with
                                          the starter pack

It needs Magician 0.10 or newer (https://github.com/worflor/magician) and Deadlock. The releases are kept in .cache, and each is held
against the checksum GitHub gives for it.
"""
import argparse
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote, unquote

ROOT = pathlib.Path(__file__).resolve().parent
CACHE = ROOT / ".cache"
RELEASES = "https://api.github.com/repos/worflor/deadlock-skins/releases?per_page=100&page=%d"
SCHEMA = "deadlock-mod-specimens.index/2"
# what is made; everything else in the folder is written by hand and stays
MADE = ("index.json", "CASES.md", "SCHEMA.md", "score.py")
# the first Magician that makes the set
MAGICIAN = (0, 10, 0)


def fetch(url):
    try:
        return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "deadlock-mod-specimens"}), timeout=120)
    except urllib.error.URLError as e:
        sys.exit("%s: %s" % (url, e))


def releases():
    """{file name: (url, sha256)} of every zip that was released."""
    found, page = {}, 1
    while True:
        with fetch(RELEASES % page) as r:
            batch = json.load(r)
        for release in batch:
            if release["draft"] or release["prerelease"]:
                continue
            for a in release["assets"]:
                if a["name"].endswith(".zip"):
                    digest = a.get("digest") or ""
                    found[a["name"]] = (a["browser_download_url"], digest[7:] if digest.startswith("sha256:") else None)
        if len(batch) < 100:
            return found
        page += 1


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(1 << 20):
            h.update(block)
    return h.hexdigest()


def cached(name, url, digest):
    if not digest:
        sys.exit("%s: GitHub gives no checksum for it" % name)
    path = CACHE / name
    if not (path.is_file() and sha256(path) == digest):
        print("fetching", name)
        part = path.with_suffix(".part")
        with fetch(url) as r, open(part, "wb") as f:
            shutil.copyfileobj(r, f, 1 << 20)
        if sha256(part) != digest:
            part.unlink()
            sys.exit("%s: what came down is not what GitHub lists" % name)
        part.replace(path)
    return path


def index():
    """The set in this folder, or an empty one when there is none or it was made to an older schema."""
    path = ROOT / "index.json"
    now = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    return now if now.get("schema") == SCHEMA else {"build": None, "cases": [], "updates": [], "count": 0}


def label(case):
    return json.loads((ROOT / case["id"] / "case.json").read_text(encoding="utf-8"))


def installed_build(magician):
    said = subprocess.run([magician, "install", "--status"], capture_output=True, text=True, encoding="utf-8").stdout
    build = re.match(r"build (\d+)", said)
    return build and build[1]


def check_version(magician):
    said = subprocess.run([magician, "--version"], capture_output=True, text=True, encoding="utf-8").stdout
    found = re.search(r"(\d+)\.(\d+)\.(\d+)", said)
    if not found or tuple(map(int, found.groups())) < MAGICIAN:
        sys.exit("this needs Magician %s or newer, and %s is %s. Get it at https://github.com/worflor/magician/releases/latest" % (".".join(map(str, MAGICIAN)), magician, found[0] if found else "none that says its version"))


def stale(released, build):
    now = index()
    made_from = {c["mods"][0] + ".zip": label(c)["made"]["from_sha256"] for c in now["cases"] if c["case"] == "as-released"}
    out = ["%s is new" % n for n in sorted(set(released) - set(made_from))]
    out += ["%s is no longer released" % n for n in sorted(set(made_from) - set(released))]
    out += ["%s changed" % n for n in sorted(set(released) & set(made_from)) if released[n][1] != made_from[n]]
    if build and build != now["build"]:
        out.append("the game is build %s, and the labels are for %s" % (build, now["build"] or "none"))
    return out


def make(magician, paths, out, more, quiet=False):
    """0, or 1 when the set was made and something in it is not as expected."""
    mods = [x for p in paths for x in ("--mod", str(p))]
    done = subprocess.run([magician, "specimens", *mods, "--seen", str(ROOT / "seen.tsv"), "--out", str(out), *more], stdout=subprocess.DEVNULL if quiet else None)
    if done.returncode > 1:
        sys.exit("magician specimens stopped, and nothing here was changed")
    return done.returncode


def forget_looks():
    """A newer release of a skin takes over its broken cases. Looks at the older ones go, unless a label leans on them."""
    seen = ROOT / "seen.tsv"
    leant = {label(c)["evidence"]["like"] for c in index()["cases"]}
    kept = []
    for line in seen.read_bytes().splitlines(keepends=True):
        case = line.split(b"\t")[0].decode()
        if line.startswith(b"#") or not line.strip() or case in leant or (ROOT / case).is_dir():
            kept.append(line)
        else:
            print("seen.tsv: %s is no longer made, so its line is gone" % case)
    seen.write_bytes(b"".join(kept))


def named(mod):
    """A release's name without its number, and the number: "XOXOWitch", (1, 0, 2)."""
    name, _, version = mod.rpartition("_")
    return name, tuple(int(n) for n in re.findall(r"\d+", version))


def follow(text, ids):
    """The page with its links to cases that are gone pointed at the same case of the newest release that has it.

    Only the newest release of a skin has its broken cases, and pairs are made of the newest ones, so a release moves
    them. A link to a skin as it was released is about that one release, and stays."""
    there = set(ids)

    def kin(case):
        top, _, name = case.rpartition("/")
        return ("conflicts", tuple(named(m)[0] for m in name.split("+"))) if top == "conflicts" else (named(top)[0], name)

    def age(case):
        top, _, name = case.rpartition("/")
        return [named(m)[1] for m in (name.split("+") if top == "conflicts" else [top])]

    def point(link):
        case = unquote(link[2]).rstrip("/")
        if case in there or case.count("/") != 1 or case.endswith("/as-released"):
            return link[0]
        same = [c for c in there if kin(c) == kin(case)]
        if not same:
            return link[0]
        now = max(same, key=age)
        print("README.md: the link to %s goes to %s now" % (case, now))
        return link[1] + quote(now)

    return re.sub(r"(https://github\.com/worflor/deadlock-mod-specimens/tree/main/)([^)#\s]+)", point, text)


def labels(magician, paths, scratch):
    with tempfile.TemporaryDirectory(dir=scratch) as tmp:
        new = pathlib.Path(tmp) / "set"
        if make(magician, paths, new, ["--labels"]):
            sys.exit("Magician missed a fault it has a rule for, and nothing here was changed")
        for old in ROOT.iterdir():
            # a folder of cases, or a page that is made
            if old.name in MADE or (old.is_dir() and not old.name.startswith(".") and any(old.glob("*/case.json"))):
                shutil.rmtree(old) if old.is_dir() else old.unlink()
        for made in new.iterdir():
            shutil.move(str(made), str(ROOT / made.name))
    forget_looks()
    page = ROOT / "README.md"
    text = page.read_bytes().decode("utf-8")
    page.write_bytes(follow(text, [c["id"] for c in index()["cases"]]).encode("utf-8"))
    return subprocess.run([sys.executable, str(ROOT / ".github" / "check.py")]).returncode


STARTER = """# The starter pack of Deadlock mod specimens

One of every kind of case from the set, for Deadlock build %s, with its downloads. Each folder has a `README.md` that says what is wrong and a `case.json` for programs. A pair of mods in `conflicts/` uses the downloads in their own folders where nothing had to change. You need Python 3.9 for the scripts.

**Two things not to run.** `function-in-the-wrong-list` crashes the game, and `--blind` leaves it out. The scripts in the Maid Lash 1.0.4 download are that release's real installer and change your game, so a tool that runs what it finds in a zip will do that. The programs added on purpose do nothing.

    python score.py --blind ../blind             the downloads under random numbers, with an answers.json to fill in
    python score.py ../blind/answers.json        how your tool did
    python score.py --fixed ../out --key ../blind   the paks it would install, from ../out/001 and so on, file by file

An answer is "install", "install-with-warning", "clean-up-and-install" or "refuse", or with what is wrong {"manager": "refuse", "fault": "cut-short"}. SCHEMA.md has the words, and `python score.py --help` the rest.

The skins are for building and testing software that works with mods. Contact woflo for permission before you train AI on them: LICENSE-SKINS.md says how.

The whole set and how to make it: https://github.com/worflor/deadlock-mod-specimens
"""


def starter(magician, paths, into):
    """The smallest case of every kind, with the downloads its label names, in a folder of its own."""
    now = index()
    if not now["cases"]:
        sys.exit("there are no labels here yet. Run update.py first")
    best = {}
    for c in now["cases"]:
        size = sum(d["bytes"] for d in c["downloads"])
        if c["title"] not in best or size < best[c["title"]][0]:
            best[c["title"]] = (size, c)
    chosen = [c for _, c in best.values()]
    files = {d["file"]: d["sha256"] for c in chosen for d in c["downloads"]}
    top = "deadlock-mod-specimens-%s/" % now["build"]
    by_mod = {}
    for f in files:
        mod, kind, _ = f.split("/")
        if mod != "conflicts":
            by_mod.setdefault(mod, set()).add(kind)
    with tempfile.TemporaryDirectory(dir=into.resolve().parent) as tmp, zipfile.ZipFile(into, "w", zipfile.ZIP_STORED) as z:
        out = pathlib.Path(tmp)
        for mod, kinds in sorted(by_mod.items()):
            # beside every newer release of it, so that it is the same case as in the whole set
            family = [p for p in paths if p.stem.rsplit("_", 1)[0] == mod.rsplit("_", 1)[0]]
            make(magician, family, out / mod, [x for k in sorted(kinds) for x in ("--only", k)], quiet=True)
        pairs = {m for c in chosen if c["group"] == "conflicts" for m in c["mods"]}
        if pairs:
            make(magician, [p for p in paths if p.stem in pairs], out / "pairs", ["--only", "conflicts"], quiet=True)
        for f, sha in sorted(files.items()):
            made = out / ("pairs" if f.startswith("conflicts/") else f.split("/")[0]) / f
            if not made.is_file() or sha256(made) != sha:
                sys.exit("%s is not the file its label names. Run update.py first" % f)
            z.write(made, top + f)
        for c in chosen:
            for name in ("case.json", "README.md"):
                z.write(ROOT / c["id"] / name, "%s%s/%s" % (top, c["id"], name))
        for held in sorted({r for c in chosen for r in label(c)["truth"]["result"] or []}):
            z.write(ROOT / held / "files.json", "%s%s/files.json" % (top, held))
        z.writestr(top + "README.md", STARTER % now["build"])
        z.writestr(top + "index.json", json.dumps({**now, "count": len(chosen), "cases": chosen, "updates": []}, indent=2))
        for name in ("SCHEMA.md", "score.py", "LICENSE", "LICENSE-SKINS.md"):
            z.write(ROOT / name, top + name)
    print("%d cases, %d MB" % (len(chosen), into.stat().st_size // 1_000_000))
    return 0


def run(*words):
    done = subprocess.run(words, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        sys.exit("%s: %s" % (" ".join(words[:2]), done.stderr.strip()))
    return done.stdout.strip()


def publish(magician, paths, changes, scratch):
    if labels(magician, paths, scratch):
        return 1
    if not run("git", "status", "--porcelain"):
        print("nothing changed")
        return 0
    build = index()["build"]
    tags = run("git", "ls-remote", "--tags", "origin").split()
    tag, n = "build-" + build, 1
    while "refs/tags/" + tag in tags:
        n += 1
        tag = "build-%s.%d" % (build, n)
    with tempfile.TemporaryDirectory(dir=scratch) as tmp:
        pack = pathlib.Path(tmp) / "starter-pack.zip"
        starter(magician, paths, pack)
        note = "Deadlock build %s, %d cases.\n\n%s" % (build, index()["count"], "\n".join("- %s" % c for c in changes) or "- The labels or the ways to break a mod changed.")
        run("git", "add", "-A")
        run("git", "commit", "-m", "Build %s: %d cases" % (build, index()["count"]))
        run("git", "push", "origin", "HEAD")
        run("gh", "release", "create", tag, str(pack), "--title", "Build %s" % tag[6:], "--notes", note, "--target", run("git", "rev-parse", "HEAD"))
    print("released", tag)
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--check", action="store_true")
    p.add_argument("--zips", type=pathlib.Path, metavar="DIR")
    p.add_argument("--starter", type=pathlib.Path, metavar="FILE")
    p.add_argument("--publish", action="store_true")
    p.add_argument("--scratch", type=pathlib.Path, metavar="DIR", default=ROOT.parent, help="where the whole set is built before the labels are kept, about 5 GB (default: beside this folder)")
    p.add_argument("--magician", default="magician", help="where Magician is, when it is not on the PATH")
    a = p.parse_args()
    magician = shutil.which(a.magician)
    if not magician and not a.check:
        sys.exit("%s was not found: install Magician, or say where it is with --magician" % a.magician)
    if magician:
        check_version(magician)
    released = releases()
    out = stale(released, installed_build(magician) if magician else None)
    if a.check:
        print("\n".join(out) or "up to date")
        return bool(out)
    CACHE.mkdir(exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        paths = list(pool.map(lambda n: cached(n, *released[n]), sorted(released)))
    if a.publish:
        return publish(magician, paths, out, a.scratch)
    if a.starter:
        return starter(magician, paths, a.starter)
    if not a.zips:
        return labels(magician, paths, a.scratch)
    if out:
        print("The labels in this folder are older than what is about to be made:\n  " + "\n  ".join(out))
    differs = make(magician, paths, a.zips, ["--verify", str(ROOT / "index.json")])
    print("Some files differ from the labels in this folder. The new set has its own labels, and those are right for it." if differs else "Every file is the one its label is about.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
