"""Lesson 6 · A valid attack passes the turn to the other player

Learning goal
A match has a phase and a current player. An action can change both, depending on the
previous state.

Predict before running
Only one fleet is ready. Predict the phase. Then trace the first valid shot after both
fleets are ready.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.board import SIZE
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
    match.ready('blue', training_fleet())
    message = 'Gold attacks first.'
    # EDIT B — Change this cell to (0, 0) for a Blue hit instead of a miss.
    # A tuple keeps values in a fixed order. The comma groups the entries, for example a
    # column and row.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    blue_target = (9, 9)
    # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
    # dictionary uses a key.
    # + adds numbers or joins compatible sequences, depending on the operands.
    # * between operands multiplies numbers or repeats a sequence.
    start = blue_target[0] + SIZE * blue_target[1]
    # A generator expression produces items on demand as its consumer asks for them.
    # % returns the remainder. With a positive grid size this can wrap a position into range.
    # range produces successive integers and excludes the stop value. range(3) visits 0, 1,
    # 2.
    order = ((start + offset) % (SIZE * SIZE) for offset in range(SIZE * SIZE))

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def gold_shot(x, y):
        # nonlocal makes assignment update the binding in the enclosing function.
        nonlocal message
        # try encloses work that may raise. If an exception occurs, execution jumps to a
        # matching handler.
        try:
            result = match.attack('gold', x, y)
            # An f-string evaluates the expressions in braces and inserts their values into
            # the text.
            message = f"Gold: {result['kind']}."
        # except handles the listed exception types. An as name, when present, refers to the
        # caught exception.
        except ValueError as error:
            message = str(error)

    def blue_shot(key):
        nonlocal message
        # if evaluates its condition and runs the indented block when the result is true.
        # and evaluates the right operand only if the left one is truthy.
        # == compares values and gives a Boolean result.
        if key == 'space' and match.turn == 'blue':
            # iter creates an iterator and next consumes its next item. Its position persists
            # between calls.
            index = next(order)
            # // uses floor division, rounding the quotient down.
            result = match.attack('blue', index % SIZE, index // SIZE)
            message = f"Blue: {result['kind']}."

    # lambda builds a small function from one expression. Everything after its colon is the
    # result of a later call.
    # In a call, name=value directs a value to that specific parameter.
    Lab('Whose turn?', 'Click for Gold. Press Space for Blue. Try two Gold clicks in a row.').run(
        lambda lab: draw_practice(lab, match, message), click=gold_shot, key=blue_shot)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
