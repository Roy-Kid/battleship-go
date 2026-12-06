"""第 9 课 · 用会话接口指挥本地游戏

本节知识点
舰长通过会话下达命令。本地和远程会话接受相同的命令，远程结果需要等待。

运行前先想一想
开火之前，从哪个状态能看出轮到这位舰长？提交射击之后，什么时候才能读到结果？

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.session import LocalSession
from teaching.lessons.day06.practice import training_fleet
from teaching.lessons.day09.solution import Captain


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    # 引号圈出文字，里面的字符组成字符串值。
    session = LocalSession('Gold')
    # 练习 A — 把本地目标改为 (4, 1)。
    # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    target = (0, 0)
    # 点号从左侧对象上查找指定的属性或方法。
    report = Captain(session).deploy_and_fire(training_fleet(), target)
    print('Local session')
    print('Target:', target)
    print('Shot report:', report)
    # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
    print('My turn now:', session.state['my_turn'])


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
