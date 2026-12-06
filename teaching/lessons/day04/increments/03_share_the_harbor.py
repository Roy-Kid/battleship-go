"""第 4 课 · 让两艘船遵守同一套部署规则

本节知识点
Board 持有多艘船。部署时要检查整艘船的每一个格子，包括船尾。

运行前先想一想
横向侦察舰需要两格。在编号 0 到 9 的棋盘上，船头放在第 9 列能放下吗？

本文件会用到的写法
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout, Cruiser, FLEET


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    board = Board()
    # 点号从左侧对象上查找指定的属性或方法。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    board.place(Scout(4, 1))
    # 调用中的 名称=值 将这个值传给指定参数。
    # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
    board.place(Cruiser(6, 2, vertical=True))
    # 练习 C — 把初始选择改为 Cruiser。
    # 引号圈出文字，里面的字符组成字符串值。
    chosen = 'Scout'
    message = 'Predict, then click.'

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def select(key):
        # nonlocal 使赋值更新外层函数中已有的变量绑定。
        nonlocal chosen
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        # in 判断元素是否属于集合或序列；对于字典，它检查键。
        if key in ('1', '2'):
            # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
            # == 比较两个值是否相等，结果为布尔值。
            chosen = 'Scout' if key == '1' else 'Cruiser'

    def try_place(x, y):
        nonlocal message
        # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
        candidate = FLEET[chosen](x, y, vertical=chosen == 'Cruiser')
        if board.place(candidate):
            # f 字符串会计算花括号中的表达式，把值嵌入文字。
            message = f'{chosen} moved to {(x, y)}.'
        # 前面的条件都未命中时，执行 else 下面的代码块。
        else:
            message = f'Cannot place {chosen} there.'

    def draw(lab):
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        for ship in board.ships:
            lab.ship(ship, selected=ship.name == chosen)
        lab.panel('Sharing the harbor', f'Selected: {chosen}', message,
                  'Try Scout at (5, 2) and then at (4, 5).')

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    Lab('Share the harbor', 'Press 1 or 2 to choose. Click to try a new starting cell.').run(
        draw, click=try_place, key=select)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
