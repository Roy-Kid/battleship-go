from battleship_go.gui.grid import Grid
from battleship_go.gui.card import Card
from battleship_go.gui.button import Button


class MapWidget:
    """
      This class represent a map widget where maps
      are going to be placed.
    """

    def __init__(self, pos_x: float, pos_y: float) -> None:
        # Define attributes
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.width = 350
        self.height = 380
        self.btn_width = 90
        self.btn_height = 30

        # Define card
        self.card = Card(
            pos_x=self.pos_x,
            pos_y=self.pos_y,
            width=self.width,
            height=self.height
        )

        # Define button tab colors
        self.ally_map_selected = True
        self.selected_tab_color = '#72788D'
        self.unselected_tab_color = '#AEC301'

        # Define button tabs
        self.ally_tab_btn = Button(
            text="Your map",
            pos_x=self.pos_x,
            pos_y=self.pos_y,
            width=self.btn_width,
            height=self.btn_height,
            btn_color=self.selected_tab_color,
            btn_hover_color=self.selected_tab_color,
            elevation=0,
            border_radius=0
        )
        self.enemy_tab_btn = Button(
            text="Enemy map",
            pos_x=self.pos_x + self.btn_width,
            pos_y=self.pos_y,
            width=self.btn_width,
            height=self.btn_height,
            btn_color=self.unselected_tab_color,
            btn_hover_color=self.unselected_tab_color,
            elevation=0,
            border_radius=0
        )

        self.grid = Grid(self.pos_x + 15, self.pos_y + 43)

    def draw(self, screen):
        self.card.draw(screen)
        self.ally_tab_btn.draw(screen)
        self.enemy_tab_btn.draw(screen)
        self.grid.draw(screen)

    def handle(self, event):
        if self.ally_tab_btn.clicked(event):
            self.ally_map_selected = True
        elif self.enemy_tab_btn.clicked(event):
            self.ally_map_selected = False
        else:
            return False
        self.ally_tab_btn.change_top_colors(
            self.selected_tab_color if self.ally_map_selected else self.unselected_tab_color
        )
        self.enemy_tab_btn.change_top_colors(
            self.unselected_tab_color if self.ally_map_selected else self.selected_tab_color
        )
        return True
