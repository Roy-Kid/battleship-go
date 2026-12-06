"""第 4 课 · 在棋盘上放置舰船对象

本节知识点
Board 持有多艘船。部署时要检查整艘船的每一个格子，包括船尾。

运行前先想一想
横向侦察舰需要两格。在编号 0 到 9 的棋盘上，船头放在第 9 列能放下吗？

本文件会用到的写法
- 引号圈出文字，里面的字符组成字符串值。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab
from teaching.board import Board
from teaching.ship import Scout, Cruiser


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    board = Board()
    # 点号从左侧对象上查找指定的属性或方法。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    board.place(Scout(4, 1))
    # 练习 A — 取消注释，在同一个棋盘中增加一艘巡洋舰。
    # board.place(Cruiser(6, 2, vertical=True))

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def draw(lab):
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        for ship in board.ships:
            lab.ship(ship)
        # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
        # 生成器表达式在使用者需要时才逐个产生值。
        lab.panel('Board contains these ships', *(ship.name for ship in board.ships))

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    Lab('Build a harbor', 'Add Cruiser and count the ships on screen.').run(draw)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
