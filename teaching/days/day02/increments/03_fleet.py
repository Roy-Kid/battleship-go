"""Pick a ship dictionary from a list and move it."""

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
    # EDIT C1/C3 — PPT 10/12. Each line below is a separate ship record.
    fleet = [
        {'name': 'Scout', 'x': 2, 'y': 3, 'vertical': False},
        {'name': 'Cruiser', 'x': 5, 'y': 6, 'vertical': True},
    ]
    # EDIT C2 — PPT 11. Choose the initial list index.
    selected = 0
    notice = 'Click a grid cell to change the data.'

    def click(x, y):
        nonlocal notice
        current = fleet[selected]
        candidate = {**current, 'x': x, 'y': y}
        # READ D — PPT 13. Reject invalid data before updating the record.
        if can_place(fleet, candidate, ignore=current['name']):
            current['x'], current['y'] = x, y
            notice = 'The selected ship moved.'
        else:
            notice = 'That move would overlap another ship or leave the board.'

    def key(name):
        nonlocal selected, notice
        if name in ('1', '2'):
            # READ C2 — Keys 1 and 2 choose list indices 0 and 1.
            selected = int(name) - 1
        if name == 'r':
            current = fleet[selected]
            candidate = {**current, 'vertical': not current['vertical']}
            if can_place(fleet, candidate, ignore=current['name']):
                current['vertical'] = candidate['vertical']
                notice = 'The selected ship turned.'
            else:
                notice = 'There is no room to rotate here.'

    def draw(lab):
        draw_records(lab, fleet, selected, 'Fleet list', notice)

    Lab('03 List places a fleet', 'Click to move. R rotates. Press 1 or 2 to select.', fps=60).run(
        draw, click=click, key=key)


if __name__ == '__main__':
    main()
