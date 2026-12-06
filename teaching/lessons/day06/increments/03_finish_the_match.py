"""第 6 课 · 与行动顺序固定的对手完成一局练习

本节知识点
比赛有当前阶段和当前玩家。同一个动作能否执行、执行后轮到谁，都取决于原来的状态。

运行前先想一想
只有一方准备好时是什么阶段？双方就绪后，跟踪第一发有效射击如何交出回合。

本文件会用到的写法
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab
from teaching.board import SIZE
from teaching.lessons.day06.practice import draw_practice, training_match, training_fleet


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    match = training_match()
    # 点号从左侧对象上查找指定的属性或方法。
    # 引号圈出文字，里面的字符组成字符串值。
    match.ready('gold', training_fleet())
    match.ready('blue', training_fleet())
    # 练习 C — 把初始行从 9 改为 0，观察蓝方的射击顺序。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    blue_row = 9
    # 读推导式时先看 for 从哪里取值，再看 if 筛选哪些值，最后看开头生成什么。
    # 减号从左边的值中减去右边的值。
    # % 求余数；用正的棋盘尺寸取余可以让位置循环回到范围内。
    # range 依次给出整数，不包含终止值；range(3) 给出 0、1、2。
    # 当 blue_row 为 9、offset 为 0 时，前两个目标是 (0, 9) 和 (1, 9)。内层 x 循环走完一行，外层 offset 才改变。
    targets = [(x, (blue_row - offset) % SIZE) for offset in range(SIZE) for x in range(SIZE)]
    # iter 创建迭代器，next 取出下一项；迭代位置会保留到下次调用。
    blue_order = iter(targets)
    message = 'Can Gold finish in exactly nine shots?'

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def play_turn(x, y):
        # nonlocal 使赋值更新外层函数中已有的变量绑定。
        nonlocal message
        # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
        try:
            gold = match.attack('gold', x, y)
        # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
        except ValueError as error:
            message = str(error)
            # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
            return
        # READ C — A finished match never gives the next turn to Blue.
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        # == 比较两个值是否相等，结果为布尔值。
        if match.phase == 'finished':
            # f 字符串会计算花括号中的表达式，把值嵌入文字。
            message = f'{match.winner.title()} wins!'
        # 前面的条件都未命中时，执行 else 下面的代码块。
        else:
            target = next(blue_order)
            # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
            blue = match.attack('blue', *target)
            # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
            message = f"Gold: {gold['kind']}. Blue {target}: {blue['kind']}."
            if match.phase == 'finished':
                message = f'{match.winner.title()} wins!'

    # lambda 用一个表达式创建小函数，冒号后是稍后调用时要计算的结果。
    # 调用中的 名称=值 将这个值传给指定参数。
    Lab('Finish the match', 'Click ship cells. After a win, click again and read the score.').run(
        lambda lab: draw_practice(lab, match, message), click=play_turn)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
