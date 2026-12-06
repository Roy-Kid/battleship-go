"""Show the winning captain and request a fresh round."""
from battleship_go.gui.button import Button
from battleship_go.gui.card import Card
from battleship_go.gui.label import Label


class Podium:
    def __init__(self, winner):
        self.card = Card(pos_x=100, pos_y=140, width=300, height=200)
        self.winner = Label(145, 203, f'The winner is: {winner}')
        self.restart = Button('New game', 187, 260, 120, 40)

    def handle(self, event, session):
        if self.restart.clicked(event):
            session.rematch()

    def draw(self, screen, session):
        for item in (self.card, self.winner, self.restart):
            item.draw(screen)
