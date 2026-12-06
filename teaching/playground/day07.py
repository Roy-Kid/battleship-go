"""Lesson 7 · Student exercise · Choosing an untried cell

Learning goal
Target selection has two steps: form the set of legal choices, then let the opponent
choose one.
Trace the nested row and column loops on paper. A set answers “tried already?” while a
list holds the remaining candidates for random selection.

Predict before running
On a two-by-two grid with three tried cells, how many possible choices remain?

Notation used below
- Parentheses call the named function, method or class with the values inside them.
- Quotes delimit text. Python treats the characters between them as a string value.

Trace on paper
    tried = {(0, 0), (0, 1), (1, 0)}
    (1, 1) not in tried
This is True. On a two-by-two board, (1, 1) is the only legal choice.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import SIZE
from teaching.lessons.day07.scene import show
from teaching.lesson import run
from teaching.opponent import ComputerOpponent


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class PracticeOpponent(ComputerOpponent):
    # def names a block of instructions. Its body runs when called. The colon and indentation
    # mark the body.
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # range(SIZE) stops before SIZE. Nested loops form (x, y) pairs; not in rules out tried
    # cells. Append legal pairs to a list before choosing from it.
    def choose_target(self, tried):
        # TODO A: Loop over the SIZE × SIZE grid and keep cells absent from tried.
        # TODO B: Use self.rng.choice to select one candidate.
        # raise interrupts normal execution with an exception. A matching except block can
        # handle it.
        # NotImplementedError marks an unfinished exercise. The message identifies the task
        # to complete.
        raise NotImplementedError('TODO A: Choose one cell the computer has not tried.')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # With F5, show receives the student implementation; --answer selects the reference.
    run(show, PracticeOpponent, ComputerOpponent)
