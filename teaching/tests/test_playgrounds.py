"""Check the published commands and the effects of the student work."""
import os
import subprocess
import sys
import unittest


class PlaygroundTests(unittest.TestCase):
    def test_each_student_and_teacher_entry_point(self):
        student = (
            '', '', 'TODO A', 'TODO A', 'TODO A', 'TODO A', 'TODO A',
            'TODO A', 'TODO A', 'one valid shot and one repeat: 2',
        )
        teacher = (
            '', '', '', 'Edge: False', 'miss | hit | sunk', '340 points',
            'Target:', '(3, 4)', 'Target (3, 4)', 'PASS',
        )
        env = dict(os.environ, SDL_VIDEODRIVER='dummy', SDL_AUDIODRIVER='dummy')
        for day, samples in enumerate(zip(student, teacher), start=1):
            module = f'teaching.playground.day{day:02}'
            for is_answer, expected in enumerate(samples):
                with self.subTest(day=day, answer=bool(is_answer)):
                    command = [sys.executable, '-B', '-m', module, '--smoke']
                    if is_answer:
                        command.append('--answer')
                    result = subprocess.run(command, env=env, capture_output=True, text=True, timeout=10)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertIn(expected, result.stdout)
                    if is_answer:
                        self.assertNotIn('TODO', result.stdout)
