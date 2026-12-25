#!/usr/bin/env python3
"""Offline parser regression tests; no third-party pages are fetched."""
import importlib.util
import unittest
from pathlib import Path

MODULE = Path(__file__).with_name('fetch_cat_2026_2iim.py')
spec = importlib.util.spec_from_file_location('fetch_cat_2026_2iim', MODULE)
fetcher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fetcher)


class Cat2026ParserTests(unittest.TestCase):
    def test_full_mcq_section_preserves_numbering_choices_and_source_key(self):
        questions = []
        for number in range(1, 25):
            questions.append(
                f'<li><h4>CAT 2026 Slot 1 - VA RC</h4>'
                f'<p>Prompt {number}</p><ol class="choice">'
                '<li>Alpha</li><li>Beta</li><li>Gamma</li><li>Delta</li></ol>'
                '<span class="tooltiptext">Choice C</span></li>')
        html = '<html><body><ol class="ques"><p>Shared passage text with sufficient length to be retained.</p>' + ''.join(questions) + '</ol></body></html>'
        rows = fetcher.parse_page(html, 2026, 1, 'VARC',
                                  'https://online.2iim.com/CAT-question-paper/test/', Path('/tmp'))
        self.assertEqual(len(rows), 24)
        self.assertEqual([row['qNo'] for row in rows], list(range(1, 25)))
        self.assertEqual(rows[0]['correctLetter'], 'C')
        self.assertEqual(rows[0]['choices'][1]['text'], 'Beta')
        self.assertIn('Shared passage text', rows[0]['passageHtml'])
        self.assertEqual(rows[-1]['id'], 'cat_2026_s1_varc_q24')

    def test_tita_candidate_answer_is_preserved_without_becoming_mcq(self):
        html = ('<html><body><ol class="ques"><li><h4>CAT 2026 Slot 1 - Quant</h4>'
                '<p>Compute the value.</p><span class="Sans" style="color:#006400">42</span>'
                '</li></ol></body></html>')
        rows = fetcher.parse_page(html, 2026, 1, 'QA',
                                  'https://online.2iim.com/CAT-question-paper/test/', Path('/tmp'))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['type'], 'TITA')
        self.assertEqual(rows[0]['answerRaw'], '42')
        self.assertIsNone(rows[0]['correctLetter'])


if __name__ == '__main__':
    unittest.main()
