"""Window and assets

Learning goal
Follow a scene from window setup to drawing. Check where the font or image path comes
from.

Notation used below
- def names a block of instructions. Its body runs when called. The colon and
  indentation mark the body.
- A whole-number literal supplies an int, as used for cell counts and coordinates.
"""

# import loads a module. Use its name before a dot to reach the tools it supplies.
import pygame

# class defines a new type. Indentation groups its methods and attributes.
class Window:
    """Subclasses select the asset directory for their game."""

    # self refers to the instance receiving this call. Attributes reached through self belong
    # to that instance.
    # Python calls __init__ when constructing an instance. Its parameters supply the initial
    # state.
    # A default after = supplies the parameter value when the caller omits it.
    # A bare * in the parameter list makes the following parameters keyword-only.
    def __init__(self, size, title, *, fps=30):
        # Parentheses call the named function, method or class with the values inside them.
        # A dot looks up an attribute or method on the object to its left.
        pygame.init()
        # The right side of = is evaluated first. The target on the left receives that value.
        self.screen = pygame.display.set_mode(size)
        pygame.display.set_caption(title)
        self.clock = pygame.time.Clock()
        self.fps = fps

    # @classmethod binds the class to cls. Calling cls(...) constructs an instance of the
    # class that received the call.
    @classmethod
    def image(cls, filename):
        # return immediately ends this call and hands the result back to its caller. A bare
        # return hands back None.
        # / divides and produces a floating-point result.
        return pygame.image.load(str(cls.assets / filename)).convert_alpha()

    @classmethod
    def font(cls, size):
        # if evaluates its condition and runs the indented block when the result is true.
        # not reverses the truth value of the expression that follows.
        if not pygame.font.get_init():
            pygame.font.init()
        # Quotes delimit text. Python treats the characters between them as a string value.
        return pygame.font.Font(str(cls.assets / 'font.ttf'), size)

    # True and False are Boolean values, useful for flags such as ship orientation.
    def run(self, frame, *, smoke=False, escape=True):
        # try encloses work that may raise. If an exception occurs, execution jumps to a
        # matching handler.
        try:
            # while checks its condition before each iteration and repeats while it remains
            # true.
            while True:
                self.clock.tick(self.fps)
                events = pygame.event.get()
                # any stops as soon as one item is truthy. With no matches its result is
                # False.
                # A generator expression produces items on demand as its consumer asks for
                # them.
                # or evaluates the right operand only if the left one is falsy.
                # == compares values and gives a Boolean result.
                # and evaluates the right operand only if the left one is truthy.
                if any(event.type == pygame.QUIT or (
                    escape and event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
                ) for event in events):
                    # break leaves the nearest enclosing loop immediately.
                    break
                # is checks whether the two references point to the very same object.
                if frame(events) is False:
                    break
                pygame.display.flip()
                if smoke:
                    break
        # finally runs during cleanup whether the protected work succeeded or raised an
        # exception.
        finally:
            pygame.quit()
