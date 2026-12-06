"""第 6 课 · 学生练习 · 比赛阶段与轮次

本节知识点
比赛有当前阶段和当前玩家。同一个动作能否执行、执行后轮到谁，都取决于原来的状态。
循环依次访问玩家标识；条件判断区分当前玩家和对手，return 将结果交回并结束查找。

运行前先想一想
只有一方准备好时是什么阶段？双方就绪后，跟踪第一发有效射击如何交出回合。

本文件会用到的写法
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 引号圈出文字，里面的字符组成字符串值。

纸上推演
    players = ('gold', 'blue')
    players[0] != players[1]
结果是 True。如果刚刚开火的是 gold，接下来该把回合交给哪个玩家？
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lessons.day06.scene import show
from teaching.lesson import run
from teaching.match import Match


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class PracticeMatch(Match):
    # def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # for 依次取出玩家标识。!= 比较两个标识是否不同。循环里的 return 会立即结束查找；None 可以表示当前没有对手。
    def next_player(self, identity):
        # TODO A: 在 next_player 中遍历 self.player_ids。
        # TODO B: 返回另一位玩家的标识；没有对手时返回 None。
        # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
        # NotImplementedError 标出尚未完成的练习，消息提示需要补哪一步。
        raise NotImplementedError('TODO A: 在 next_player 中遍历 self.player_ids。')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 按 F5 时，show 接收学生实现；添加 --answer 则选用教师参考实现。
    run(show, PracticeMatch, Match)
