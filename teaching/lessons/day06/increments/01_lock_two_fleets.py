"""第 6 课 · 两支舰队准备就绪后开始交战

本节知识点
比赛有当前阶段和当前玩家。同一个动作能否执行、执行后轮到谁，都取决于原来的状态。

运行前先想一想
只有一方准备好时是什么阶段？双方就绪后，跟踪第一发有效射击如何交出回合。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lab import Lab
from teaching.lessons.day06.practice import draw_practice, training_match, training_fleet


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    match = training_match()
    # 点号从左侧对象上查找指定的属性或方法。
    # 引号圈出文字，里面的字符组成字符串值。
    match.ready('gold', training_fleet())
    # 练习 A — 取消注释，让蓝方也准备好。
    # match.ready('blue', training_fleet())

    # 内层函数能读取外层函数中的名字，即使稍后作为回调执行也一样。
    def lock_blue(key):
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        # and 只在左边为真值时才计算右边。
        # == 比较两个值是否相等，结果为布尔值。
        if key == 'space' and match.phase == 'placement':
            match.ready('blue', training_fleet())

    # lambda 用一个表达式创建小函数，冒号后是稍后调用时要计算的结果。
    # 调用中的 名称=值 将这个值传给指定参数。
    Lab('Lock two fleets', 'Press Space to lock Blue and check the change.').run(
        lambda lab: draw_practice(lab, match, 'Gold is ready.'), key=lock_blue)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
