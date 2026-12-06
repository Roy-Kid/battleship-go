from functools import partial

from battleship_runtime.fleet import decode_fleet as decode_records, encode_fleet as encode_fleet
from battleship_go.ship import FLEET

decode_fleet = partial(decode_records, ship_types=FLEET)
