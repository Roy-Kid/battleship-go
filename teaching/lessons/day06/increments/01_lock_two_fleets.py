"""A match enters battle when both players are ready."""
from teaching.lab import Lab
from teaching.lessons.day06.practice import draw_practice, training_match, training_fleet


def main():
    match = training_match()
    match.ready('gold', training_fleet())
    # EDIT A — Remove the # to make Blue ready too.
    # match.ready('blue', training_fleet())

    def lock_blue(key):
        if key == 'space' and match.phase == 'placement':
            match.ready('blue', training_fleet())

    Lab('Lock two fleets', 'Press Space to lock Blue and check the change.').run(
        lambda lab: draw_practice(lab, match, 'Gold is ready.'), key=lock_blue)


if __name__ == '__main__':
    main()
