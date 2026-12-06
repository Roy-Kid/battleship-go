"""Window and assets

Learning goal
Follow a scene from window setup to drawing. Check where the font or image path comes
from.

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- A dot looks up an attribute or method on the object to its left.
- Parentheses call the named function, method or class with the values inside them.
"""

# from … import … brings selected names into this file so they can be used directly.
from pathlib import Path

# as gives an imported name a local spelling. Both names refer to the same object.
from teaching.runtime.window import Window as PygameWindow

# / divides and produces a floating-point result.
# Quotes delimit text. Python treats the characters between them as a string value.
ASSETS = Path(__file__).resolve().parent / 'assets'


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class Window(PygameWindow):
    assets = ASSETS
