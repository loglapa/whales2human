"""Synthetic checks of the actual scoring functions without loading field records."""
import ast
from itertools import permutations
from pathlib import Path
from types import SimpleNamespace
import unittest

import numpy as np


def functions():
    # Importing score.py also patches the field-data reader. Isolate the kernels.
    tree = ast.parse(Path(__file__).with_name("score.py").read_text(encoding="utf-8"))
    names = {"pairs", "answered", "kept", "repaired_limits", "verdict"}
    tree.body = [f for f in tree.body if isinstance(f, ast.FunctionDef) and f.name in names]
    env = dict(np=np, permutations=permutations, SPEED=10/60, CAP=100., AFTER=60, TICK=10)
    exec(compile(tree, "score.py", "exec"), env)
    return env


class Controls(unittest.TestCase):
    def setUp(self):
        x, c = "20270101a", "20270101b"
        self.x = x
        self.z = {x: np.full(800, 300.), c: np.full(800, 350.)}
        self.z[c][770:] = 250.
        tracks = {t: SimpleNamespace(t0=0, z=z, doing=z[:, None]) for t, z in self.z.items()}
        cue = np.zeros((800, 1))
        cue[770] = 1
        self.cue = cue
        g = dict(W=tracks, cue={c: cue}, fine={c: np.ones(800, bool)})
        self.f = functions()
        self.f.update(TAGS=[x, c], m=SimpleNamespace(G=g, Whale=lambda *_:
                      SimpleNamespace(dive=[(0, 30)], turn=[20])))

    def test_future_changes_only_cue(self):
        data = {self.x: dict(t=np.array([350, 390]), r=np.ones((3, 2)), w=np.ones((3, 2)))}
        now, future = [self.f["pairs"](data, self.z, 2, None, late=k, common=420)
                       for k in (0, 420)]
        for i in (0, 1, 3, 4, 5, 6):
            np.testing.assert_array_equal(now[i], future[i])
        self.assertEqual(now[6].tolist(), [350])
        self.assertEqual(now[4].item(), 1)
        self.assertEqual((now[2].item(), future[2].item()), (0, 1))

    def test_floor_between_ticks(self):
        self.cue[0] = 1
        z = self.z[self.x]
        z[5], z[10], z[11] = 200., 200., 199.
        delta = self.f["answered"](self.z, 0, 0, -1)[self.x]
        self.assertLess(delta[4], 0.)
        self.assertTrue(np.all(z + delta >= np.minimum(z, 200.)))

    def test_both_directions_required(self):
        put = np.array([[2., .1, .1], [-2., -2., -.1]])
        alt = np.array([[0., 1., .1], [0., -1., -.1]])
        ok, tried = self.f["repaired_limits"](put, put*2, -5., 5., lambda: (alt, alt*2))
        self.assertEqual(tried.tolist(), [True, True, False])
        self.assertEqual(ok.tolist(), [True, True, False])

    def test_replay_gate(self):
        yes = np.ones(20, bool)
        self.assertTrue(self.f["verdict"](yes, yes, yes).endswith("undecided"))


if __name__ == "__main__":
    unittest.main()
