from teaching.runtime.network import (
    Connection as RemoteConnection,
    receive_message as receive_message,
    send_message as send_message,
)
from teaching.ship import FLEET


class Connection(RemoteConnection):
    ship_types = FLEET
