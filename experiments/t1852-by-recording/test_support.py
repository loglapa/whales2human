"""Synthetic checks for T-5628. No workbook or worker pool needed."""
import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import by_recording as R
import additions


class Guards(unittest.TestCase):
    def setUp(self):
        self.answer = dict(supported=True, n_seqs=30, n_days=30, n_sym=704, n_triples=644,
                           n_aba=318, obs_aba=318/644, null_aba=.4602, aba_excess=.0336,
                           p_aba=1/1001, lz_gain=.0379, p_lz=25/1001)

    def test_reported_precision(self):
        R.require_replication(self.answer)
        for key, value in [("p_lz", 26/1001), ("n_triples", 643), ("supported", False)]:
            with self.assertRaises(ValueError):
                R.require_replication(dict(self.answer, **{key: value}))

    def test_bad_replay_stops_before_b(self):
        with patch.object(R, "load", return_value=(7395, 66, {})), patch.object(sys, "argv", ["run", "fake"]), \
                patch.object(R.T, "print_order_block"), redirect_stdout(io.StringIO()), \
                patch.object(R.T, "evaluate_order", return_value=dict(self.answer, n_triples=643)), \
                patch.object(R, "recording_records", side_effect=AssertionError("reached B")):
            with self.assertRaisesRegex(ValueError, "n_triples"):
                R.main()

    def test_four_days_cannot_enter_either_cut_score(self):
        rows = [dict(day=i//2, COUNT=[3, 6]*8) for i in range(8)]
        with self.assertRaisesRegex(ValueError, "4 days"):
            R.light_score(rows, R.MODE, 2, 1)
        with patch.object(R, "random_cut_records", return_value=rows):
            with self.assertRaisesRegex(ValueError, "4 days"):
                additions._draw_both(0)

    def test_thresholds_after_collapse(self):
        rows = [dict(day=i//2, COUNT=[3, 6]*5) for i in range(10)]
        self.assertEqual(len(R.supported_sequences(rows, R.MODE)), 10)
        with self.assertRaisesRegex(ValueError, "symbols"):
            R.supported_sequences([dict(day=i, COUNT=[3, 6]*9) for i in range(5)], R.MODE)
        with self.assertRaisesRegex(ValueError, "78 triples"):
            R.supported_sequences([dict(day=i, COUNT=[3, 6]*4) for i in range(13)], R.MODE)


if __name__ == "__main__":
    unittest.main()
