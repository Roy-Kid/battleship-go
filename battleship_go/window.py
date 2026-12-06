from pathlib import Path

from battleship_runtime.window import Window as PygameWindow

ASSETS = Path(__file__).resolve().parent / 'assets'


class Window(PygameWindow):
    assets = ASSETS
