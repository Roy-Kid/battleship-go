"""Run with python -m unittest discover -s teaching/tests -v."""
import io
import json
import random
import unittest

from teaching.board import Board
from teaching.match import Match
from teaching.network import receive_message, send_message
from teaching.opponent import ComputerOpponent
from teaching.fleet_records import decode_fleet, encode_fleet
from teaching.ship import Cruiser, Scout, Ship


class RulesTests(unittest.TestCase):
    def test_objects_keep_separate_positions(self):
        scout = Scout(4, 1)
        cruiser = Cruiser(6, 2, vertical=True)
        scout.rotate()
        self.assertEqual(scout.cells(), [(4, 1), (4, 2)])
        self.assertEqual(cruiser.cells(), [(6, 2), (6, 3), (6, 4)])

    def test_width_rotates_with_length(self):
        ship = Ship('Practice', 3, 5, 2, 3)
        self.assertEqual(set(ship.cells()), {(x, y) for x in range(3, 6) for y in range(5, 7)})
        ship.rotate()
        self.assertEqual(set(ship.cells()), {(x, y) for x in range(3, 5) for y in range(5, 8)})

    def test_random_layouts_have_nine_distinct_cells(self):
        for seed in range(100):
            board = Board.random_fleet(random.Random(seed))
            checked = decode_fleet(encode_fleet(board.ships))
            occupied = [cell for ship in checked for cell in ship.cells()]
            self.assertTrue(board.complete)
            self.assertEqual(len(occupied), 9)
            self.assertEqual(len(set(occupied)), 9)

    def test_bad_fleets_are_rejected(self):
        fleet = encode_fleet(Board.random_fleet(random.Random(3)).ships)
        match = Match()
        match.join("a", "Alice")
        match.join("b", "Bob")
        bad_name = {**fleet[0], 'name': []}
        off_board = {**fleet[0], 'x': -1}
        for invalid in ([], fleet[:2], fleet + [fleet[0]], [fleet[0]] * 3,
                        [off_board, *fleet[1:]], [bad_name, *fleet[1:]]):
            with self.assertRaises(ValueError):
                match.ready("a", decode_fleet(invalid))

    def test_board_keeps_legal_placement_after_bad_move(self):
        board = Board()
        scout = Scout(4, 1)
        self.assertTrue(board.place(scout))
        self.assertTrue(board.place(Cruiser(6, 2, vertical=True)))
        self.assertFalse(board.place(Scout(5, 2)))
        scout.move_to(9, 1)
        self.assertFalse(board.place(scout))
        board.ships[0].move_to(7, 6)
        self.assertEqual(board.ships[0].cells(), [(4, 1), (5, 1)])

    def test_repeated_and_out_of_range_shots_do_not_change_state(self):
        board = Board.random_fleet(random.Random(0))
        x, y = board.ships[0].cells()[0]
        board.receive_shot(x, y)
        for a, b in ((x, y), (-1, 0), (10, 0), (True, 1), (1.2, 0)):
            with self.assertRaises(ValueError):
                board.receive_shot(a, b)
        self.assertEqual(board.statistics()['shots'], 1)

    def test_ship_sinks_on_last_cell_only(self):
        board = Board.random_fleet(random.Random(0))
        for i, cell in enumerate(board.ships[0].cells()):
            result = board.receive_shot(*cell)
            self.assertEqual(result['kind'], 'sunk' if i == 3 else 'hit')
        self.assertEqual(board.statistics()['score'], 90)

    def test_computer_only_chooses_untried_targets(self):
        cpu = ComputerOpponent(random.Random(5))
        tried = {(x, y) for x in range(10) for y in range(10)}
        tried.remove((5, 7))
        self.assertEqual(cpu.choose_target(tried), (5, 7))

    def new_match(self):
        match = Match()
        match.join('a', 'Alice')
        match.join('b', 'Bob')
        for player, seed in (('a', 1), ('b', 2)):
            match.ready(player, Board.random_fleet(random.Random(seed)).ships)
        return match

    def test_match_turn_and_ready_contract(self):
        match = self.new_match()
        with self.assertRaises(ValueError):
            match.attack('b', 0, 0)
        self.assertEqual(match.turn, 'a')
        with self.assertRaises(ValueError):
            match.ready('a', Board.random_fleet().ships)
        match.attack('a', 0, 0)
        self.assertEqual(match.turn, 'b')
        with self.assertRaises(ValueError):
            match.attack('a', 1, 1)
        match.attack('b', 0, 0)
        with self.assertRaises(ValueError):
            match.attack('a', 0, 0)
        self.assertEqual(match.turn, 'a')
        view = match.view('a')
        self.assertNotIn('fleet', view['enemy'])
        view['fleet'][0].move_to(100, 200)
        view['shots'][0][2]['kind'] = 'sunk'
        self.assertEqual(len(match.view('a')['fleet']), 3)
        self.assertLess(match.view('a')['fleet'][0].x, 10)
        self.assertNotEqual(match.view('a')['shots'][0][2]['kind'], 'sunk')

    def test_full_match_score_and_two_vote_rematch(self):
        match = self.new_match()
        targets = [cell for ship in match.view('b')['fleet'] for cell in ship.cells()]
        occupied = {cell for ship in match.view('a')['fleet'] for cell in ship.cells()}
        water = [(x, y) for x in range(10) for y in range(10) if (x, y) not in occupied]
        for i, target in enumerate(targets):
            match.attack('a', *target)
            if match.phase == 'battle':
                match.attack('b', *water[i])
        self.assertEqual(match.winner, 'a')
        self.assertEqual(match.view('a')['me']['score'], 340)
        with self.assertRaises(ValueError):
            match.attack('a', 9, 9)
        match.rematch('a')
        self.assertEqual(match.phase, 'finished')
        match.rematch('a')
        self.assertEqual(match.view('a')['rematch_votes'], 1)
        self.assertTrue(match.view('a')['voted_rematch'])
        self.assertFalse(match.view('b')['voted_rematch'])
        match.rematch('b')
        self.assertEqual(match.phase, 'placement')
        self.assertEqual(match.round, 2)
        self.assertEqual(match.view('a')['me']['wins'], 1)
        self.assertFalse(match.view('a')['shots'])
        with self.assertRaises(ValueError):
            match.rematch('a')
        for player in ('a', 'b'):
            match.ready(player, Board.random_fleet().ships)
        self.assertEqual(match.turn, 'b')

    def test_duplicate_names_rejected_and_disconnect_explicit(self):
        match = Match()
        match.join('a', 'Alice')
        with self.assertRaises(ValueError):
            match.join('b', 'Alice')
        match.join('b', 'Bob')
        match.leave('a')
        self.assertEqual(match.view('b')['phase'], 'disconnected')


class FramingTests(unittest.TestCase):
    def test_unicode_stars_and_multiple_messages(self):
        stream = io.BytesIO()
        send_message(stream, {'name': 'Båt*Boat'})
        send_message(stream, {'x': 3})
        stream.seek(0)
        self.assertEqual(receive_message(stream), {'name': 'Båt*Boat'})
        self.assertEqual(receive_message(stream), {'x': 3})
        with self.assertRaises(ConnectionError):
            receive_message(stream)

    def test_partial_transport_chunks_are_reassembled_by_reader(self):
        class Chunks(io.RawIOBase):
            def __init__(self, data):
                self.data = bytearray(data)

            def readable(self):
                return True

            def readinto(self, buffer):
                if not self.data:
                    return 0
                size = min(3, len(buffer), len(self.data))
                buffer[:size] = self.data[:size]
                del self.data[:size]
                return size

        message = {'name': 'Båt*Ship', 'action': 'attack', 'x': 3}
        encoded = (json.dumps(message, ensure_ascii=False) + '\n').encode()
        with io.BufferedReader(Chunks(encoded)) as stream:
            self.assertEqual(receive_message(stream), message)

    def test_bad_messages_rejected(self):
        for value in (b'{}', b'[]\n', b'x' * 65537 + b'\n'):
            with self.assertRaises(ValueError):
                receive_message(io.BytesIO(value))


if __name__ == '__main__':
    unittest.main()
