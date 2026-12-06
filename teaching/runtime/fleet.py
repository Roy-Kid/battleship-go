"""Encoding and decoding fleets

Learning goal
Compare a ship object with its transmitted fields. Predict what happens if a record
lacks a valid coordinate.

Notation used below
- Quotes delimit text. Python treats the characters between them as a string value.
- A dot looks up an attribute or method on the object to its left.
- Parentheses call the named function, method or class with the values inside them.
- None represents the absence of a value. It is distinct from zero or an empty string.
"""

# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def encode_fleet(ships):
    # return immediately ends this call and hands the result back to its caller. A bare
    # return hands back None.
    # Read the comprehension from its for clauses to its output expression. Any if clause
    # filters the items first.
    # A dictionary pairs keys with values. The colon separates each key from its value.
    return [{'name': ship.name, 'x': ship.x, 'y': ship.y, 'vertical': ship.vertical}
            for ship in ships]


# A bare * in the parameter list makes the following parameters keyword-only.
def decode_fleet(records, *, ship_types):
    # if evaluates its condition and runs the indented block when the result is true.
    # not reverses the truth value of the expression that follows.
    if not isinstance(records, list):
        # raise interrupts normal execution with an exception. A matching except block can
        # handle it.
        raise ValueError('Expected a list of ships.')
    # The right side of = is evaluated first. The target on the left receives that value.
    # Square brackets build a list. A list remembers insertion order and can be changed.
    ships = []
    # for takes one item at a time from the iterable and runs the body for that item.
    for record in records:
        # or evaluates the right operand only if the left one is falsy.
        if not isinstance(record, dict) or not isinstance(record.get('name'), str):
            raise ValueError('Expected a named ship.')
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        ship_type = ship_types.get(record['name'])
        # Comma-separated targets unpack values in order. Match each target to the value in
        # the same position.
        # A tuple keeps values in a fixed order. The comma groups the entries, for example a
        # column and row.
        x, y, vertical = record.get('x'), record.get('y'), record.get('vertical')
        # is checks whether the two references point to the very same object.
        # is not checks that two references point to different objects.
        if ship_type is None or type(x) is not int or type(y) is not int or type(vertical) is not bool:
            raise ValueError('Invalid ship record.')
        ships.append(ship_type(x, y, vertical))
    return tuple(ships)
