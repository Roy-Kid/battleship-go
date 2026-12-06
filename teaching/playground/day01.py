"""第 1 课 · 移动、缩放并旋转一艘船。"""
from teaching.lessons.day01.solution import ShipSprite
from teaching.lesson import run
from teaching.lessons.day01.scene import show


class PracticeShip(ShipSprite):
    def __init__(self):
        # TODO A: 修改起始位置。
        x, y = 200, 180
        # TODO B: 修改舰船尺寸。
        super().__init__(x, y, width=60, height=120)

    def rotate(self):
        # TODO C: 将这艘船的角度增加 90 度。
        raise NotImplementedError('TODO C: self.angle += 90')


if __name__ == '__main__':
    run(show, PracticeShip, ShipSprite)
