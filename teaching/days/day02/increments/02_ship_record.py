"""Change the fields of one ship dictionary."""

# Teacher supplied. Locate the shared course code when running this file directly.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))

from teaching.lab import Lab

# READ — The game definitions used by this checkpoint are included here.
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


def main():
    # EDIT B1–B3 — PPT 5–7. Work in the same dictionary for all three edits.
    ship = {
        'name': 'Scout',
        'x': 2,
        'y': 3,
        'vertical': False,
    }
    notice = 'Click a grid cell to change the data.'

    def click(x, y):
        nonlocal notice
        candidate = {**ship, 'x': x, 'y': y}
        if can_place([ship], candidate, ignore=ship['name']):
            # READ B4 — PPT 8. A legal click updates the position fields.
            ship['x'], ship['y'] = x, y
            notice = 'Position updated in the dictionary.'
        else:
            notice = 'That placement would take the ship outside the board.'

    def key(name):
        nonlocal notice
        if name == 'r':
            candidate = {**ship, 'vertical': not ship['vertical']}
            if can_place([ship], candidate, ignore=ship['name']):
                # READ B2 — PPT 6. R updates the orientation field.
                ship['vertical'] = candidate['vertical']
                notice = 'Orientation updated in the dictionary.'
            else:
                notice = 'There is no room to rotate here.'

    def draw(lab):
        draw_records(lab, [ship], 0, 'Ship dictionary', notice)

    Lab('02 Dictionary places a ship', 'Click to move. Press R to rotate.', fps=60).run(
        draw, click=click, key=key)


if __name__ == '__main__':
    main()
