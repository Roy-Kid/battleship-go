"""Shared Pygame window, assets and frame loop."""

import pygame

class Window:
    """Subclasses select the asset directory for their game."""

    def __init__(self, size, title, *, fps=30):
        pygame.init()
        self.screen = pygame.display.set_mode(size)
        pygame.display.set_caption(title)
        self.clock = pygame.time.Clock()
        self.fps = fps

    @classmethod
    def image(cls, filename):
        return pygame.image.load(str(cls.assets / filename)).convert_alpha()

    @classmethod
    def font(cls, size):
        if not pygame.font.get_init():
            pygame.font.init()
        return pygame.font.Font(str(cls.assets / 'font.ttf'), size)

    def run(self, frame, *, smoke=False, escape=True):
        try:
            while True:
                self.clock.tick(self.fps)
                events = pygame.event.get()
                if any(event.type == pygame.QUIT or (
                    escape and event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
                ) for event in events):
                    break
                if frame(events) is False:
                    break
                pygame.display.flip()
                if smoke:
                    break
        finally:
            pygame.quit()
