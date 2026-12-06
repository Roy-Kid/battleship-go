"""第 6 课 · 建立演示用对局

本节知识点
比赛有当前阶段和当前玩家。同一个动作能否执行、执行后轮到谁，都取决于原来的状态。

运行前先想一想
只有一方准备好时是什么阶段？双方就绪后，跟踪第一发有效射击如何交出回合。

本文件会用到的写法
- 方括号创建列表。列表保留插入顺序，也允许增删元素。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.match import Match
from teaching.ship import Carrier, Cruiser, Scout


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def training_fleet():
    # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    return [Carrier(0, 0), Cruiser(0, 2), Scout(4, 4)]


def training_match():
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    match = Match()
    # 点号从左侧对象上查找指定的属性或方法。
    # 引号圈出文字，里面的字符组成字符串值。
    match.join('gold', 'Gold')
    match.join('blue', 'Blue')
    return match


def draw_practice(lab, match, message):
    state = match.view('gold')
    # for 依次取出可迭代对象中的元素，对每个元素执行一次循环体。
    for ship in training_fleet():
        lab.ship(ship)
    # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
    lab.shots(state['shots'])
    stats = state['me']
    # f 字符串会计算花括号中的表达式，把值嵌入文字。
    # or 只在左边为假值时才计算右边。
    lab.panel(message, f"Phase: {match.phase}", f"Turn: {match.turn or 'none'}",
              f"Score: {stats['score']}   Shots: {stats['shots']}",
              'Practice targets shown so you can predict hits.')
