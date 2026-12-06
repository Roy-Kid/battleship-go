"""Drawing classroom experiments

Learning goal
Follow one mouse click from window pixels to a board cell. Find the callback that
receives its column and row.

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- A dot looks up an attribute or method on the object to its left.
- Parentheses call the named function, method or class with the values inside them.
- Quotes delimit text. Python treats the characters between them as a string value.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import pygame

# from … import … brings selected names into this file so they can be used directly.
from teaching.board_view import BoardView, GOLD, INK, MINT
from teaching.window import Window

# Comma-separated targets unpack values in order. Match each target to the value in the same
# position.
# A whole-number literal supplies an int, as used for cell counts and coordinates.
LEFT, TOP, CELL = 60, 110, 40


# class defines a new type. Indentation groups its methods and attributes.
class Lab:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    # A default after = supplies the parameter value when the caller omits it.
    # A bare * in the parameter list makes the following parameters keyword-only.
    def __init__(self, title, controls, *, fps=30):
        # An f-string evaluates the expressions in braces and inserts their values into the
        # text.
        # In a call, name=value directs a value to that specific parameter.
        self.window = Window((1000, 650), f'Battleship Lab | {title}', fps=fps)
        self.screen = self.window.screen
        self.grid = BoardView(self.window, CELL)
        self.font = self.window.font(17)
        self.title = self.window.font(25)
        self.heading = title
        self.controls = controls

    # None represents the absence of a value. It is distinct from zero or an empty string.
    # True and False are Boolean values, useful for flags such as ship orientation.
    def run(self, draw, *, click=None, key=None, smoke=False):
        # This inner function can read names in its enclosing function even when called later
        # as a callback.
        def frame(events):
            # for takes one item at a time from the iterable and runs the body for that item.
            for event in events:
                # if evaluates its condition and runs the indented block when the result is
                # true.
                # and evaluates the right operand only if the left one is truthy.
                # == compares values and gives a Boolean result.
                if event.type == pygame.KEYDOWN and key:
                    key(pygame.key.name(event.key))
                # elif tests the next condition only when the earlier branch did not match.
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and click:
                    cell = self.grid.cell_at(event.pos, (LEFT, TOP))
                    # is not checks that two references point to different objects.
                    if cell is not None:
                        # * in a call unpacks an iterable into separate positional arguments,
                        # in order.
                        click(*cell)
            self.screen.fill((9, 28, 42))
            self.text(self.heading, LEFT, 30, GOLD, self.title)
            self.text(self.controls, LEFT, 598)
            self.grid.draw((LEFT, TOP))
            draw(self)

        # Passing the callable by name hands over behavior to run later. Adding () here would
        # call it immediately.
        self.window.run(frame, smoke=smoke)

    def text(self, line, x, y, color=INK, font=None):
        # or evaluates the right operand only if the left one is falsy.
        self.screen.blit((font or self.font).render(str(line), True, color), (x, y))

    # A starred parameter collects extra positional arguments into a tuple.
    def panel(self, *lines):
        # enumerate pairs each item with its index, starting at zero by default.
        for i, line in enumerate(lines):
            # + adds numbers or joins compatible sequences, depending on the operands.
            # * between operands multiplies numbers or repeats a sequence.
            # A if condition else B is an expression: it evaluates just the chosen branch and
            # supplies that value.
            self.text(line, 510, 116 + i * 34, GOLD if i == 0 else INK)

    def outline(self, x, y, color=GOLD):
        self.grid.outline((LEFT, TOP), (x, y), color)

    def ship(self, ship, *, selected=False):
        self.grid.ship((LEFT, TOP), ship.x, ship.y, ship.length, ship.vertical, width=ship.width)
        for x, y in ship.cells():
            self.outline(x, y, GOLD if selected else MINT)

    def shots(self, report):
        self.grid.shots((LEFT, TOP), report)
