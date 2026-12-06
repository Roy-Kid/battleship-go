from functools import partial

from teaching.runtime.fleet import decode_fleet as decode_records, encode_fleet as encode_fleet
from teaching.ship import FLEET

decode_fleet = partial(decode_records, ship_types=FLEET)
