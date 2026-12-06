"""Lesson 1 · Reference implementation

Learning goal
An object remembers its position, size and heading between frames.

Predict before running
Start with two ships facing the same way. Turn only one. Which angle should change?

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- A whole-number literal supplies an int, as used for cell counts and coordinates.
- The right side of = is evaluated first. The target on the left receives that value.
- A dot looks up an attribute or method on the object to its left.
"""

# class defines a new type. Indentation groups its methods and attributes.
class ShipSprite:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    # A default after = supplies the parameter value when the caller omits it.
    def __init__(self, x=300, y=220, width=45, height=90):
        # Comma-separated targets unpack values in order. Match each target to the value in
        # the same position.
        # A tuple keeps values in a fixed order. The comma groups the entries, for example a
        # column and row.
        self.x, self.y = x, y
        self.width, self.height = width, height
        self.angle = 0

    def move(self, dx, dy):
        # An augmented assignment combines the old value with the right operand and stores
        # the result in the target.
        # + adds numbers or joins compatible sequences, depending on the operands.
        self.x += dx
        self.y += dy

    def rotate(self):
        self.angle += 90
