"""Lesson 1 · Draw a sea scene and change where the ship starts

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
    # Teacher supplied. The shared window handles events and refreshes the scene.
    # Quotes delimit text. Python treats the characters between them as a string value.
    # In a call, name=value directs a value to that specific parameter.
    window = Window((800, 600), '01 Scene | Change position and drawing order', fps=10)
    # A dot looks up an attribute or method on the object to its left.
    screen = window.screen

    # [Focus 1] Loading gets the asset. blit draws it.
    sea = window.image('sea.png')
    sea = pygame.transform.scale(sea, (800, 600))
    ship = window.image('ship.png')

    # [Focus 2] The coordinates give the ship's top-left corner.
    model = ShipSprite(x=200, y=180)
    background = (15, 60, 85)

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def draw(_events):
        model.move(1, 0)  # Move one pixel to the right on each frame.
        # [Focus 3] Swap the two blit lines and see which image covers the other.
        screen.fill(background)
        screen.blit(sea, (0, 0))
        screen.blit(ship, (model.x, model.y))

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    window.run(draw)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
