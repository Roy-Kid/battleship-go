"""Lock two fleets, alternate turns and check the final state."""
from teaching.lab import Lab
from teaching.ship import Carrier, Cruiser, Scout


def show(match_type, args):
    match = match_type()
    match.join('a', 'Alice')
    match.join('b', 'Bob')
    fleet = [Carrier(0, 0), Cruiser(0, 1), Scout(0, 2)]
    match.ready('a', fleet)
    waiting = match.phase
    match.ready('b', fleet)
    targets = [cell for ship in fleet for cell in ship.cells()]
    match.attack('a', *targets[0])
    next_turn = match.turn
    for index, cell in enumerate(targets[1:]):
        match.attack('b', index, 9)
        match.attack('a', *cell)
    state = match.view('a')
    print(f'{waiting} → {next_turn} → {state["phase"]} → {state["me"]["score"]} points')

    def draw(lab):
        lab.shots(state['shots'])
        lab.panel(f'One ready: {waiting}', f'After first shot: {next_turn}',
                  f'Final phase: {state["phase"]}', f'Score: {state["me"]["score"]}')

    Lab('State machines', 'Two ready fleets start a battle. A valid shot ends the turn.').run(
        draw, smoke=args.smoke
    )
