"""第 8 课 · 把射击命令编码成 JSON

本节知识点
Shot 保存发送者和目标。发送端把数据编码为 JSON 文本，接收端再从文本恢复数据。

运行前先想一想
跟踪 (3, 4) 从 Python 值变成消息再还原的过程：在哪里看到文本？在哪里取到整数？

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.lessons.day08.solution import Shot


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 练习 A — 把目标从 (4, 1) 改为 (6, 2)。
    # 引号圈出文字，里面的字符组成字符串值。
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    shot = Shot('Scout', 4, 1)
    # 点号从左侧对象上查找指定的属性或方法。
    signal = shot.to_json()
    print('Shot:', shot)
    print('Radio: ', signal)
    print('Text type:', type(signal).__name__)


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
