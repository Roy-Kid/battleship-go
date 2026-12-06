"""第 7 课 · 调整电脑对手思考的时间

本节知识点
电脑先找出允许射击的格子，再从中挑选一个目标。

运行前先想一想
在一个两行两列的棋盘上，已有三个格子被射过，还剩几个候选目标？

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import argparse
# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.game import Game
from teaching.session import LocalSession
from teaching.opponent import ComputerOpponent


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 点号从左侧对象上查找指定的属性或方法。
    # 调用中的 名称=值 将这个值传给指定参数。
    parser = argparse.ArgumentParser(description=__doc__)
    # 引号圈出文字，里面的字符组成字符串值。
    parser.add_argument('--name', default='Captain')
    parser.add_argument('--smoke', action='store_true')
    args = parser.parse_args()

    opponent = ComputerOpponent()
    # 练习 C — 把暂停时间改为 1.2 秒，观察回合交替。
    # 带小数点的数字字面量表示浮点数。
    session = LocalSession(args.name, opponent, delay=0.55)
    Game(session).run(smoke=args.smoke)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
