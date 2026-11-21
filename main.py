from teaching.window import Window

# Import stages
from stages.intro import Intro
from stages.battle import Battle
from stages.ship_location import ShipLocation
from stages.podium import Podium


FPS = 30
WIDTH, HEIGHT = 500, 500


class GameState:
    """
      This class manages game states in a way to modularize
      stages and keep codebase organized.
      Resource: https://www.youtube.com/watch?v=j9yMFG3D7fg
    """

    def __init__(self, screen) -> None:
        self.screen = screen
        self.client = None
        self.state = 'intro'
        self.intro_stage = Intro()
        self.ship_location_stage: ShipLocation = None
        self.battle_stage: Battle = None
        self.podium_stage: Podium = Podium()

    def intro(self, events) -> None:
        """ Intro stage state handler. """

        try:
            states = self.intro_stage.process_events(events)
            self.intro_stage.draw(self.screen)

            if states['players_connected']:
                self.state = 'ship_location'
                self.client = states['client']

                self.ship_location_stage = ShipLocation()
                self.ship_location_stage.load_client(self.client)

                self.intro_stage = None

        except ConnectionRefusedError: 
            print("Could not connect to server.")
            if self.intro_stage: 
                self.intro_stage.status_message = "Connection failed. Please check server."

    def ship_location(self, events) -> None:
        """ Ship location stage state handler. """

        states = self.ship_location_stage.process_events(events)
        self.ship_location_stage.draw(self.screen)

        if states['ship_locked']:
            self.state = 'battle'
            map_widget, ships, ships_rect = self.ship_location_stage.get_maps_and_ships()

            self.battle_stage = Battle()
            self.battle_stage.load_client(self.client)
            self.battle_stage.load_maps_and_ships(
                map_widget, ships, ships_rect)

            self.ship_location_stage = None

    def battle(self, events) -> None:
        """ Battle stage state handler. """

        states = self.battle_stage.process_events(events)
        self.battle_stage.draw(self.screen)

        if states['game_finished']:
            self.state = 'podium'

            self.podium_stage = Podium()
            self.podium_stage.load_client(self.client)
            self.podium_stage.load_winner_name(states['winner_name'])

            self.battle_stage = None

    def podium(self) -> None:
        """ Podium stage state handler. """

        states = self.podium_stage.process_events()
        self.podium_stage.draw(self.screen)

        if states['reset_game']:
            self.state = 'ship_location'

            self.ship_location_stage = ShipLocation()
            self.ship_location_stage.load_client(self.client)

            self.podium_stage = None

    def current_client(self):
        if self.intro_stage is not None:
            return self.intro_stage.states['client']
        return self.client

    def close(self):
        client = self.current_client()
        if client and not client.is_disconnected:
            client.disconnect()

    def state_manager(self, events):
        """Draw one frame of the current stage."""
        client = self.current_client()
        if client and client.is_disconnected:
            return False

        if self.state == 'intro':
            self.intro(events)
        elif self.state == 'ship_location':
            self.ship_location(events)
        elif self.state == 'battle':
            self.battle(events)
        elif self.state == 'podium':
            self.podium()


def main() -> None:
    window = Window((WIDTH, HEIGHT), 'Battleship', fps=FPS)
    game = GameState(window.screen)
    try:
        window.run(game.state_manager, escape=False)
    finally:
        game.close()


if __name__ == '__main__':
    main()
