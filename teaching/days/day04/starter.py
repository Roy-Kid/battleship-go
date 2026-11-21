"""Run the lesson's 01_board_has_ships.py."""
from pathlib import Path
import runpy


if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('increments') / '01_board_has_ships.py'), run_name='__main__')
