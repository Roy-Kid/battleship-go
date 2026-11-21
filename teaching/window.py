"""Shared Pygame window, assets and frame loop."""
from pathlib import Path
import sys

import pygame

ASSETS = Path(__file__).resolve().parent / 'assets'


class Window:
    def __init__(self, size, title, *, fps=30):
        pygame.init()
        self.screen = pygame.display.set_mode(size)
        self.set_caption(title)
        self.clock = pygame.time.Clock()
        self.fps = fps

    def set_caption(self, title):
        pygame.display.set_caption(title)

    @staticmethod
    def image(filename):
        return pygame.image.load(str(ASSETS / filename)).convert_alpha()

    @staticmethod
    def font(size):
        if not pygame.font.get_init():
            pygame.font.init()
        return pygame.font.Font(str(ASSETS / 'font.ttf'), size)

    def run(self, frame, *, smoke=None, escape=True):
        if smoke is None:
            smoke = '--smoke' in sys.argv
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
