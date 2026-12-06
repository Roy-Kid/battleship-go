"""第 5 课 · 命中最后一个格子，观察击沉结果

本节知识点
棋盘保存射击记录。有效射击可能落空、命中或击沉；已射过的格子不能再次计数。

运行前先想一想
向同一格连续射击两次。第二次请求应怎样影响射击记录和分数？

本文件会用到的写法
- 点号从左侧对象上查找指定的属性或方法。
- 直接写出的整数字面量表示 int，可用于格数、坐标等。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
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
    # 练习 C — 把 False 改为 True，预测侦察舰占据的两个格子。
    # 调用中的 名称=值 将这个值传给指定参数。
    # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
    board.place(Scout(4, 1, vertical=False))
    # 引号圈出文字，里面的字符组成字符串值。
    message = 'Can you sink Scout in exactly two shots?'

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def shoot(x, y):
        # nonlocal 使赋值更新外层函数中已有的变量绑定。
        nonlocal message
        # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
        try:
            result = board.receive_shot(x, y)
            # f 字符串会计算花括号中的表达式，把值嵌入文字。
            # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
            message = f"{(x, y)}: {result['kind'].upper()}"
        # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
        except ValueError as error:
            message = str(error)

    def draw(lab):
        # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
        for ship in board.ships:
            lab.ship(ship)
        lab.shots(board.shot_report())
        stats = board.statistics()
        lab.panel(message, f"Hits: {stats['hits']}   Sunk: {stats['sunk']}", f"Score: {stats['score']}")

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    Lab('Sink the Scout', 'Click both ship cells and compare their markers.').run(draw, click=shoot)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
