"""Check the game definitions in 03_play_battleship.py before a partner demo."""
from pathlib import Path
import runpy
import unittest


# Load the student's checkpoint without opening its game window.
checkpoint = runpy.run_path(
    str(Path(__file__).with_name('03_play_battleship.py')),
    run_name='checked_battleship',
)
Ship = checkpoint['Ship']
Board = checkpoint['Board']
Match = checkpoint['Match']


def scout_board():
    board = Board()
    board.place(Ship('Scout', 4, 1))
    return board


def fleet_records():
    board = scout_board()
    board.place(Ship('Carrier', 0, 0))
    board.place(Ship('Cruiser', 0, 2))
    return board.fleet_records()


class GameChecks(unittest.TestCase):
    def test_second_new_hit_sinks_scout(self):
        board = scout_board()
        self.assertEqual(board.receive_shot(4, 1)['kind'], 'hit')
        self.assertEqual(board.receive_shot(5, 1)['kind'], 'sunk')

    def test_repeated_shot_preserves_count(self):
        board = scout_board()
        board.receive_shot(4, 1)
        with self.assertRaises(ValueError):
            board.receive_shot(4, 1)
        self.assertEqual(board.statistics()['shots'], 1)

    def test_victory_and_rematch(self):
        match = Match()
        match.join('gold', 'Gold')
        match.join('blue', 'Blue')
        for player in ('gold', 'blue'):
            match.ready(player, fleet_records())
        targets = [(0, 0), (1, 0), (2, 0), (3, 0),
                   (0, 2), (1, 2), (2, 2), (4, 1), (5, 1)]
        for index, (x, y) in enumerate(targets):
            match.attack('gold', x, y)
            if match.phase != 'finished':
                match.attack('blue', index, 9)
        self.assertEqual(match.phase, 'finished')
        # READ C — This checks the score shown to the winning player.
        self.assertEqual(match.view('gold')['me']['score'], 340)
        match.rematch('gold')
        self.assertEqual(match.phase, 'finished')
        match.rematch('blue')
        self.assertEqual(match.phase, 'placement')


if __name__ == '__main__':
    unittest.main()
