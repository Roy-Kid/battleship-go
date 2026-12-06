"""Lesson 1 · Compare the original ship on the left with a transformed ship on the right

Learning goal
An object remembers its position, size and heading between frames.

Predict before running
Start with two ships facing the same way. Turn only one. Which angle should change?

Notation used below
- The right side of = is evaluated first. The target on the left receives that value.
- Parentheses call the named function, method or class with the values inside them.
- A tuple keeps values in a fixed order. The comma groups the entries, for example a
  column and row.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import pygame

# from … import … brings selected names into this file so they can be used directly.
from teaching.lessons.day01.solution import ShipSprite
from teaching.window import Window


# def names a block of instructions. Its body runs when called. The colon and indentation
# mark the body.
def main():
    # A whole-number literal supplies an int, as used for cell counts and coordinates.
    # Quotes delimit text. Python treats the characters between them as a string value.
    window = Window((800, 600), '02 Image transforms | Original on left, result on right')
    # A dot looks up an attribute or method on the object to its left.
    screen = window.screen
    original = window.image('ship.png')

    # [Focus 1] Keep angle=0 and change width/height. Try 100×100.
    # In a call, name=value directs a value to that specific parameter.
    model = ShipSprite(x=600, y=300, width=60, height=300)
    # [Focus 2] Positive angles turn anticlockwise. Try 0, 90, 180, 45 and -90.
    model.angle = 0

    # [Focus 3] Scale the original, then rotate the scaled image.
    scaled = pygame.transform.scale(original, (model.width, model.height))
    picture = pygame.transform.rotate(scaled, model.angle)

    # Teacher supplied. Keep the centers fixed for easy comparison.
    original_rect = original.get_rect(center=(200, 300))
    picture_rect = picture.get_rect(center=(model.x, model.y))

    # This inner function can read names in its enclosing function even when called later as
    # a callback.
    def draw(_events):
        screen.fill((15, 60, 85))
        screen.blit(original, original_rect)
        screen.blit(picture, picture_rect)

    # Passing the callable by name hands over behavior to run later. Adding () here would
    # call it immediately.
    window.run(draw)


# if checks a condition and == compares values. Here the block runs when Python starts
# this module as '__main__', including with -m.
if __name__ == '__main__':
    main()
