"""第 4 课 · 课堂演示场景

本节知识点
Board 持有多艘船。部署时要检查整艘船的每一个格子，包括船尾。

运行前先想一想
横向侦察舰需要两格。在编号 0 到 9 的棋盘上，船头放在第 9 列能放下吗？

本文件会用到的写法
- 点号从左侧对象上查找指定的属性或方法。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab
from teaching.ship import Cruiser, Scout


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def show(board_type, args):
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    board = board_type()
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
    board.place(Cruiser(6, 2, True))
    board.place(Scout(4, 1))
    edge = board.place(Scout(9, 1))
    overlap = board.place(Scout(5, 2))
    free = board.place(Scout(2, 3))
    # f 字符串会计算花括号中的表达式，把值嵌入文字。
    # 引号圈出文字，里面的字符组成字符串值。
    print(f'Edge: {edge} · Overlap: {overlap} · Free space: {free}')

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def draw(lab):
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        for ship in board.ships:
            lab.ship(ship)
        lab.panel(f'Edge: {edge}', f'Overlap: {overlap}', f'Free space: {free}')

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 调用中的 名称=值 将这个值传给指定参数。
    Lab('Object composition', 'Predict which moves the board accepts.').run(
        draw, smoke=args.smoke
    )
