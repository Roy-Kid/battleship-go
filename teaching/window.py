from pathlib import Path

import pygame

from teaching.runtime.window import Window as PygameWindow

ASSETS = Path(__file__).resolve().parent / 'assets'


class Window(PygameWindow):
    assets = ASSETS

    @classmethod
    def font(cls, size):
        if not pygame.font.get_init():
            pygame.font.init()
        face = pygame.font.match_font('pingfangsc,stheitilight,microsoftyahei,notosanscjksc,wenquanyizenhei')
        return pygame.font.Font(face, size) if face else super().font(size)
