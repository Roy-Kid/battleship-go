"""Fleet messages

Learning goal
Trace how a ship name selects the ship class used when reconstructing a fleet.

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
"""

# from … import … brings selected names into this file so they can be used directly.
from functools import partial

# as gives an imported name a local spelling. Both names refer to the same object.
from teaching.runtime.fleet import decode_fleet as decode_records, encode_fleet as encode_fleet
from teaching.ship import FLEET

# Parentheses call the named function, method or class with the values inside them.
# In a call, name=value directs a value to that specific parameter.
decode_fleet = partial(decode_records, ship_types=FLEET)
