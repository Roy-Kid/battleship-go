"""Pygame draws the current view and passes player actions to a session."""
import time

import pygame

from teaching.board_view import BoardView, GOLD, HIT, INK, MINT
from teaching.refactored.board import Board
from teaching.refactored.ship import LENGTHS, Ship
from teaching.window import Window

CELL = 36
LEFT, RIGHT, TOP = 60, 560, 145


class Game:
    def __init__(self, session, *, board_type=Board, ship_type=Ship):
        self.session = session
        self.board_type = board_type
        self.ship_type = ship_type
        self.window = Window((1000, 700), 'Battleship Lab — teaching edition')
        self.screen = self.window.screen
        self.font = self.window.font(18)
        self.small = self.window.font(14)
        self.title = self.window.font(28)
        self.grid = BoardView(self.window, CELL, labels=True, shade=True)
        self.placement = self.board_type()
        self.selected = 'Carrier'
        self.vertical = False
        self.round = 1
        self.notice = ''
        self.notice_until = 0
        self.buttons = {
            'random': pygame.Rect(60, 550, 165, 40),
            'clear': pygame.Rect(240, 550, 165, 40),
            'ready': pygame.Rect(560, 550, 180, 40),
            'rematch': pygame.Rect(560, 550, 250, 40),
        }

    def set_caption(self, caption):
        self.window.set_caption(caption)

    def run(self, *, smoke=False):
        def frame(events):
            self.session.tick()
            for event in events:
                if not self.session.fatal:
                    self.handle(event, self.session.state)
            self.draw(self.session.state)

        try:
            self.window.run(frame, smoke=smoke)
        finally:
            self.session.close()

    def sync_round(self, state):
        if state and self.round != state['round']:
            self.round = state['round']
            self.placement = self.board_type()
            self.selected = 'Carrier'
            self.vertical = False
            self.notice = ''

    def editable(self, state):
        return (state and state['phase'] == 'placement' and not state['me']['ready']
                and 'ready' not in self.session.pending and not self.session.fatal)

    def handle(self, event, state):
        self.sync_round(state)
        if event.type == pygame.KEYDOWN and self.editable(state):
            if event.key == pygame.K_r:
                self.vertical = not self.vertical
            if event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                self.selected = list(LENGTHS)[event.key - pygame.K_1]
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1 or not state:
            return
        if self.editable(state):
            self.place_at(event.pos)
        elif state['phase'] == 'battle' and state['my_turn']:
            target = self.grid.cell_at(event.pos, (RIGHT, TOP))
            if target is not None:
                self.session.attack(*target)
        elif state['phase'] == 'finished' and self.buttons['rematch'].collidepoint(event.pos):
            if not self.waiting_rematch(state):
                self.session.rematch()

    def place_at(self, position):
        if self.buttons['random'].collidepoint(position):
            self.placement = self.board_type.random_fleet()
        elif self.buttons['clear'].collidepoint(position):
            self.placement = self.board_type()
        elif self.buttons['ready'].collidepoint(position):
            if self.placement.complete:
                self.session.ready(self.placement.fleet_records())
            else:
                self.show_notice('Place all three ships first.')
        else:
            cell = self.grid.cell_at(position, (LEFT, TOP))
            if cell is not None:
                ship = self.ship_type(self.selected, *cell, self.vertical)
                if self.placement.place(ship):
                    placed = {placed_ship.name for placed_ship in self.placement.ships}
                    self.selected = next((name for name in LENGTHS if name not in placed), self.selected)
                else:
                    self.show_notice('Cannot place here. Try a cell inside the board with room.')

    def show_notice(self, message):
        self.notice = message
        self.notice_until = time.monotonic() + 3

    def draw(self, state):
        self.sync_round(state)
        self.screen.fill((9, 28, 42))
        self.text('BATTLESHIP / LAB', 60, 24, GOLD, self.title)
        self.text('YOUR FLEET', LEFT, 106)
        self.text('TARGET WATERS', RIGHT, 106)
        self.grid.draw((LEFT, TOP))
        self.grid.draw((RIGHT, TOP))
        ships = self.placement.ships
        if state and state['me']['ready']:
            ships = [self.ship_type.from_record(record) for record in state['fleet']]
        for ship in ships:
            self.grid.ship((LEFT, TOP), ship.x, ship.y, ship.length, ship.vertical)
        if state:
            self.grid.shots((LEFT, TOP), state['incoming'])
            self.grid.shots((RIGHT, TOP), state['shots'])
            self.draw_status(state)
        else:
            self.text('Connecting...', 60, 70, GOLD)
        if self.editable(state):
            self.draw_placement()
        if self.session.error:
            self.text(self.session.error[:100], 60, 655, (255, 155, 130), self.small)
        elif time.monotonic() < self.notice_until:
            self.text(self.notice, 60, 655, (255, 155, 130), self.small)
        self.text('ESC: exit', 850, 30, face=self.small)

    def draw_status(self, state):
        phase = state['phase']
        statuses = {
            'lobby': 'Waiting for another player...',
            'placement': 'Place ships, then press Ready.',
            'battle': 'YOUR TURN — fire on the right.' if state['my_turn'] else 'Enemy turn...',
            'finished': 'YOU WIN!' if state['won'] else 'Enemy wins. Try again!',
            'disconnected': 'Opponent left. Close and reconnect.',
        }
        status = statuses[phase]
        if phase == 'placement' and (state['me']['ready'] or 'ready' in self.session.pending):
            status = 'Fleet locked. Waiting for opponent...'
        self.text(status, 60, 70, GOLD)
        me = state['me']
        self.text(f"Score {me['score']}   Hits {me['hits']}/{me['shots']}   Accuracy {me['accuracy']}%",
                  60, 520, face=self.small)
        enemy = state['enemy']
        if enemy:
            self.text(f"Ships left: you {len(LENGTHS) - enemy['sunk']} / enemy {len(LENGTHS) - me['sunk']}"
                      f"   Wins {me['wins']} : {enemy['wins']}", RIGHT, 520, face=self.small)
        if phase == 'finished':
            self.draw_button('rematch', 'Waiting...' if self.waiting_rematch(state) else 'Play again')
            self.text(f"Rematch votes: {state['rematch_votes']}/2", RIGHT, 610, face=self.small)
        if not self.editable(state):
            for i, line in enumerate(state['log'][-3:]):
                self.text(line, 60, 565 + i * 24, face=self.small)

    def waiting_rematch(self, state):
        return state.get('voted_rematch', False) or 'rematch' in self.session.pending

    def draw_placement(self):
        cell = self.grid.cell_at(pygame.mouse.get_pos(), (LEFT, TOP))
        if cell is not None:
            ship = self.ship_type(self.selected, *cell, self.vertical)
            color = MINT if self.placement.can_place(ship) else HIT
            for target in ship.cells():
                self.grid.outline((LEFT, TOP), target, color)
        self.text(f'1 / 2 / 3: ship    R: rotate    Selected: {self.selected}', 60, 610, face=self.small)
        for key, label in [('random', 'Random fleet'), ('clear', 'Clear'), ('ready', 'Ready')]:
            self.draw_button(key, label)

    def draw_button(self, key, label):
        box = self.buttons[key]
        pygame.draw.rect(self.screen, (39, 85, 105), box, border_radius=6)
        self.text(label, box.x + 12, box.y + 10)

    def text(self, value, x, y, color=INK, face=None):
        font = face or self.font
        self.screen.blit(font.render(str(value), True, color), (x, y))
