import csv
import io
import unittest
from pathlib import Path
from unittest.mock import patch

import serve


def example(tag, name, start, focal):
    row = dict(Tag=tag, Name=name, TsTo=str(start), Date='01-01-2016',
               nClicks='2', Unit='A', guy_coda_type='test', Focal=focal)
    row.update({f'ICI{i}': '0.2' if i == 1 else '' for i in range(1, 41)})
    return row


class CallerLabels(unittest.TestCase):
    def test_preserve_both_focal_views_and_late_annotations(self):
        # Synthetic placeholders preserve the original CSV line numbers.
        examples = {2059: example('left', 'A', 1, '1.0'),
                    2344: example('right', 'B', 2, '1.0'),
                    3330: example('sw106a', 'FRUIT', 31397.0402, '1.0'),
                    3331: example('sw106a', 'FRUIT', 31398, '0.0')}
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=list(examples[2059]))
        writer.writeheader()
        skip = dict(examples[2059], nClicks='42')
        for line in range(2, 3332):
            writer.writerow(examples.get(line, skip))
        ledger = 'table,line,other_line\nS19A,2059,2344\n'
        with patch.object(serve, 'verify'), patch.object(
                Path, 'open', side_effect=[io.StringIO(ledger), io.StringIO(buf.getvalue())]):
            rows = list(serve.tags(Path('fixture.csv')))
        self.assertEqual([r['id'] for r in rows], [f'coda-s19a-{i}' for i in examples])
        self.assertEqual([r['caller_label'] for r in rows], ['focal'] * 3 + ['other'])
        self.assertEqual([r['tag_wearer'] for r in rows], ['A', 'B', 'FRUIT', 'FRUIT'])
        self.assertIn(rows[1]['id'], rows[0]['note'])
        self.assertIn(rows[0]['id'], rows[1]['note'])
        self.assertTrue(all(r['whale'] == '' for r in rows))


if __name__ == '__main__':
    unittest.main()
