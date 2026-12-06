"""Lesson 1 · Render and control one ship in the Pygame window

Learning goal
An object remembers its position, size and heading between frames.

Predict before running
Start with two ships facing the same way. Turn only one. Which angle should change?

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import pygame

# from … import … brings selected names into this file so they can be used directly.
from teaching.window import Window


# class defines a new type. Indentation groups its methods and attributes.
class ShipScene:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    def __init__(self, ship_type):
        # The right side of = is evaluated first. The target on the left receives that value.
        # A dot looks up an attribute or method on the object to its left.
        self.ship_type = ship_type
        # Parentheses call the named function, method or class with the values inside them.
        self.ship = ship_type()
        # A whole-number literal supplies an int, as used for cell counts and coordinates.
        # Quotes delimit text. Python treats the characters between them as a string value.
        self.window = Window((640, 500), 'Day 1 · Ship controls')
        self.sea = pygame.transform.scale(self.window.image('sea.png'), self.window.screen.get_size())
        self.sprite = self.window.image('ship.png')
        self.font = self.window.font(16)
        self.notice = 'Arrow keys: move  |  R: rotate  |  Space: reset'

    def key_down(self, key):
        # if evaluates its condition and runs the indented block when the result is true.
        # == compares values and gives a Boolean result.
        if key == pygame.K_SPACE:
            self.ship = self.ship_type()
        # elif tests the next condition only when the earlier branch did not match.
        elif key == pygame.K_r:
            # try encloses work that may raise. If an exception occurs, execution jumps to a
            # matching handler.
            try:
                self.ship.rotate()
            # except handles the listed exception types. An as name, when present, refers to
            # the caught exception.
            except NotImplementedError as task:
                self.notice = str(task)
        # in tests membership in a collection. In a dictionary it checks the keys.
        elif key in (pygame.K_LEFT, pygame.K_RIGHT):
            # A if condition else B is an expression: it evaluates just the chosen branch and
            # supplies that value.
            # A minus sign before a single value reverses its sign.
            self.ship.move(10 if key == pygame.K_RIGHT else -10, 0)
        elif key in (pygame.K_UP, pygame.K_DOWN):
            self.ship.move(0, 10 if key == pygame.K_DOWN else -10)

    def frame(self, events):
        # for takes one item at a time from the iterable and runs the body for that item.
        for event in events:
            if event.type == pygame.KEYDOWN:
                self.key_down(event.key)
        ship = self.ship
        screen = self.window.screen
        screen.blit(self.sea, (0, 0))
        scaled = pygame.transform.scale(self.sprite, (ship.width, ship.height))
        rotated = pygame.transform.rotate(scaled, ship.angle)
        # In a call, name=value directs a value to that specific parameter.
        screen.blit(rotated, rotated.get_rect(center=(ship.x, ship.y)))
        # True and False are Boolean values, useful for flags such as ship orientation.
        screen.blit(self.font.render(self.notice, True, 'white'), (20, 20))
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        state = f'x = {ship.x}, y = {ship.y}, angle = {ship.angle}'
        screen.blit(self.font.render(state, True, 'white'), (20, 45))


def show(ship_type, args):
    scene = ShipScene(ship_type)
    scene.window.run(scene.frame, smoke=args.smoke)
