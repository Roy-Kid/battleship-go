"""Lesson 1 · Student exercise · Ship position and rotation

Learning goal
An object remembers its position, size and heading between frames.
Read __init__ as the setup step and rotate as an order you can give repeatedly. Track
the difference between the local name x and the attribute self.x.

Predict before running
Start with two ships facing the same way. Turn only one. Which angle should change?

Notation used below
- The opening triple quotes enclose the module docstring. A # starts a comment;
  Python skips the rest of that line.
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- The right side of = is evaluated first. The target on the left receives that value.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
- Parentheses call the named function, method or class with the values inside them.
- A dot looks up an attribute or method on the object to its left.
- Quotes delimit text. Python treats the characters between them as a string value.

Trace on paper
    ship = ShipSprite(2, 3)
    ship.move(1, 0)
Now ship.x is 3 and ship.y is still 3. Which attribute should rotate affect?
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lessons.day01.solution import ShipSprite
from teaching.lesson import run
from teaching.lessons.day01.scene import show


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class PracticeShip(ShipSprite):
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self):
        # TODO A: Change the starting position.
        # Comma-separated targets unpack values in order. Match each target to the value in
        # the same position.
        # A whole-number literal supplies an int, as used for cell counts and coordinates.
        # After unpacking, x is 200 and y is 180. Swap the numbers and predict the new
        # position.
        x, y = 200, 180
        # TODO B: Change the dimensions.
        # super() finds inherited behavior; calling its method uses the current instance.
        # In a call, name=value directs a value to that specific parameter.
        # width=60 fills the width parameter by name. Step into the parent initializer to
        # see where self.width is stored.
        super().__init__(x, y, width=60, height=120)

    # An attribute keeps its value after a call. Compare a local variable angle with
    # self.angle on the receiving ship.
    # += adds an increment and stores the result. For example, fuel += 2 takes 5 to 7.
    def rotate(self):
        # TODO C: Update the angle on this ship.
        # raise interrupts normal execution with an exception. A matching except block can
        # handle it.
        # NotImplementedError marks an unfinished exercise. The message identifies the task
        # to complete.
        raise NotImplementedError('TODO C: self.angle += 90')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # With F5, show receives the student implementation; --answer selects the reference.
    run(show, PracticeShip, ShipSprite)
