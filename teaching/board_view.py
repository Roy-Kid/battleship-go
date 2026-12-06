"""Rendering a board

Learning goal
Trace a cell into screen pixels, then follow a mouse click in the opposite direction.

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- True and False are Boolean values, useful for flags such as ship orientation.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import pygame

# from … import … brings selected names into this file so they can be used directly.
from teaching.board import SIZE

# Comma-separated targets unpack values in order. Match each target to the value in the same
# position.
# A whole-number literal supplies an int, as used for cell counts and coordinates.
INK, GOLD = (229, 242, 239), (250, 195, 88)
HIT, MISS, MINT = (244, 104, 88), (175, 208, 219), (100, 224, 164)


# class defines a new type. Indentation groups its methods and attributes.
class BoardView:
    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    # A default after = supplies the parameter value when the caller omits it.
    # A bare * in the parameter list makes the following parameters keyword-only.
    def __init__(self, window, cell, *, labels=False, shade=False):
        # A dot looks up an attribute or method on the object to its left.
        self.screen = window.screen
        self.cell = cell
        # * between operands multiplies numbers or repeats a sequence.
        self.span = SIZE * cell
        # Parentheses call the named function, method or class with the values inside them.
        self.font = window.font(14)
        # Quotes delimit text. Python treats the characters between them as a string value.
        self.sprite = window.image('ship.png')
        self.water = pygame.transform.scale(window.image('sea.png'), (self.span, self.span))
        self.labels = labels
        # if evaluates its condition and runs the indented block when the result is true.
        if shade:
            tint = pygame.Surface((self.span, self.span), pygame.SRCALPHA)
            tint.fill((4, 24, 38, 135))
            self.water.blit(tint, (0, 0))

    def cell_at(self, position, origin):
        x, y = position
        left, top = origin
        # - subtracts the right operand from the left.
        # // uses floor division, rounding the quotient down.
        col, row = (x - left) // self.cell, (y - top) // self.cell
        # and evaluates the right operand only if the left one is truthy.
        # Chained comparisons require each neighboring comparison to be true.
        # < and > compare ordered values. Adding = includes the endpoint.
        if 0 <= col < SIZE and 0 <= row < SIZE:
            # return immediately ends this call and hands the result back to its caller. A
            # bare return hands back None.
            return col, row
        # None represents the absence of a value. It is distinct from zero or an empty
        # string.
        return None

    def draw(self, origin):
        left, top = origin
        self.screen.blit(self.water, origin)
        # for takes one item at a time from the iterable and runs the body for that item.
        # range produces successive integers and excludes the stop value. range(3) visits 0,
        # 1, 2.
        for i in range(SIZE):
            # A if condition else B is an expression: it evaluates just the chosen branch and
            # supplies that value.
            # + adds numbers or joins compatible sequences, depending on the operands.
            col, row = (chr(65 + i), str(i + 1)) if self.labels else (str(i), str(i))
            step = i * self.cell
            self.screen.blit(self.font.render(col, True, INK), (left + step + self.cell // 3, top - 25))
            self.screen.blit(self.font.render(row, True, INK), (left - 27, top + step + 10))
        line = (71, 113, 129) if self.labels else (125, 170, 190)
        for i in range(SIZE + 1):
            step = i * self.cell
            pygame.draw.line(self.screen, line,
                             (left + step, top), (left + step, top + self.span))
            pygame.draw.line(self.screen, line,
                             (left, top + step), (left + self.span, top + step))

    def outline(self, origin, cell, color=GOLD, *, inset=2, width=3):
        col, row = cell
        if 0 <= col < SIZE and 0 <= row < SIZE:
            left, top = origin
            size = self.cell - 2 * inset
            pygame.draw.rect(self.screen, color,
                             (left + col * self.cell + inset, top + row * self.cell + inset, size, size),
                             width)

    def ship(self, origin, x, y, length, vertical, *, width=1):
        margin = self.cell // 8
        size = (self.cell * width - margin * 2, self.cell * length - margin * 2)
        image = pygame.transform.scale(self.sprite, size)
        # not reverses the truth value of the expression that follows.
        if not vertical:
            image = pygame.transform.rotate(image, 90)
        left, top = origin
        self.screen.blit(image, (left + x * self.cell + margin, top + y * self.cell + margin))

    def shots(self, origin, report):
        left, top = origin
        for x, y, shot in report:
            cx = left + x * self.cell + self.cell // 2
            cy = top + y * self.cell + self.cell // 2
            # value[key] reads or updates one entry. A sequence uses an index starting at
            # zero; a dictionary uses a key.
            kind = shot['kind']
            # == compares values and gives a Boolean result.
            if kind == 'miss':
                pygame.draw.circle(self.screen, MISS, (cx, cy), 4)
            # else runs the alternative block when the previous conditions did not match.
            else:
                color = GOLD if kind == 'sunk' else HIT
                pygame.draw.circle(self.screen, color, (cx, cy), 9)
                pygame.draw.line(self.screen, INK, (cx - 4, cy - 4), (cx + 4, cy + 4), 2)
                pygame.draw.line(self.screen, INK, (cx - 4, cy + 4), (cx + 4, cy - 4), 2)
