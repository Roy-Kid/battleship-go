"""Lesson 6 · Play a full practice round against a predictable rival

Learning goal
A match has a phase and a current player. An action can change both, depending on the
previous state.

Predict before running
Only one fleet is ready. Predict the phase. Then trace the first valid shot after both
fleets are ready.

Notation used below
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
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
    # EDIT C — Start with 0 instead of 9 and see where Blue starts firing.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    blue_row = 9
    # Read the comprehension from its for clauses to its output expression. Any if clause
    # filters the items first.
    # - subtracts the right operand from the left.
    # % returns the remainder. With a positive grid size this can wrap a position into range.
    # range produces successive integers and excludes the stop value. range(3) visits 0, 1,
    # 2.
    # With blue_row = 9 and offset = 0, the first two targets are (0, 9) and (1, 9). The
    # inner x loop completes a row before offset changes.
    targets = [(x, (blue_row - offset) % SIZE) for offset in range(SIZE) for x in range(SIZE)]
    # iter creates an iterator and next consumes its next item. Its position persists between
    # calls.
    blue_order = iter(targets)
    message = 'Can Gold finish in exactly nine shots?'

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def play_turn(x, y):
        # nonlocal makes assignment update the binding in the enclosing function.
        nonlocal message
        # try encloses work that may raise. If an exception occurs, execution jumps to a
        # matching handler.
        try:
            gold = match.attack('gold', x, y)
        # except handles the listed exception types. An as name, when present, refers to the
        # caught exception.
        except ValueError as error:
            message = str(error)
            # return immediately ends this call and hands the result back to its caller. A
            # bare return hands back None.
            return
        # READ C — A finished match never gives the next turn to Blue.
        # if evaluates its condition and runs the indented block when the result is true.
        # == compares values and gives a Boolean result.
        if match.phase == 'finished':
            # An f-string evaluates the expressions in braces and inserts their values into
            # the text.
            message = f'{match.winner.title()} wins!'
        # else runs the alternative block when the previous conditions did not match.
        else:
            target = next(blue_order)
            # * in a call unpacks an iterable into separate positional arguments, in order.
            blue = match.attack('blue', *target)
            # value[key] reads or updates one entry. A sequence uses an index starting at
            # zero; a dictionary uses a key.
            message = f"Gold: {gold['kind']}. Blue {target}: {blue['kind']}."
            if match.phase == 'finished':
                message = f'{match.winner.title()} wins!'

    # lambda builds a small function from one expression. Everything after its colon is the
    # result of a later call.
    # In a call, name=value directs a value to that specific parameter.
    Lab('Finish the match', 'Click ship cells. After a win, click again and read the score.').run(
        lambda lab: draw_practice(lab, match, message), click=play_turn)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
