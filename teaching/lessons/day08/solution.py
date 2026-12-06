"""Lesson 8 · Reference implementation

Learning goal
A Shot carries a sender and a target. JSON text can travel to another process, which
rebuilds the data.

Predict before running
Follow (3, 4) from Python values into a message and back. Where is the value text, and
where is it a number?

Notation used below
- Quotes delimit text. Python treats the characters between them as a string value.
- A dot looks up an attribute or method on the object to its left.
"""

# from … import … brings selected names into this file so they can be used directly.
from dataclasses import dataclass
# import loads a module. Use its name before a dot to reach the tools it supplies.
import json


# @dataclass generates methods such as __init__ from the declared fields.
@dataclass
# class defines a new type. Indentation groups its methods and attributes.
class Shot:
    # An annotation after a colon describes the intended type of this name. It does not
    # convert an assigned value.
    name: str
    x: int
    y: int

    # def names a block of instructions. Its body runs when called. The colon and indentation
    # mark the body.
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    def message(self):
        # return immediately ends this call and hands the result back to its caller. A bare
        # return hands back None.
        # A dictionary pairs keys with values. The colon separates each key from its value.
        return {'action': 'attack', 'name': self.name, 'x': self.x, 'y': self.y}

    def to_json(self):
        # Parentheses call the named function, method or class with the values inside them.
        return json.dumps(self.message())

    # @classmethod binds the class to cls. Calling cls(...) constructs an instance of the
    # class that received the call.
    @classmethod
    def from_json(cls, signal):
        # The right side of = is evaluated first. The target on the left receives that value.
        message = json.loads(signal)
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        # For Alice’s message, cls receives three arguments: the sender name and two
        # integer coordinates. The result is a new Shot instance.
        return cls(message['name'], message['x'], message['y'])
