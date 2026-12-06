"""第 1 课 · 用方向键移动，R 旋转，加减键缩放，空格复位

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
    # 引号圈出文字，里面的字符组成字符串值。
    # 调用中的 名称=值 将这个值传给指定参数。
    window = Window((800, 600), '03 Combined controls | Arrows · R · +/- · Space', fps=60)
    # 点号从左侧对象上查找指定的属性或方法。
    screen = window.screen
    original = window.image('ship.png')
    sea = pygame.transform.scale(window.image('sea.png'), (800, 600))

    # [Combine A] Position, angle and scale are values remembered between frames.
    # The position gives the image's center, so rotation keeps the center fixed.
    model = ShipSprite(x=400, y=300)
    # 带小数点的数字字面量表示浮点数。
    scale = 2.0

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def frame(events):
        # nonlocal 使赋值更新外层函数中已有的变量绑定。
        nonlocal model, scale

        # [Combine B] Run once per key press.
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        for event in events:
            # if 先检查条件，结果为真时才执行下面缩进的代码块。
            # == 比较两个值是否相等，结果为布尔值。
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    model.rotate()
                # in 判断元素是否属于集合或序列；对于字典，它检查键。
                if event.key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
                    # + 对数字做加法，对兼容的序列做拼接。
                    scale = min(4.0, scale + 0.25)
                if event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    # 减号从左边的值中减去右边的值。
                    scale = max(0.5, scale - 0.25)
                if event.key == pygame.K_SPACE:
                    model = ShipSprite(x=400, y=300)
                    scale = 2.0

        # [Combine C, optional] Move while each arrow key is held.
        keys = pygame.key.get_pressed()
        # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
        if keys[pygame.K_LEFT]:
            # 单个值前的负号会改变它的符号。
            model.move(-4, 0)
        if keys[pygame.K_RIGHT]:
            model.move(4, 0)
        if keys[pygame.K_UP]:
            model.move(0, -4)
        if keys[pygame.K_DOWN]:
            model.move(0, 4)

        # [Combine D] Transform the original using the updated values.
        # 两个操作数之间的 * 用于乘法，也能重复一个序列。
        width = max(1, int(original.get_width() * scale))
        height = max(1, int(original.get_height() * scale))
        scaled = pygame.transform.scale(original, (width, height))
        picture = pygame.transform.rotate(scaled, model.angle)
        rect = picture.get_rect(center=(model.x, model.y))

        # [Combine E] Draw the sea first, then the ship.
        screen.blit(sea, (0, 0))
        screen.blit(picture, rect)

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    window.run(frame)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
