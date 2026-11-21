"""Run the lesson's server.py."""
from pathlib import Path
import runpy


if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('increments') / 'server.py'), run_name='__main__')
