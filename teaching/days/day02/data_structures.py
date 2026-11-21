"""Run the Day 2 optional data structure examples."""
from pathlib import Path
import runpy


if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('increments') / 'data_structures.py'), run_name='__main__')
