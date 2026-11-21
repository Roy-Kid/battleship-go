"""Run the lesson's 00_scalars.py."""
from pathlib import Path
import runpy


if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('increments') / '00_scalars.py'), run_name='__main__')
