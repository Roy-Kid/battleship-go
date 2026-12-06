from teaching.lab import Lab
from teaching.lessons.day02.harbor import Harbor
from teaching.ship import Scout


if __name__ == '__main__':
    harbor = Harbor(Scout(2, 3))
    Lab('Harbor', 'Click to move. R rotates. 1/2 selects a ship.', fps=60).run(
        harbor.draw, click=harbor.click, key=harbor.key
    )
