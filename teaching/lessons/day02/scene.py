"""第 2 课 · 课堂演示场景

本节知识点
坐标标出一个格子，船知道自己的形状，棋盘判断整艘船能否放下。

运行前先想一想
一艘长三格的巡洋舰从 (3, 2) 开始。画出旋转前后它占据的格子。

本文件会用到的写法
- 引号圈出文字，里面的字符组成字符串值。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def show(board_type, args):
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    board = board_type()

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def draw(lab):
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        # 点号从左侧对象上查找指定的属性或方法。
        for ship in board.ships:
            lab.ship(ship)
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
        # 生成器表达式在使用者需要时才逐个产生值。
        lab.panel(f'Ships: {len(board.ships)}',
                  *(f'{s.name}: {s.cells()}' for s in board.ships))

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 调用中的 名称=值 将这个值传给指定参数。
    Lab('Fleet', 'Edit the fleet, save, and run again.').run(draw, smoke=args.smoke)
