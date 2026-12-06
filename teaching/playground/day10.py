"""第 10 课 · 学生练习 · 检验有效射击次数

本节知识点
回归测试重复相同的操作，把实际计数与游戏规则规定的计数进行比较。
按顺序跟踪 +=、棋盘方法调用和 return。抛出异常后，后续语句会被跳过，测试检查的是操作之后留下的状态。

运行前先想一想
一次射击成功，重复射击抛出异常。如果先加一再请求棋盘处理，两次操作后计数是多少？

本文件会用到的写法
- 点号从左侧对象上查找指定的属性或方法。
- 直接写出的整数字面量表示 int，可用于格数、坐标等。
- 引号圈出文字，里面的字符组成字符串值。

纸上推演
    before = 1
    after = before + 1
这里 after 是 2。如果棋盘拒绝了重复射击，计数器应该保留哪个值？
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lessons.day10.solution import RepeatShotTest, ShotCounter
from teaching.lesson import run
from teaching.lessons.day10.scene import show


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class PracticeCounter(ShotCounter):
    # def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    def fire(self, x, y):
        # TODO B: 在棋盘接受射击后再增加计数。
        # 复合赋值用目标的旧值与右侧运算，再将结果存回目标。
        # + 对数字做加法，对兼容的序列做拼接。
        # 在这里设断点。如果下一行抛出 ValueError，哪一步更新已经发生？此时计数是多少？
        self.count += 1
        # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        return self.board.receive_shot(x, y)


class PracticeTest(RepeatShotTest):
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 在类的缩进层级赋值会定义类属性。这里用它选择测试将创建的计数器类型。
    counter_type = PracticeCounter

    # assertEqual(实际值, 预期值) 比较两个值。setUp 已经向同一格射击两次，先查看计数器，再写下你的预期。
    def test_count(self):
        # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
        # NotImplementedError 标出尚未完成的练习，消息提示需要补哪一步。
        raise NotImplementedError('TODO A: 断言只有一次射击被计入。')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 按 F5 时，show 接收学生实现；添加 --answer 则选用教师参考实现。
    run(show, PracticeTest, RepeatShotTest)
