from teaching.ship import Cruiser, Scout


if __name__ == '__main__':
    position = (2, 3)
    scout = Scout(*position)
    fleet = [scout, Cruiser(5, 6)]
    by_name = {ship.name: ship for ship in fleet}
    by_name['Scout'].move_to(4, 3)
    print('Position:', (scout.x, scout.y))
    print('Fleet:', [ship.name for ship in fleet])
    occupied = {cell for ship in fleet for cell in ship.cells()}
    print('Occupied:', sorted(occupied))
