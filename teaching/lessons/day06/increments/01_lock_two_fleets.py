"""Lesson 6 · A match enters battle when both players are ready

Learning goal
A match has a phase and a current player. An action can change both, depending on the
previous state.

Predict before running
Only one fleet is ready. Predict the phase. Then trace the first valid shot after both
fleets are ready.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.lessons.day06.practice import draw_practice, training_match, training_fleet


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # The right side of = is evaluated first. The target on the left receives that value.
    # Parentheses call the named function, method or class with the values inside them.
    match = training_match()
    # A dot looks up an attribute or method on the object to its left.
    # Quotes delimit text. Python treats the characters between them as a string value.
    match.ready('gold', training_fleet())
    # EDIT A — Remove the # to make Blue ready too.
    # match.ready('blue', training_fleet())

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def lock_blue(key):
        # if evaluates its condition and runs the indented block when the result is true.
        # and evaluates the right operand only if the left one is truthy.
        # == compares values and gives a Boolean result.
        if key == 'space' and match.phase == 'placement':
            match.ready('blue', training_fleet())

    # lambda builds a small function from one expression. Everything after its colon is the
    # result of a later call.
    # In a call, name=value directs a value to that specific parameter.
    Lab('Lock two fleets', 'Press Space to lock Blue and check the change.').run(
        lambda lab: draw_practice(lab, match, 'Gold is ready.'), key=lock_blue)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
