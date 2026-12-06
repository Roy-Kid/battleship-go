"""Lesson 6 · Student exercise · Phases and turns

Learning goal
A match has a phase and a current player. An action can change both, depending on the
previous state.
A loop visits player IDs. A condition distinguishes the active ID from its opponent, and
return ends the search.

Predict before running
Only one fleet is ready. Predict the phase. Then trace the first valid shot after both
fleets are ready.

Notation used below
- Parentheses call the named function, method or class with the values inside them.
- Quotes delimit text. Python treats the characters between them as a string value.

Trace on paper
    players = ('gold', 'blue')
    players[0] != players[1]
The expression is True. If gold has just fired, which identity should receive the next
turn?
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lessons.day06.scene import show
from teaching.lesson import run
from teaching.match import Match


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class PracticeMatch(Match):
    # def names a block of instructions. Its body runs when called. The colon and indentation
    # mark the body.
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # for visits each player ID. Compare IDs with !=. A return inside the loop ends the
    # search immediately; None can represent a missing opponent.
    def next_player(self, identity):
        # TODO A: Loop through self.player_ids.
        # TODO B: Return the other identity, or None if there is no other player.
        # raise interrupts normal execution with an exception. A matching except block can
        # handle it.
        # NotImplementedError marks an unfinished exercise. The message identifies the task
        # to complete.
        raise NotImplementedError('TODO A: Return the other player when present.')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # With F5, show receives the student implementation; --answer selects the reference.
    run(show, PracticeMatch, Match)
