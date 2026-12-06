"""Lesson 1 · Arrows move, R rotates, +/- scales and Space resets

Learning goal
An object remembers its position, size and heading between frames.

Predict before running
Start with two ships facing the same way. Turn only one. Which angle should change?

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- Parentheses call the named function, method or class with the values inside them.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
- A whole-number literal supplies an int, as used for cell counts and coordinates.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import pygame

# from … import … brings selected names into this file so they can be used directly.
from teaching.lessons.day01.solution import ShipSprite
from teaching.window import Window


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # Quotes delimit text. Python treats the characters between them as a string value.
    # In a call, name=value directs a value to that specific parameter.
    window = Window((800, 600), '03 Combined controls | Arrows · R · +/- · Space', fps=60)
    # A dot looks up an attribute or method on the object to its left.
    screen = window.screen
    original = window.image('ship.png')
    sea = pygame.transform.scale(window.image('sea.png'), (800, 600))

    # [Combine A] Position, angle and scale are values remembered between frames.
    # The position gives the image's center, so rotation keeps the center fixed.
    model = ShipSprite(x=400, y=300)
    # A decimal-point literal represents a floating-point number.
    scale = 2.0

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def frame(events):
        # nonlocal makes assignment update the binding in the enclosing function.
        nonlocal model, scale

        # [Combine B] Run once per key press.
        # for takes one item at a time from the iterable and runs the body for that item.
        for event in events:
            # if evaluates its condition and runs the indented block when the result is true.
            # == compares values and gives a Boolean result.
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    model.rotate()
                # in tests membership in a collection. In a dictionary it checks the keys.
                if event.key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
                    # + adds numbers or joins compatible sequences, depending on the
                    # operands.
                    scale = min(4.0, scale + 0.25)
                if event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    # - subtracts the right operand from the left.
                    scale = max(0.5, scale - 0.25)
                if event.key == pygame.K_SPACE:
                    model = ShipSprite(x=400, y=300)
                    scale = 2.0

        # [Combine C, optional] Move while each arrow key is held.
        keys = pygame.key.get_pressed()
        # value[key] reads or updates one entry. A sequence uses an index starting at zero; a
        # dictionary uses a key.
        if keys[pygame.K_LEFT]:
            # A minus sign before a single value reverses its sign.
            model.move(-4, 0)
        if keys[pygame.K_RIGHT]:
            model.move(4, 0)
        if keys[pygame.K_UP]:
            model.move(0, -4)
        if keys[pygame.K_DOWN]:
            model.move(0, 4)

        # [Combine D] Transform the original using the updated values.
        # * between operands multiplies numbers or repeats a sequence.
        width = max(1, int(original.get_width() * scale))
        height = max(1, int(original.get_height() * scale))
        scaled = pygame.transform.scale(original, (width, height))
        picture = pygame.transform.rotate(scaled, model.angle)
        rect = picture.get_rect(center=(model.x, model.y))

        # [Combine E] Draw the sea first, then the ship.
        screen.blit(sea, (0, 0))
        screen.blit(picture, rect)

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    window.run(frame)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
