"""Synthetic boundary checks, without the field reader or recording files."""
import ast
import collections
import csv
from io import StringIO
from pathlib import Path
import unittest

import numpy as np


def kernels():
    tree = ast.parse(Path(__file__).with_name("score.py").read_text(encoding="utf-8"))
    keep = {"Tag", "cases", "to_date", "from_date", "from_date_with_skip"}
    tree.body = [n for n in tree.body if getattr(n, "name", "") in keep or
                 (isinstance(n, ast.Assign) and isinstance(n.value, (ast.Tuple, ast.Dict)))]
    env = {"np": np, "csv": csv, "collections": collections}
    exec(compile(tree, "score.py", "exec"), env)
    return env


class BoundaryTests(unittest.TestCase):
    def setUp(self):
        self.k = kernels()

    def test_missing_date_seconds(self):
        inverse = self.k["from_date"]
        for t in (6432 - 11.23, 6425, 6431.99):
            self.assertIsNone(inverse("091a", t))
        for tag in ("091a", "091b"):
            for t in (6400, 6431.99, 6432, 6500):
                self.assertAlmostEqual(inverse(tag, self.k["to_date"](tag, t)), t)

    def test_sensitivity_jump_is_after_the_boundary(self):
        start = 16346 + self.k["CLOCK"]["078c"][0]
        for skip in (0, 9, 13, 17):
            convert = self.k["from_date_with_skip"]
            self.assertEqual(convert("078c", start, skip), 16346)
            if skip:
                self.assertIsNone(convert("078c", start + skip, skip))
            self.assertEqual(convert("078c", start + skip + 1, skip), 16347)
            self.assertIsNone(convert("091a", 6425, skip))

    def test_unavailable_state_and_missing_companion_time(self):
        class Source:
            def __truediv__(self, name):
                return self

            def open(self, **kwargs):
                return StringIO("table,line,other_line,tag,other_tag\n")

        class Call:
            def open(self, **kwargs):
                return StringIO("Tag,Focal,ICI1,ICI2,ICI3,ICI4,nClicks,TsTo,guy_coda_type\n"
                                "sw091b,1.0,.1,.1,.1,.1,5,65,a\n"
                                "sw091b,1.0,.1,.1,.1,.1,5,4424.8,b\n")

        tag = object.__new__(self.k["Tag"])
        tag.depth, tag.n, tag.visits = np.zeros(70000), 70000, []
        self.k.update(ROOT=Source(), TABLE="calls", checked=lambda *_: Call())
        counts = collections.Counter()
        self.assertEqual(self.k["cases"](None, {"091b": tag}, counts), [])
        self.assertEqual(counts["- caller state unavailable"], 1)
        self.assertEqual(counts["- companion clock gap"], 1)

    def test_visit_must_start_before_the_end_but_can_finish_after_it(self):
        tag = object.__new__(self.k["Tag"])
        for start, expected in ((12590, 0), (12551, 0), (12550, 0), (12600, 1)):
            tag.visits = [(start, start + 50)]
            self.assertEqual(tag.gone(0), expected)


if __name__ == "__main__":
    unittest.main()
