"""第 9 课 · 学生练习 · 通过两种会话指挥对局

本节知识点
舰长通过会话下达命令。本地和远程会话接受相同的命令，远程结果需要等待。
跟踪 self.session 从部署到开火的过程。lambda 描述一个条件，每次收到新的状态快照都可以重新判断。

运行前先想一想
开火之前，从哪个状态能看出轮到这位舰长？提交射击之后，什么时候才能读到结果？

本文件会用到的写法
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 点号从左侧对象上查找指定的属性或方法。
- 引号圈出文字，里面的字符组成字符串值。

纸上推演
    ready = lambda state: state['phase'] == 'placement'
    ready({'phase': 'battle'})
这次调用返回 False。同一个判断函数稍后可以接收更新的状态快照。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lessons.day09.solution import Captain
from teaching.lesson import run
from teaching.lessons.day09.scene import configure, show


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class PracticeCaptain(Captain):
    # def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    def deploy_and_fire(self, fleet, target):
        # lambda 用一个表达式创建小函数，冒号后是稍后调用时要计算的结果。
        # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
        # == 比较两个值是否相等，结果为布尔值。
        # 把 lambda state: ... 读成一个留待稍后提问的小函数。wait_for 每次拿到快照，就用 == 检查 state['phase'] 是否等于 'placement'。
        self.wait_for(lambda state: state['phase'] == 'placement')
        # TODO A: 提交舰队，等待己方回合。
        # TODO B: 射击，等待报告并返回本次射击结果。
        # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
        # NotImplementedError 标出尚未完成的练习，消息提示需要补哪一步。
        raise NotImplementedError('TODO A: self.session.ready(fleet)')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 调用中的 名称=值 将这个值传给指定参数。
    # 按 F5 时，show 接收学生实现；添加 --answer 则选用教师参考实现。
    run(show, PracticeCaptain, Captain, configure=configure)
