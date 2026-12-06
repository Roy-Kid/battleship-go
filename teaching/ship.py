"""Ship geometry

Learning goal
Draw the cells returned by one instance before and after rotate(). The anchor stays at
the same coordinate.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- True and False are Boolean values, useful for flags such as ship orientation.
- Parentheses call the named function, method or class with the values inside them.
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# class defines a new type. Indentation groups its methods and attributes.
class Ship:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    # A default after = supplies the parameter value when the caller omits it.
    def __init__(self, name, x, y, width, length, vertical=False):
        # The right side of = is evaluated first. The target on the left receives that value.
        # A dot looks up an attribute or method on the object to its left.
        self.name = name
        self.x = x
        self.y = y
        self.width = width
        self.length = length
        self.vertical = vertical

    def move_to(self, x, y):
        # Comma-separated targets unpack values in order. Match each target to the value in
        # the same position.
        # A tuple keeps values in a fixed order. The comma groups the entries, for example a
        # column and row.
        self.x, self.y = x, y

    def rotate(self):
        # not reverses the truth value of the expression that follows.
        self.vertical = not self.vertical

    def cells(self):
        # A if condition else B is an expression: it evaluates just the chosen branch and
        # supplies that value.
        columns, rows = (self.width, self.length) if self.vertical else (self.length, self.width)
        # return immediately ends this call and hands the result back to its caller. A bare
        # return hands back None.
        # Read the comprehension from its for clauses to its output expression. Any if clause
        # filters the items first.
        # + adds numbers or joins compatible sequences, depending on the operands.
        # range produces successive integers and excludes the stop value. range(3) visits 0,
        # 1, 2.
        return [(self.x + column, self.y + row)
                for row in range(rows) for column in range(columns)]


# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class Carrier(Ship):
    def __init__(self, x, y, vertical=False):
        # super() finds inherited behavior; calling its method uses the current instance.
        # A whole-number literal supplies an int, as used for cell counts and coordinates.
        super().__init__('Carrier', x, y, 1, 4, vertical)


class Cruiser(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Cruiser', x, y, 1, 3, vertical)


class Scout(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Scout', x, y, 1, 2, vertical)


# A dictionary pairs keys with values. The colon separates each key from its value.
FLEET = {'Carrier': Carrier, 'Cruiser': Cruiser, 'Scout': Scout}
