"""Lesson 6 · Build a practice match

Learning goal
A match has a phase and a current player. An action can change both, depending on the
previous state.

Predict before running
Only one fleet is ready. Predict the phase. Then trace the first valid shot after both
fleets are ready.

Notation used below
- Square brackets build a list. A list remembers insertion order and can be changed.
- Parentheses call the named function, method or class with the values inside them.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.match import Match
from teaching.ship import Carrier, Cruiser, Scout


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def training_fleet():
    # return immediately ends this call and hands the result back to its caller. A bare
    # return hands back None.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    return [Carrier(0, 0), Cruiser(0, 2), Scout(4, 4)]


def training_match():
    # The right side of = is evaluated first. The target on the left receives that value.
    match = Match()
    # A dot looks up an attribute or method on the object to its left.
    # Quotes delimit text. Python treats the characters between them as a string value.
    match.join('gold', 'Gold')
    match.join('blue', 'Blue')
    return match


def draw_practice(lab, match, message):
    state = match.view('gold')
    # for takes one item at a time from the iterable and runs the body for that item.
    for ship in training_fleet():
        lab.ship(ship)
    # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
    # dictionary uses a key.
    lab.shots(state['shots'])
    stats = state['me']
    # An f-string evaluates the expressions in braces and inserts their values into the text.
    # or evaluates the right operand only if the left one is falsy.
    lab.panel(message, f"Phase: {match.phase}", f"Turn: {match.turn or 'none'}",
              f"Score: {stats['score']}   Shots: {stats['shots']}",
              'Practice targets shown so you can predict hits.')
