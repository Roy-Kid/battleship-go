"""第 2 课 · 在港湾中选择舰船

本节知识点
坐标标出一个格子，船知道自己的形状，棋盘判断整艘船能否放下。

运行前先想一想
一艘长三格的巡洋舰从 (3, 2) 开始。画出旋转前后它占据的格子。

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 直接写出的整数字面量表示 int，可用于格数、坐标等。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab
from teaching.lessons.day02.harbor import Harbor
from teaching.ship import Cruiser, Scout


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    # 调用中的 名称=值 将这个值传给指定参数。
    # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
    harbor = Harbor(Scout(2, 3), Cruiser(5, 6, vertical=True))
    # 点号从左侧对象上查找指定的属性或方法。
    # 引号圈出文字，里面的字符组成字符串值。
    Lab('Harbor', 'Click to move. R rotates. 1/2 selects a ship.', fps=60).run(
        harbor.draw, click=harbor.click, key=harbor.key
    )
