from pathlib import Path

from teaching.display import Window as PygameWindow

ASSETS = Path(__file__).resolve().parent / 'assets'


class Window(PygameWindow):
    assets = ASSETS
