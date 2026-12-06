"""第 8 课 · 学生练习 · 用 JSON 发送射击消息

本节知识点
Shot 保存发送者和目标。发送端把数据编码为 JSON 文本，接收端再从文本恢复数据。
实例方法从已有的射击对象 self 出发；类方法从类 cls 出发，可以根据收到的消息构造一个新对象。

运行前先想一想
跟踪 (3, 4) 从 Python 值变成消息再还原的过程：在哪里看到文本？在哪里取到整数？

本文件会用到的写法
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 引号圈出文字，里面的字符组成字符串值。

纸上推演
    text = json.dumps({'x': 3})
    json.loads(text)['x']
第一行得到文本。第二行先解码为字典，再按键取值，得到整数 3。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import json

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lessons.day08.solution import Shot
from teaching.lesson import run
from teaching.lessons.day08.scene import configure, show


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class PracticeShot(Shot):
    # def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 用带引号的键构造字典，json.dumps 把字典变成文本。反向转换时，json.loads 得到一个可以按键读取字段的字典。
    def to_json(self):
        # raise 抛出异常，中断正常执行；匹配的 except 分支可以处理它。
        # NotImplementedError 标出尚未完成的练习，消息提示需要补哪一步。
        raise NotImplementedError('TODO A: 用 json.dumps 编码玩家、动作和坐标。')

    # @classmethod 把接收调用的类传给 cls；cls(...) 创建该类的实例。
    @classmethod
    # 进入方法时 signal 是文本。解码后按键取出字段，再用 cls 构造接收调用的那个类型的实例。
    def from_json(cls, signal):
        raise NotImplementedError('TODO B: 解析 JSON，再用 cls 创建射击对象。')


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    # 把可调用对象的名字作为参数传入，可以留到稍后执行；在这里加 () 则会立即调用。
    # 调用中的 名称=值 将这个值传给指定参数。
    # 按 F5 时，show 接收学生实现；添加 --answer 则选用教师参考实现。
    run(show, PracticeShot, Shot, configure=configure)
