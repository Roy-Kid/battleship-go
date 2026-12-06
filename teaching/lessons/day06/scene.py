"""Lesson 6 · Lock two fleets, alternate turns and check the final state

Learning goal
A match has a phase and a current player. An action can change both, depending on the
previous state.

Predict before running
Only one fleet is ready. Predict the phase. Then trace the first valid shot after both
fleets are ready.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lab import Lab
from teaching.ship import Carrier, Cruiser, Scout


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def show(match_type, args):
    # The right side of = is evaluated first. The target on the left receives that value.
    # Parentheses call the named function, method or class with the values inside them.
    match = match_type()
    # A dot looks up an attribute or method on the object to its left.
    # Quotes delimit text. Python treats the characters between them as a string value.
    match.join('a', 'Alice')
    match.join('b', 'Bob')
    # Square brackets build a list. A list remembers insertion order and can be changed.
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    fleet = [Carrier(0, 0), Cruiser(0, 1), Scout(0, 2)]
    match.ready('a', fleet)
    waiting = match.phase
    match.ready('b', fleet)
    # Read the comprehension from its for clauses to its output expression. Any if clause
    # filters the items first.
    targets = [cell for ship in fleet for cell in ship.cells()]
    # * in a call unpacks an iterable into separate positional arguments, in order.
    # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
    # dictionary uses a key.
    match.attack('a', *targets[0])
    next_turn = match.turn
    # for takes one item at a time from the iterable and runs the body for that item.
    # Comma-separated targets unpack values in order. Match each target to the value in the
    # same position.
    # enumerate pairs each item with its index, starting at zero by default.
    # A colon inside brackets selects a slice. Its stop position is excluded.
    for index, cell in enumerate(targets[1:]):
        match.attack('b', index, 9)
        match.attack('a', *cell)
    state = match.view('a')
    # An f-string evaluates the expressions in braces and inserts their values into the text.
    print(f'{waiting} → {next_turn} → {state["phase"]} → {state["me"]["score"]} points')

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def draw(lab):
        lab.shots(state['shots'])
        lab.panel(f'One ready: {waiting}', f'After first shot: {next_turn}',
                  f'Final phase: {state["phase"]}', f'Score: {state["me"]["score"]}')

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # In a call, name=value directs a value to that specific parameter.
    Lab('State machines', 'Two ready fleets start a battle. A valid shot ends the turn.').run(
        draw, smoke=args.smoke
    )
