"""选择课堂运行模式

本节知识点
对比有无 --answer 时同一个场景接收的类，再找出程序在哪里显示未完成的 TODO。

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- None 表示这里没有值，与数字零和空字符串有区别。
- 赋值先计算等号右边，再把结果绑定到左边的目标。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import argparse


# 参数定义里的等号指定默认值，调用时省略这个参数就会使用它。
# 参数列表里单独的 * 表示后面的参数必须按名字传入。
def run(scenario, student, answer, *, configure=None):
    # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
    # 点号从左侧对象上查找指定的属性或方法。
    parser = argparse.ArgumentParser()
    # 引号圈出文字，里面的字符组成字符串值。
    # 调用中的 名称=值 将这个值传给指定参数。
    parser.add_argument('--answer', action='store_true', help='run the teacher reference')
    parser.add_argument('--smoke', action='store_true', help='stop after the first frame')
    # if 先检查条件，结果为真时才执行下面缩进的代码块。
    # is not 判断两个引用是否指向不同的对象。
    if configure is not None:
        configure(parser)
    args = parser.parse_args()
    # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
    try:
        # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
        scenario(answer if args.answer else student, args)
    # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
    except NotImplementedError as exercise:
        print(exercise)
