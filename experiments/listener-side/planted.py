"""How often would the rule pass if the openings told something? Here the OPENINGS are invented and the dives stay as they were, so every
course of events is possible. `score.py --power` invents the outcomes, and those contradict each other: gone, back and gone again within 20 minutes.

    python -I experiments/listener-side/planted.py DATA

It uses the real outcomes, so it is a check made after the score and no part of the plan."""
import collections
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score as s  # noqa: E402

# (name, share of fast openings among calls with the caller gone, among the others)
SCENES = [("nothing", .5, .5), ("weaker planting, fast given gone 15/23 and given back 5/17", .75 / 1.15, .25 / .85), ("W02-derived planting, fast given gone 19/21 and given back 1/24", 19 / 21, 1 / 24)]


def impossible(cs, out):
    """Gone, back, gone for three calls of one caller within 20 min: the two outer absences cover the whole window of the one between"""
    rows = collections.defaultdict(dict)
    for c, y in zip(cs, out):
        rows[c["caller"]][c["t"], c["line"]] = y
    for q in rows.values():
        q = sorted(q.items())
        for i, ((t, _), y) in enumerate(q):
            back = False
            for (u, _), z in q[i + 1:]:
                if not y or u - t > s.HORIZON:
                    break
                if z and back:
                    return True
                back |= not z
    return False


def main():
    data = Path(sys.argv[1])
    tags = {t: s.Tag(data, t) for t in s.CLOCK}
    cs = s.cases(data, tags, collections.Counter())
    y = np.array([c["gone"] for c in cs], float)
    print(f"Impossible courses in the real outcomes: {impossible(cs, y)}")
    for name, fast, slow, sink in s.SCENES:
        rng = np.random.default_rng(20270101)
        print(f"--power, {name}, sinking {sink}: {sum(impossible(cs, s.invented(cs, rng, fast, slow, sink)) for _ in range(500))} of 500 rounds hold one")
    _, base = s.gain(cs)
    keys = sorted({(c["caller"], c["block"]) for c in cs})
    for number, (name, gone, back) in enumerate(SCENES):
        rng = np.random.default_rng([20270103, number])
        rounds, turns, some, both = 300, 99, 0, 0
        for _ in range(rounds):
            draw = {k: rng.random() for k in keys}     # the calls of a ten-minute block share one draw, so most blocks keep one kind of opening
            planted = [dict(c, fast=int(draw[c["caller"], c["block"]] < (gone if c["gone"] else back))) for c in cs]
            v = np.array(list(s.gain(planted, base=base)[0].values()))
            if not s.three(v):
                continue
            some += 1
            above = 0
            for _ in range(turns):
                above += np.mean(list(s.gain(s.turned(planted, rng), base=base)[0].values())) >= v.mean() - 1e-12
                if (1 + above) / (turns + 1) > .05:
                    break
            else:
                both += 1
        print(f"planted openings, {name}: three requirements met in {some} of {rounds}, all four in {both}", flush=True)


if __name__ == "__main__":
    main()
