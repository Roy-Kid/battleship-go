"""Client connections

Learning goal
Trace how an outgoing command and an incoming reply cross the boundary between the game
and its connection.
"""

# from … import … brings selected names into this file so they can be used directly.
# as gives an imported name a local spelling. Both names refer to the same object.
from teaching.runtime.network import (
    Connection as RemoteConnection,
    receive_message as receive_message,
    send_message as send_message,
)
from teaching.ship import FLEET


# class defines a new type. Indentation groups its methods and attributes.
# The name in parentheses is the parent class. The new class inherits its behavior and may
# replace individual methods.
class Connection(RemoteConnection):
    # The right side of = is evaluated first. The target on the left receives that value.
    ship_types = FLEET
