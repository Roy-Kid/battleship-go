"""Play a full practice round against a predictable rival."""
from teaching.lab import Lab
from teaching.board import SIZE
from teaching.lessons.day06.practice import draw_practice, training_match, training_fleet


def main():
    match = training_match()
    match.ready('gold', training_fleet())
    match.ready('blue', training_fleet())
    # EDIT C — Start with 0 instead of 9 and see where Blue starts firing.
    blue_row = 9
    targets = [(x, (blue_row - offset) % SIZE) for offset in range(SIZE) for x in range(SIZE)]
    blue_order = iter(targets)
    message = 'Can Gold finish in exactly nine shots?'

    def play_turn(x, y):
        nonlocal message
        try:
            gold = match.attack('gold', x, y)
        except ValueError as error:
            message = str(error)
            return
        # READ C — A finished match never gives the next turn to Blue.
        if match.phase == 'finished':
            message = f'{match.winner.title()} wins!'
        else:
            target = next(blue_order)
            blue = match.attack('blue', *target)
            message = f"Gold: {gold['kind']}. Blue {target}: {blue['kind']}."
            if match.phase == 'finished':
                message = f'{match.winner.title()} wins!'

    Lab('Finish the match', 'Click ship cells. After a win, click again and read the score.').run(
        lambda lab: draw_practice(lab, match, message), click=play_turn)


if __name__ == '__main__':
    main()
