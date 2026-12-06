"""Translate fleet records at the network boundary."""
from battleship_go.ship import FLEET


def encode_fleet(ships):
    return [{'name': ship.name, 'x': ship.x, 'y': ship.y, 'vertical': ship.vertical}
            for ship in ships]


def decode_fleet(records):
    if not isinstance(records, list):
        raise ValueError('Expected a list of ships.')
    ships = []
    for record in records:
        if not isinstance(record, dict) or not isinstance(record.get('name'), str):
            raise ValueError('Expected a named ship.')
        ship_type = FLEET.get(record['name'])
        x, y, vertical = record.get('x'), record.get('y'), record.get('vertical')
        if ship_type is None or type(x) is not int or type(y) is not int or type(vertical) is not bool:
            raise ValueError('Invalid ship record.')
        ships.append(ship_type(x, y, vertical))
    return tuple(ships)
