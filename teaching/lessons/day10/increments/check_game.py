"""Lesson 10 · Check the teaching game rules before a partner demo

Learning goal
A regression test gives the same inputs to the counter and compares the observed count
with the rule.

Predict before running
One shot succeeds and the same shot raises an exception. Trace the count if the update
runs before the board call.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import unittest

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import Board
from teaching.match import Match
from teaching.ship import Scout, Carrier, Cruiser


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def scout_board():
    # The right side of = is evaluated first. The target on the left receives that value.
    # Parentheses call the named function, method or class with the values inside them.
    board = Board()
    # A dot looks up an attribute or method on the object to its left.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    board.place(Scout(4, 1))
    # return immediately ends this call and hands the result back to its caller. A bare
    # return hands back None.
    return board


def fleet_records():
    board = scout_board()
    board.place(Carrier(0, 0))
    board.place(Cruiser(0, 2))
    return board.ships


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class GameChecks(unittest.TestCase):
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    def test_second_new_hit_sinks_scout(self):
        board = scout_board()
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        # Quotes delimit text. Python treats the characters between them as a string value.
        self.assertEqual(board.receive_shot(4, 1)['kind'], 'hit')
        self.assertEqual(board.receive_shot(5, 1)['kind'], 'sunk')

    def test_repeated_shot_preserves_count(self):
        board = scout_board()
        board.receive_shot(4, 1)
        # with enters a context and exits it at the end of the block, including when an
        # exception occurs.
        with self.assertRaises(ValueError):
            board.receive_shot(4, 1)
        self.assertEqual(board.statistics()['shots'], 1)

    def test_victory_and_rematch(self):
        match = Match()
        match.join('gold', 'Gold')
        match.join('blue', 'Blue')
        # for takes one item at a time from the iterable and runs the body for that item.
        # A tuple keeps values in a fixed order. The comma groups the entries, for example a
        # column and row.
        for player in ('gold', 'blue'):
            match.ready(player, fleet_records())
        # Square brackets build a list. A list remembers insertion order and can be changed.
        targets = [(0, 0), (1, 0), (2, 0), (3, 0),
                   (0, 2), (1, 2), (2, 2), (4, 1), (5, 1)]
        # Comma-separated targets unpack values in order. Match each target to the value in
        # the same position.
        # enumerate pairs each item with its index, starting at zero by default.
        for index, (x, y) in enumerate(targets):
            match.attack('gold', x, y)
            # if evaluates its condition and runs the indented block when the result is true.
            # != is true when the two values differ.
            if match.phase != 'finished':
                match.attack('blue', index, 9)
        self.assertEqual(match.phase, 'finished')
        # READ C — This checks the score shown to the winning player.
        self.assertEqual(match.view('gold')['me']['score'], 340)
        match.rematch('gold')
        self.assertEqual(match.phase, 'finished')
        match.rematch('blue')
        self.assertEqual(match.phase, 'placement')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    unittest.main()
