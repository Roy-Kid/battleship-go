from teaching.match import Match
from teaching.ship import Carrier, Cruiser, Scout


def training_fleet():
    return [Carrier(0, 0), Cruiser(0, 2), Scout(4, 4)]


def training_match():
    match = Match()
    match.join('gold', 'Gold')
    match.join('blue', 'Blue')
    return match


def draw_practice(lab, match, message):
    state = match.view('gold')
    for ship in training_fleet():
        lab.ship(ship)
    lab.shots(state['shots'])
    stats = state['me']
    lab.panel(message, f"Phase: {match.phase}", f"Turn: {match.turn or 'none'}",
              f"Score: {stats['score']}   Shots: {stats['shots']}",
              'Practice targets shown so you can predict hits.')
