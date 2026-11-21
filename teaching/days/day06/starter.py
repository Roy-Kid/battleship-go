"""Run the lesson's 01_lock_two_fleets.py."""
from pathlib import Path
import runpy


if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('increments') / '01_lock_two_fleets.py'), run_name='__main__')
