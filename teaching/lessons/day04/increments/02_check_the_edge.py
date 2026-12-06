"""第 4 课 · 让棋盘检查一艘船是否越界

本节知识点
Board 持有多艘船。部署时要检查整艘船的每一个格子，包括船尾。

运行前先想一想
横向侦察舰需要两格。在编号 0 到 9 的棋盘上，船头放在第 9 列能放下吗？
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    board = Board()
    # 点号从左侧对象上查找指定的属性或方法。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    board.place(Scout(4, 1))
    # 练习 B — 把 (9, 1) 改为 (8, 1)，再检查边界。
    # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
    target = (9, 1)
    # 引号圈出文字，里面的字符组成字符串值。
    message = ''

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def try_place(x, y):
        # nonlocal 使赋值更新外层函数中已有的变量绑定。
        nonlocal target, message
        target = (x, y)
        candidate = Scout(x, y)
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        if board.place(candidate):
            message = 'Accepted. Both cells fit.'
        # 前面的条件都未命中时，执行 else 下面的代码块。
        else:
            message = 'Rejected. Scout keeps its old position.'

    def draw(lab):
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        for ship in board.ships:
            lab.ship(ship)
        # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
        lab.outline(*target)
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
        lab.panel('Scout needs TWO cells', f'Tried {target}', message,
                  f'Scout: {board.ships[0].cells()}')

    try_place(*target)
    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 调用中的 名称=值 将这个值传给指定参数。
    Lab('Will Scout fit?', 'Click the last two columns and compare the outcomes.').run(draw, click=try_place)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
