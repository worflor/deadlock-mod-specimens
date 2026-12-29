"""Do the links in README.md follow their cases when a skin has a new release?

    python .github/test_update.py
"""
import contextlib
import io
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import update

HERE = "https://github.com/worflor/deadlock-mod-specimens/tree/main/"
NOW = ["Witch_1.0.10/material-left-out", "Witch_1.0.9/as-released", "Witch_1.0.10/as-released", "Glove_1.0.3/material-left-out",
       "conflicts/Glove_1.0.3+Pants_1.0.8", "conflicts/Glove_1.0.3+Pants_1.0.7", "conflicts/Glove_1.0.3+Witch_1.0.10"]


def follows(was, now):
    page = "one [link](%s) here" % (HERE + was)
    with contextlib.redirect_stdout(io.StringIO()):
        got = update.follow(page, NOW)
    if got != "one [link](%s) here" % (HERE + now):
        sys.exit("a link to %s became: %s" % (was, got))


# a broken case is only made from the newest release, and 1.0.10 is newer than 1.0.9
follows("Witch_1.0.2/material-left-out", "Witch_1.0.10/material-left-out")
follows("conflicts/Glove_1.0.2%2BPants_1.0.7", "conflicts/Glove_1.0.3%2BPants_1.0.8")
# a case that is there keeps its link, and a release is only ever itself
follows("Witch_1.0.9/as-released", "Witch_1.0.9/as-released")
follows("Witch_1.0.2/as-released", "Witch_1.0.2/as-released")
follows("conflicts/Glove_1.0.3%2BPants_1.0.7", "conflicts/Glove_1.0.3%2BPants_1.0.7")
# nothing like it is made any more: left for check.py to name
follows("Witch_1.0.2/no-such-fault", "Witch_1.0.2/no-such-fault")
follows("Hat_1.0.0/material-left-out", "Hat_1.0.0/material-left-out")
