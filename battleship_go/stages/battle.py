"""Render the server's shot history and submit target cells."""
import pygame

from battleship_go.gui.label import Label
from battleship_go.sprites.animations.explosion import Explosion
from battleship_go.sprites.animations.fire import Fire


class Battle:
    def __init__(self, maps, sprites):
        self.maps = maps
        self.sprites = sprites
        self.status = Label(85, 430, '')
        self.animations = {}

    def handle(self, event, session):
        if self.maps.handle(event) or self.maps.ally_map_selected or not session.state['my_turn']:
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            cell = self.maps.grid.cell_at(event.pos)
            if cell is not None:
                session.attack(*cell)

    def draw(self, screen, session):
        self.maps.draw(screen)
        self.maps.grid.draw_selected_tile(screen)
        state = session.state
        ally = self.maps.ally_map_selected
        shots = state['incoming'] if ally else state['shots']
        if ally:
            for ship in state['fleet']:
                self.sprites.draw(screen, ship)
            hovered = self.maps.grid.cell_at(pygame.mouse.get_pos())
            for ship in state['fleet']:
                if hovered in ship.cells():
                    hits = sum(shot['ship'] == ship.name for shot in shots)
                    remaining = len(ship.cells()) - hits
                    self.status.change_text(f'{ship.name}: {remaining}/{len(ship.cells())}')
                    self.status.draw(screen)
                    break
        for shot in shots:
            x, y = self.maps.grid.position((shot['x'], shot['y']))
            center = (x + 8, y + 8)
            if shot['kind'] == 'miss':
                pygame.draw.circle(screen, 'lightblue', center, 3)
                continue
            pygame.draw.circle(screen, '#a02a25', center, 5)
            key = (ally, shot['x'], shot['y'])
            if key not in self.animations:
                flame = Fire(0, 0)
                flame.center_animation_from_position(center)
                blast = Explosion(0, 0, stop_after_finish=True)
                blast.center_animation_from_position(center)
                self.animations[key] = (blast, flame)
            blast, flame = self.animations[key]
            if blast.animation_finished():
                flame.draw(screen)
            else:
                blast.draw(screen)
        self.status.change_text(session.error or (
            'My turn!' if state['my_turn'] else 'Waiting for enemy turn…'
        ))
        self.status.move_label((0, 20))
        self.status.draw(screen)
