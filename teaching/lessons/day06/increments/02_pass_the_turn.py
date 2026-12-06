"""第 6 课 · 一次有效射击之后轮到对方

本节知识点
比赛有当前阶段和当前玩家。同一个动作能否执行、执行后轮到谁，都取决于原来的状态。

运行前先想一想
只有一方准备好时是什么阶段？双方就绪后，跟踪第一发有效射击如何交出回合。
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
    message = 'Gold attacks first.'
    # 练习 B — 把蓝方目标改为 (0, 0)，观察是否命中。
    # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    blue_target = (9, 9)
    # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
    # + 对数字做加法，对兼容的序列做拼接。
    # 两个操作数之间的 * 用于乘法，也能重复一个序列。
    start = blue_target[0] + SIZE * blue_target[1]
    # 生成器表达式在使用者需要时才逐个产生值。
    # % 求余数；用正的棋盘尺寸取余可以让位置循环回到范围内。
    # range 依次给出整数，不包含终止值；range(3) 给出 0、1、2。
    order = ((start + offset) % (SIZE * SIZE) for offset in range(SIZE * SIZE))

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def gold_shot(x, y):
        # nonlocal 使赋值更新外层函数中已有的变量绑定。
        nonlocal message
        # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
        try:
            result = match.attack('gold', x, y)
            # f 字符串会计算花括号中的表达式，把值嵌入文字。
            message = f"Gold: {result['kind']}."
        # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
        except ValueError as error:
            message = str(error)

    def blue_shot(key):
        nonlocal message
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        # and 只在左边为真值时才计算右边。
        # == 比较两个值是否相等，结果为布尔值。
        if key == 'space' and match.turn == 'blue':
            # iter 创建迭代器，next 取出下一项；迭代位置会保留到下次调用。
            index = next(order)
            # // 是向下取整除法，商取不大于它的最大整数。
            result = match.attack('blue', index % SIZE, index // SIZE)
            message = f"Blue: {result['kind']}."

    # lambda 用一个表达式创建小函数，冒号后是稍后调用时要计算的结果。
    # 调用中的 名称=值 将这个值传给指定参数。
    Lab('Whose turn?', 'Click for Gold. Press Space for Blue. Try two Gold clicks in a row.').run(
        lambda lab: draw_practice(lab, match, message), click=gold_shot, key=blue_shot)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
