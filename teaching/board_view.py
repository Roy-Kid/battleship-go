"""The labs and final game share board coordinates, sprites and shot markers."""

import pygame

from teaching.refactored.board import SIZE

INK, GOLD = (229, 242, 239), (250, 195, 88)
HIT, MISS, MINT = (244, 104, 88), (175, 208, 219), (100, 224, 164)


class BoardView:
    def __init__(self, window, cell, *, labels=False, shade=False):
        self.screen = window.screen
        self.cell = cell
        self.span = SIZE * cell
        self.font = window.font(14)
        self.sprite = window.image('ship.png')
        self.water = pygame.transform.scale(window.image('sea.png'), (self.span, self.span))
        self.labels = labels
        if shade:
            tint = pygame.Surface((self.span, self.span), pygame.SRCALPHA)
            tint.fill((4, 24, 38, 135))
            self.water.blit(tint, (0, 0))

    def cell_at(self, position, origin):
        x, y = position
        left, top = origin
        col, row = (x - left) // self.cell, (y - top) // self.cell
        if 0 <= col < SIZE and 0 <= row < SIZE:
            return col, row
        return None

    def draw(self, origin):
        left, top = origin
        self.screen.blit(self.water, origin)
        for i in range(SIZE):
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

    def ship(self, origin, x, y, length, vertical):
        margin = self.cell // 8
        size = (self.cell - margin * 2, self.cell * length - margin * 2)
        image = pygame.transform.scale(self.sprite, size)
        if not vertical:
            image = pygame.transform.rotate(image, 90)
        left, top = origin
        self.screen.blit(image, (left + x * self.cell + margin, top + y * self.cell + margin))

    def shots(self, origin, report):
        left, top = origin
        for key, shot in report.items():
            x, y = map(int, key.split(','))
            cx = left + x * self.cell + self.cell // 2
            cy = top + y * self.cell + self.cell // 2
            kind = shot['kind']
            if kind == 'miss':
                pygame.draw.circle(self.screen, MISS, (cx, cy), 4)
            else:
                color = GOLD if kind == 'sunk' else HIT
                pygame.draw.circle(self.screen, color, (cx, cy), 9)
                pygame.draw.line(self.screen, INK, (cx - 4, cy - 4), (cx + 4, cy + 4), 2)
                pygame.draw.line(self.screen, INK, (cx - 4, cy + 4), (cx + 4, cy - 4), 2)
