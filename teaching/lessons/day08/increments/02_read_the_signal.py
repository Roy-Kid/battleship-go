"""第 8 课 · 解码收到的目标坐标

本节知识点
Shot 保存发送者和目标。发送端把数据编码为 JSON 文本，接收端再从文本恢复数据。

运行前先想一想
跟踪 (3, 4) 从 Python 值变成消息再还原的过程：在哪里看到文本？在哪里取到整数？
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lessons.day08.solution import Shot


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 练习 B — 保留双引号，把消息里的 6 改为 8。
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # 引号圈出文字，里面的字符组成字符串值。
    signal = '{"action": "attack", "name": "Scout", "x": 6, "y": 2}'
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    # 点号从左侧对象上查找指定的属性或方法。
    shot = Shot.from_json(signal)
    # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
    target = (shot.x, shot.y)
    print('Received:', signal)
    print('Decoded target:', target)
    print('Decoded x type:', type(shot.x).__name__)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
