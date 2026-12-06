"""Run the same lesson scenario with the student's work or the reference answer."""
import argparse


def run(scenario, student, answer, *, configure=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--answer', action='store_true', help='run the teacher reference')
    parser.add_argument('--smoke', action='store_true', help='stop after the first frame')
    if configure is not None:
        configure(parser)
    args = parser.parse_args()
    try:
        scenario(answer if args.answer else student, args)
    except NotImplementedError as exercise:
        print(exercise)
