"""Play the original two-player Battleship Go."""
import argparse

from battleship_go.gui.dev_sign import DevSign
from battleship_go.gui.map_widget import MapWidget
from battleship_go.network import Connection
from battleship_go.sprites.ship import ShipSprites
from battleship_go.stages.battle import Battle
from battleship_go.stages.intro import Intro
from battleship_go.stages.podium import Podium
from battleship_go.stages.ship_location import ShipLocation
from battleship_go.window import Window


class Game:
    def __init__(self, window):
        self.window = window
        self.intro = Intro()
        self.sign = DevSign(325, 475)
        self.session = None
        self.phase = 'lobby'
        self.stage = self.intro

    def frame(self, events):
        if self.session:
            self.session.tick()
            state = self.session.state
            if self.session.fatal or (state and state['phase'] == 'disconnected'):
                message = self.session.error or 'Connection ended. Connect again.'
                self.intro.status.change_text(message[:36])
                self.session.close()
                self.session = None
                self.phase = 'lobby'
                self.stage = self.intro
            elif state and state['phase'] != self.phase:
                self.phase = state['phase']
                if self.phase == 'placement':
                    self.maps = MapWidget(73, 25)
                    self.sprites = ShipSprites(self.maps.grid)
                    self.stage = ShipLocation(self.maps, self.sprites)
                elif self.phase == 'battle':
                    self.stage = Battle(self.maps, self.sprites)
                elif self.phase == 'finished':
                    self.stage = Podium(state['winner'])

        screen = self.window.screen
        screen.fill((231, 231, 219))
        if self.stage is self.intro:
            if self.session is None:
                for event in events:
                    address = self.intro.handle(event)
                    if address is not None:
                        self.session = Connection(*address)
                        self.intro.status.change_text('Waiting for player…')
                        break
            self.intro.draw(screen, connecting=self.session is not None)
        else:
            for event in events:
                self.stage.handle(event, self.session)
            self.stage.draw(screen, self.session)
        self.sign.draw(screen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--smoke', action='store_true', help='render one frame and exit')
    args = parser.parse_args()
    window = Window((500, 500), 'Battleship')
    game = Game(window)
    try:
        window.run(game.frame, smoke=args.smoke)
    finally:
        if game.session:
            game.session.close()


if __name__ == '__main__':
    main()
