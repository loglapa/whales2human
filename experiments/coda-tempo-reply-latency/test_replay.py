import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import verify
from score import extract_triplets


class Replay(unittest.TestCase):
    def test_tie(self):
        def event(i, role, t):
            return dict(rec="r", line=i, whale=role, tsto=t, end=t+.2,
                        dur=.2, mean_ici=.1, nclicks=3, day="d")

        for tie in (None, 3, 5):
            rows = [event(1, "B", 0), event(2, "B", 1),
                    event(4, "A", 2), event(6, "B", 3)]
            if tie:
                rows.append(event(tie, "B", 2))
            items, _ = extract_triplets(rows, set())
            self.assertEqual([r["a_line"] for r in items], [4] if not tie else [])

    def test_reference(self):
        ref = [3840, 1262, 1149, .001430916923, -.001492018101, -.000628000730]
        verify(*ref)
        for i in range(len(ref)):
            bad = ref.copy()
            bad[i] += 1 if i < 3 else 1e-8
            with self.assertRaises(ValueError):
                verify(*bad)
        with self.assertRaises(ValueError):
            verify(*ref[:-1], float("nan"))


if __name__ == "__main__":
    unittest.main()
