import contextlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('daily', Path(__file__).resolve().parents[1] / 'dotfiles/daily.py')
daily = importlib.util.module_from_spec(spec)
spec.loader.exec_module(daily)


class DailyTests(unittest.TestCase):
    def run_cli(self, *args):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            daily.main(list(args))
        return output.getvalue()

    def test_sections_and_alias(self):
        for section in ['all', 'vim', 'nvim', 'tmux', 'ghostty', 'shell', 'git']:
            self.assertIn('prefix = Ctrl+a', self.run_cli(section))
        self.assertIn('Editing grammar', self.run_cli('vim'))
        self.assertNotIn('OS windows and tabs', self.run_cli('vim'))

    def test_lessons(self):
        for day in range(1, 8):
            self.assertIn(f'Lesson {day}/7', self.run_cli('practice', '--day', str(day)))

    def test_search_is_case_insensitive(self):
        self.assertIn('macOS clipboard', self.run_cli('search', 'CLIPBOARD'))
        self.assertIn('No matches.', self.run_cli('search', 'nonexistent-pattern'))

    def test_invalid_args(self):
        for args in [('unknown',), ('search',), ('practice', '--day', '8'), ('quiz', '--count', '0')]:
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as result:
                daily.main(args)
            self.assertNotEqual(result.exception.code, 0)

    def test_quiz_is_reveal_only(self):
        with patch.object(daily.sys.stdin, 'isatty', return_value=True), patch('builtins.input', return_value=''):
            self.assertEqual(self.run_cli('quiz', '--count', '2').count('Answer:'), 2)

    def test_scratch_preserves_existing_work(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(daily.Path, 'home', return_value=Path(folder)):
            self.run_cli('scratch')
            path = Path(folder) / 'nvim-practice.txt'
            self.assertIn('safe place', path.read_text())
            path.write_text('my practice notes')
            self.assertIn('Keeping', self.run_cli('scratch'))
            self.assertEqual(path.read_text(), 'my practice notes')


if __name__ == '__main__':
    unittest.main()
