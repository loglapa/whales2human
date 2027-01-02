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
    names = {"pairs", "answered", "ruled"}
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

    def test_future_shifts_cue_and_caller_movement(self):
        data = {self.x: dict(t=np.array([350, 390]), r=np.ones((3, 2)), w=np.ones((3, 2)))}
        now, future = [self.f["pairs"](data, self.z, 2, None, late=k) for k in (0, 420)]
        self.assertEqual(now[6].tolist(), [350, 390])
        self.assertEqual(future[6].tolist(), [350])
        self.assertEqual((now[2][0, 0], future[2].item()), (0, 1))
        self.assertEqual((now[3][0, 0], future[3].item()), (350, 250))
        self.assertEqual((now[4][0], future[4].item()), (1, -1))

    def test_floor_between_ticks(self):
        self.cue[0] = 1
        z = self.z[self.x]
        z[5], z[11], z[22] = 200., 199., 200.
        delta = self.f["answered"](self.z, 0, 0, -1)[self.x]
        self.assertLess(delta[4], 0.)
        self.assertTrue(np.all(z + delta >= np.minimum(z, 200.)))

    def test_retry_weak_cells_in_either_direction(self):
        calls = []

        def shares(Z, L, cap=100., only=None):
            calls.append((cap, only))
            if only is None:
                put = np.array([[[1., .5, 2.]], [[-1., -2., -.5]]])
                seen = put * 2
            else:
                put = np.array([[[9., 1., 3.]], [[-9., -4., 0.]]])
                seen = put * 3
            return put, seen, np.zeros_like(put), np.zeros_like(put)

        self.f["shares"] = shares
        with np.errstate(divide="raise", invalid="raise"):
            put, share, tried, *_ = self.f["ruled"](None, None)
        self.assertEqual([cap for cap, _ in calls], [100., 1e9])
        np.testing.assert_array_equal(calls[1][1], [[False, True, True]])
        np.testing.assert_array_equal(put[:, 0], [[1., 1., 3.], [-1., -4., 0.]])
        np.testing.assert_array_equal(tried, [[True, True, False]])
        np.testing.assert_array_equal(share[:, 0], [[2., 3., np.nan], [2., 3., np.nan]])

    def test_uncapped_does_not_retry(self):
        calls = []

        def shares(Z, L, cap, only=None):
            calls.append(cap)
            put = np.array([[[.5]], [[-1.]]])
            return put, put, np.zeros_like(put), np.zeros_like(put)

        self.f["shares"] = shares
        _, share, tried, *_ = self.f["ruled"](None, None, cap=1e9)
        self.assertEqual(calls, [1e9])
        self.assertFalse(tried.item())
        self.assertTrue(np.isnan(share).all())


if __name__ == "__main__":
    unittest.main()
