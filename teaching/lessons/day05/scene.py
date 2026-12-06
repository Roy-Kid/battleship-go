"""第 5 课 · 课堂演示场景

本节知识点
棋盘保存射击记录。有效射击可能落空、命中或击沉；已射过的格子不能再次计数。

运行前先想一想
向同一格连续射击两次。第二次请求应怎样影响射击记录和分数？

本文件会用到的写法
- 引号圈出文字，里面的字符组成字符串值。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab
from teaching.ship import Scout


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def show(board_type, args):
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    board = board_type()
    # 点号从左侧对象上查找指定的属性或方法。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    board.place(Scout(4, 4))
    # 读推导式时先看 for 从哪里取值，再看 if 筛选哪些值，最后看开头生成什么。
    # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
    # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
    results = [board.receive_shot(*cell)['kind'] for cell in ((1, 1), (4, 4), (5, 4))]
    # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
    try:
        board.receive_shot(4, 4)
    # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
    except ValueError as repeat:
        results.append(str(repeat))
    # 调用中的 名称=值 将这个值传给指定参数。
    print(*results, sep=' | ')

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def draw(lab):
        lab.ship(board.ships[0])
        lab.shots(board.shot_report())
        lab.panel(*results)

    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    Lab('Encapsulation', 'The board owns the record of incoming shots.').run(
        draw, smoke=args.smoke
    )
