SIZE = 10
LENGTHS = {'Carrier': 4, 'Cruiser': 3, 'Scout': 2}


def cells(ship):
    length = LENGTHS[ship['name']]
    if ship['vertical']:
        return [(ship['x'], ship['y'] + step) for step in range(length)]
    return [(ship['x'] + step, ship['y']) for step in range(length)]


def can_place(fleet, candidate, ignore=None):
    occupied = {cell for ship in fleet if ship['name'] != ignore for cell in cells(ship)}
    return all(0 <= x < SIZE and 0 <= y < SIZE and (x, y) not in occupied
               for x, y in cells(candidate))


def draw_records(lab, fleet, selected, title, notice):
    for index, ship in enumerate(fleet):
        lab.grid.ship((60, 110), ship['x'], ship['y'], LENGTHS[ship['name']], ship['vertical'])
        color = (250, 195, 88) if index == selected else (100, 224, 164)
        for cell in cells(ship):
            lab.grid.outline((60, 110), cell, color)
    ship = fleet[selected]
    position = (ship['x'], ship['y'])
    lab.grid.outline((60, 110), position, (255, 255, 255), inset=1)
    lab.panel(title, f'selected = {selected}', f"name = {ship['name']!r}",
              f"x = {ship['x']}", f"y = {ship['y']}", f"vertical = {ship['vertical']}",
              f'position = {position}', f'cells = {cells(ship)}')
    lab.text(notice, 60, 555, (250, 195, 88))
