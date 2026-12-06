"""Lesson 3 · Student exercise · Independent instances and inheritance

Learning goal
A class describes a kind of object. Each instance has its own attributes, even when two
ships share a method.
Follow name from an argument into an instance attribute. When a subclass calls super(),
trace which instance receives the inherited behavior.

Predict before running
Trace scout.rotate(). Which object becomes self, and which ship keeps its direction?

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- True and False are Boolean values, useful for flags such as ship orientation.
- Parentheses call the named function, method or class with the values inside them.
- Quotes delimit text. Python treats the characters between them as a string value.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.

Trace on paper
    first = Ship('Scout', 2, 3, 1, 2)
    second = Ship('Scout', 2, 3, 1, 2)
After TODO A, these have equal starting coordinates but are separate instances. Predict
second.vertical after rotating first.
"""

# from … import … brings selected names into this file so they can be used directly.
from teaching.lessons.day03.scene import show
from teaching.lesson import run
# as gives an imported name a local spelling. Both names refer to the same object.
from teaching import ship as solution


# class defines a new type. Indentation groups its methods and attributes.
class Ship:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    # A default after = supplies the parameter value when the caller omits it.
    def __init__(self, name, x, y, width, length, vertical=False):
        # TODO A: Store the six arguments on this instance.
        # raise interrupts normal execution with an exception. A matching except block can
        # handle it.
        # NotImplementedError marks an unfinished exercise. The message identifies the task
        # to complete.
        raise NotImplementedError('TODO A: Store the ship attributes on self.')

    # The Boolean operator not turns True into False and False into True. Which attribute
    # records this ship’s orientation?
    def rotate(self):
        # TODO B: Toggle self.vertical.
        raise NotImplementedError('TODO B: Toggle the vertical attribute.')


# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
# Cruiser inherits rotate from Ship. Calling cruiser.rotate() binds self to that cruiser.
class Cruiser(Ship):
    def __init__(self, x, y, vertical=False):
        # TODO C: Call super().__init__ to make a Cruiser 1 cell wide and 3 cells long.
        raise NotImplementedError('TODO C: Initialize a Cruiser through its parent class.')


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    # A dot looks up an attribute or method on the object to its left.
    # With F5, show receives the student implementation; --answer selects the reference.
    run(show, (Ship, Cruiser), (solution.Ship, solution.Cruiser))
