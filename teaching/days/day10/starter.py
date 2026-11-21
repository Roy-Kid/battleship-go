"""Run the lesson's 01_predict_a_result.py."""
from pathlib import Path
import runpy


if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('increments') / '01_predict_a_result.py'), run_name='__main__')
