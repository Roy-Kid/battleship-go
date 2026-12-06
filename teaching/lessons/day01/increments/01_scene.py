"""第 1 课 · 绘制海面和舰船，改变起点与绘制顺序

本节知识点
对象会在两帧之间记住自己的位置、大小和角度。

运行前先想一想
想象两艘朝向相同的船，只旋转其中一艘。哪个对象的角度应该改变？

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
- 直接写出的整数字面量表示 int，可用于格数、坐标等。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import pygame

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lessons.day01.solution import ShipSprite
from teaching.window import Window


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # Teacher supplied. The shared window handles events and refreshes the scene.
    # 引号圈出文字，里面的字符组成字符串值。
    # 调用中的 名称=值 将这个值传给指定参数。
    window = Window((800, 600), '01 Scene | Change position and drawing order', fps=10)
    # 点号从左侧对象上查找指定的属性或方法。
    screen = window.screen

    # [Focus 1] Loading gets the asset. blit draws it.
    sea = window.image('sea.png')
    sea = pygame.transform.scale(sea, (800, 600))
    ship = window.image('ship.png')

    # [Focus 2] The coordinates give the ship's top-left corner.
    model = ShipSprite(x=200, y=180)
    background = (15, 60, 85)

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def draw(_events):
        model.move(1, 0)  # Move one pixel to the right on each frame.
        # [Focus 3] Swap the two blit lines and see which image covers the other.
        screen.fill(background)
        screen.blit(sea, (0, 0))
        screen.blit(ship, (model.x, model.y))

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    window.run(draw)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
