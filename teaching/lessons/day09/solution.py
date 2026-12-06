"""第 9 课 · 参考实现

本节知识点
舰长通过会话下达命令。本地和远程会话接受相同的命令，远程结果需要等待。

运行前先想一想
开火之前，从哪个状态能看出轮到这位舰长？提交射击之后，什么时候才能读到结果？

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 引号圈出文字，里面的字符组成字符串值。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import time


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class Captain:
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    def __init__(self, session):
        # 赋值先计算等号右边，再把结果绑定到左边的目标。
        # 点号从左侧对象上查找指定的属性或方法。
        self.session = session

    # 参数定义里的等号指定默认值，调用时省略这个参数就会使用它。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    def wait_for(self, condition, seconds=60):
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        # + 对数字做加法，对兼容的序列做拼接。
        deadline = time.monotonic() + seconds
        # while 在每轮开始前检查条件，条件为真时继续循环。
        # < 和 > 比较大小，加上等号表示包含边界值。
        while time.monotonic() < deadline:
            self.session.tick()
            state = self.session.state
            # if 先检查条件，结果为真时才执行下面缩进的代码块。
            # or 只在左边为假值时才计算右边。
            # and 只在左边为真值时才计算右边。
            # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
            # == 比较两个值是否相等，结果为布尔值。
            if self.session.fatal or self.session.error or (state and state['phase'] == 'disconnected'):
                # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
                raise RuntimeError(self.session.error or 'The other captain disconnected.')
            if state and condition(state):
                # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
                return state
            # 带小数点的数字字面量表示浮点数。
            time.sleep(0.05)
        raise RuntimeError('Timed out waiting for the other captain.')

    def deploy_and_fire(self, fleet, target):
        # lambda 用一个表达式创建小函数，冒号后是稍后调用时要计算的结果。
        self.wait_for(lambda state: state['phase'] == 'placement')
        # not 将后面表达式的真假取反。
        if not self.session.ready(fleet):
            raise RuntimeError('The fleet was not submitted.')
        self.wait_for(lambda state: state['my_turn'])
        # 调用中的 * 把可迭代对象按顺序展开为多个位置参数。
        if not self.session.attack(*target):
            raise RuntimeError('The shot was not submitted.')
        state = self.wait_for(lambda state: bool(state['shots']))
        # 这里连续查三次：按键取出 shots 列表，按下标 0 选第一发，再按下标 2 取出结果字典。
        return state['shots'][0][2]
