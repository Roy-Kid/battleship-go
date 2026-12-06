"""The interactive game

Learning goal
Follow one click from the event handler to the session. On the next frame, identify the
state used to draw its result.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import argparse
import time

import pygame

# from … import … brings selected names into this file so they can be used directly.
from teaching.board_view import BoardView, GOLD, HIT, INK, MINT
from teaching.board import Board
from teaching.network import Connection
from teaching.session import LocalSession
from teaching.ship import FLEET
from teaching.window import Window

# The right side of = is evaluated first. The target on the left receives that value.
# A whole-number literal supplies an int, as used for cell counts and coordinates.
CELL = 36
# Comma-separated targets unpack values in order. Match each target to the value in the same
# position.
# A tuple keeps values in a fixed order. The comma groups the entries, for example a column
# and row.
LEFT, RIGHT, TOP = 60, 560, 145


# class defines a new type. Indentation groups its methods and attributes.
class Game:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self, session):
        # A dot looks up an attribute or method on the object to its left.
        self.session = session
        # Parentheses call the named function, method or class with the values inside them.
        # Quotes delimit text. Python treats the characters between them as a string value.
        self.window = Window((1000, 700), 'Battleship Lab — teaching edition')
        self.screen = self.window.screen
        self.font = self.window.font(18)
        self.small = self.window.font(14)
        self.title = self.window.font(28)
        # In a call, name=value directs a value to that specific parameter.
        # True and False are Boolean values, useful for flags such as ship orientation.
        self.grid = BoardView(self.window, CELL, labels=True, shade=True)
        self.placement = Board()
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        self.preview = FLEET['Carrier'](0, 0)
        self.round = 1
        self.notice = ''
        self.notice_until = 0
        # A dictionary pairs keys with values. The colon separates each key from its value.
        self.buttons = {
            'random': pygame.Rect(60, 550, 165, 40),
            'clear': pygame.Rect(240, 550, 165, 40),
            'ready': pygame.Rect(560, 550, 180, 40),
            'rematch': pygame.Rect(560, 550, 250, 40),
        }

    # A default after = supplies the parameter value when the caller omits it.
    # A bare * in the parameter list makes the following parameters keyword-only.
    def run(self, *, smoke=False):
        # This inner function can read names in its enclosing function even when called later
        # as a callback.
        def frame(events):
            self.session.tick()
            # for takes one item at a time from the iterable and runs the body for that item.
            for event in events:
                # if evaluates its condition and runs the indented block when the result is
                # true.
                # not reverses the truth value of the expression that follows.
                if not self.session.fatal:
                    self.handle(event, self.session.state)
            self.draw(self.session.state)

        # try encloses work that may raise. If an exception occurs, execution jumps to a
        # matching handler.
        try:
            # Passing the callable by name hands over behavior to run later. Adding () here
            # would call it immediately.
            self.window.run(frame, smoke=smoke)
        # finally runs during cleanup whether the protected work succeeded or raised an
        # exception.
        finally:
            self.session.close()

    def sync_round(self, state):
        # and evaluates the right operand only if the left one is truthy.
        # != is true when the two values differ.
        if state and self.round != state['round']:
            self.round = state['round']
            self.placement = Board()
            self.preview = FLEET['Carrier'](0, 0)
            self.notice = ''

    def editable(self, state):
        # return immediately ends this call and hands the result back to its caller. A bare
        # return hands back None.
        # == compares values and gives a Boolean result.
        # not in is true for a value absent from the collection.
        return (state and state['phase'] == 'placement' and not state['me']['ready']
                and 'ready' not in self.session.pending and not self.session.fatal)

    def handle(self, event, state):
        self.sync_round(state)
        if event.type == pygame.KEYDOWN and self.editable(state):
            if event.key == pygame.K_r:
                self.preview.rotate()
            # in tests membership in a collection. In a dictionary it checks the keys.
            if event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                # - subtracts the right operand from the left.
                ship_type = list(FLEET.values())[event.key - pygame.K_1]
                self.preview = ship_type(0, 0, self.preview.vertical)
        # or evaluates the right operand only if the left one is falsy.
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1 or not state:
            return
        if self.editable(state):
            self.place_at(event.pos)
        # elif tests the next condition only when the earlier branch did not match.
        elif state['phase'] == 'battle' and state['my_turn']:
            target = self.grid.cell_at(event.pos, (RIGHT, TOP))
            # is not checks that two references point to different objects.
            # None represents the absence of a value. It is distinct from zero or an empty
            # string.
            if target is not None:
                # * in a call unpacks an iterable into separate positional arguments, in
                # order.
                self.session.attack(*target)
        elif state['phase'] == 'finished' and self.buttons['rematch'].collidepoint(event.pos):
            if not self.waiting_rematch(state):
                self.session.rematch()

    def place_at(self, position):
        if self.buttons['random'].collidepoint(position):
            self.placement = Board.random_fleet()
        elif self.buttons['clear'].collidepoint(position):
            self.placement = Board()
        elif self.buttons['ready'].collidepoint(position):
            if self.placement.complete:
                self.session.ready(self.placement.ships)
            # else runs the alternative block when the previous conditions did not match.
            else:
                self.show_notice('Place all three ships first.')
        else:
            cell = self.grid.cell_at(position, (LEFT, TOP))
            if cell is not None:
                self.preview.move_to(*cell)
                if self.placement.place(self.preview):
                    # Read the comprehension from its for clauses to its output expression.
                    # Any if clause filters the items first.
                    placed = {placed_ship.name for placed_ship in self.placement.ships}
                    # iter creates an iterator and next consumes its next item. Its position
                    # persists between calls.
                    # A generator expression produces items on demand as its consumer asks
                    # for them.
                    next_type = next((ship_type for name, ship_type in FLEET.items()
                                      if name not in placed), None)
                    if next_type is not None:
                        self.preview = next_type(0, 0, self.preview.vertical)
                else:
                    self.show_notice('Cannot place here. Try a cell inside the board with room.')

    def show_notice(self, message):
        self.notice = message
        # + adds numbers or joins compatible sequences, depending on the operands.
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
            ships = state['fleet']
        for ship in ships:
            self.grid.ship((LEFT, TOP), ship.x, ship.y, ship.length, ship.vertical, width=ship.width)
        if state:
            self.grid.shots((LEFT, TOP), state['incoming'])
            self.grid.shots((RIGHT, TOP), state['shots'])
            self.draw_status(state)
        else:
            self.text('Connecting...', 60, 70, GOLD)
        if self.editable(state):
            self.draw_placement()
        if self.session.error:
            # A colon inside brackets selects a slice. Its stop position is excluded.
            self.text(self.session.error[:100], 60, 655, (255, 155, 130), self.small)
        # < and > compare ordered values. Adding = includes the endpoint.
        elif time.monotonic() < self.notice_until:
            self.text(self.notice, 60, 655, (255, 155, 130), self.small)
        self.text('ESC: exit', 850, 30, face=self.small)

    def draw_status(self, state):
        phase = state['phase']
        # A if condition else B is an expression: it evaluates just the chosen branch and
        # supplies that value.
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
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        self.text(f"Score {me['score']}   Hits {me['hits']}/{me['shots']}   Accuracy {me['accuracy']}%",
                  60, 520, face=self.small)
        enemy = state['enemy']
        if enemy:
            self.text(f"Ships left: you {len(FLEET) - enemy['sunk']} / enemy {len(FLEET) - me['sunk']}"
                      f"   Wins {me['wins']} : {enemy['wins']}", RIGHT, 520, face=self.small)
        if phase == 'finished':
            self.draw_button('rematch', 'Waiting...' if self.waiting_rematch(state) else 'Play again')
            self.text(f"Rematch votes: {state['rematch_votes']}/2", RIGHT, 610, face=self.small)
        if not self.editable(state):
            # enumerate pairs each item with its index, starting at zero by default.
            # A minus sign before a single value reverses its sign.
            for i, line in enumerate(state['log'][-3:]):
                # * between operands multiplies numbers or repeats a sequence.
                self.text(line, 60, 565 + i * 24, face=self.small)

    def waiting_rematch(self, state):
        return state.get('voted_rematch', False) or 'rematch' in self.session.pending

    def draw_placement(self):
        cell = self.grid.cell_at(pygame.mouse.get_pos(), (LEFT, TOP))
        if cell is not None:
            ship = FLEET[self.preview.name](*cell, self.preview.vertical)
            color = MINT if self.placement.can_place(ship) else HIT
            for target in ship.cells():
                self.grid.outline((LEFT, TOP), target, color)
        self.text(f'1 / 2 / 3: ship    R: rotate    Selected: {self.preview.name}', 60, 610, face=self.small)
        # Square brackets build a list. A list remembers insertion order and can be changed.
        for key, label in [('random', 'Random fleet'), ('clear', 'Clear'), ('ready', 'Ready')]:
            self.draw_button(key, label)

    def draw_button(self, key, label):
        box = self.buttons[key]
        pygame.draw.rect(self.screen, (39, 85, 105), box, border_radius=6)
        self.text(label, box.x + 12, box.y + 10)

    def text(self, value, x, y, color=INK, face=None):
        font = face or self.font
        self.screen.blit(font.render(str(value), True, color), (x, y))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--connect', metavar='HOST')
    parser.add_argument('--port', type=int, default=65432)
    parser.add_argument('--name', default='Captain')
    parser.add_argument('--smoke', action='store_true', help='render one frame and exit')
    args = parser.parse_args()
    try:
        session = (Connection(args.connect, args.port, args.name)
                   if args.connect else LocalSession(args.name))
    # except handles the listed exception types. An as name, when present, refers to the
    # caught exception.
    except ValueError as error:
        parser.error(str(error))
    game = Game(session)
    game.run(smoke=args.smoke)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
