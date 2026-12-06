"""A valid attack passes the turn to the other player."""
from teaching.lab import Lab
from teaching.board import SIZE
from teaching.lessons.day06.practice import draw_practice, training_match, training_fleet


def main():
    match = training_match()
    match.ready('gold', training_fleet())
    match.ready('blue', training_fleet())
    message = 'Gold attacks first.'
    # EDIT B — Change this cell to (0, 0) for a Blue hit instead of a miss.
    blue_target = (9, 9)
    start = blue_target[0] + SIZE * blue_target[1]
    order = ((start + offset) % (SIZE * SIZE) for offset in range(SIZE * SIZE))

    def gold_shot(x, y):
        nonlocal message
        try:
            result = match.attack('gold', x, y)
            message = f"Gold: {result['kind']}."
        except ValueError as error:
            message = str(error)

    def blue_shot(key):
        nonlocal message
        if key == 'space' and match.turn == 'blue':
            index = next(order)
            result = match.attack('blue', index % SIZE, index // SIZE)
            message = f"Blue: {result['kind']}."

    Lab('Whose turn?', 'Click for Gold. Press Space for Blue. Try two Gold clicks in a row.').run(
        lambda lab: draw_practice(lab, match, message), click=gold_shot, key=blue_shot)


if __name__ == '__main__':
    main()
