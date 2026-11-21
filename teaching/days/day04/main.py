"""Run the lesson's 03_share_the_harbor.py."""
from pathlib import Path
import runpy


if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('increments') / '03_share_the_harbor.py'), run_name='__main__')
