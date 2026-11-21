"""The runnable checkpoints must use the definitions students can edit."""
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import MagicMock, patch


DAYS = Path(__file__).resolve().parents[1] / 'days'


def load_checkpoint(day, filename):
    path = DAYS / f'day{day:02}' / 'increments' / filename
    return runpy.run_path(str(path), run_name=f'checkpoint_{day}_{path.stem}')


class IncrementDefinitionTests(unittest.TestCase):
    def test_each_ship_checkpoint_defines_its_own_ship(self):
        for day in (3, 4, 5, 6):
            for path in (DAYS / f'day{day:02}' / 'increments').glob('0[1-3]_*.py'):
                with self.subTest(day=day, file=path.name):
                    lesson = load_checkpoint(day, path.name)
                    ship = lesson['Ship']
                    self.assertEqual(ship.__module__, lesson['__name__'])
                    self.assertEqual(ship('Scout', 4, 1).cells(), [(4, 1), (5, 1)])

    def test_local_board_and_match_resolve_local_definitions(self):
        for day, file in (
            (4, '03_share_the_harbor.py'),
            (5, '03_sink_the_scout.py'),
            (6, '03_finish_the_match.py'),
            (7, '03_play_the_computer.py'),
            (9, '03_play_battleship.py'),
            (10, '03_play_battleship.py'),
        ):
            with self.subTest(day=day):
                lesson = load_checkpoint(day, file)
                board = lesson['Board']()
                scout = lesson['Ship']('Scout', 4, 1)
                self.assertTrue(board.place(scout))
                self.assertIs(type(board.ships[0]), lesson['Ship'])
                if day >= 5:
                    self.assertEqual(board.receive_shot(4, 1)['kind'], 'hit')
                    self.assertEqual(board.receive_shot(5, 1)['kind'], 'sunk')
                if 'Match' in lesson:
                    self.assertIs(lesson['Match'].ready.__globals__['Board'], lesson['Board'])
                if 'LocalSession' in lesson:
                    session = lesson['LocalSession']('Captain')
                    self.assertIs(type(session.match), lesson['Match'])
                    self.assertIs(type(session.match.players['cpu'].board), lesson['Board'])

    def test_game_entry_points_pass_the_checkpoint_classes_to_the_renderer(self):
        for day, file, entry in (
            (7, '03_play_the_computer.py', 'main'),
            (9, '03_play_battleship.py', 'run'),
            (10, '03_play_battleship.py', 'run'),
        ):
            with self.subTest(day=day):
                lesson = load_checkpoint(day, file)
                renderer = MagicMock()
                function = lesson[entry]
                with patch.dict(function.__globals__, {'Game': renderer}):
                    with patch.object(sys, 'argv', [file, '--smoke']):
                        function()
                session = renderer.call_args.args[0]
                self.assertIs(type(session.match), lesson['Match'])
                self.assertIs(renderer.call_args.kwargs['board_type'], lesson['Board'])
                self.assertIs(renderer.call_args.kwargs['ship_type'], lesson['Ship'])
                renderer.return_value.run.assert_called_once_with(smoke=True)


if __name__ == '__main__':
    unittest.main()
