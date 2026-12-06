"""第 9 课 · 课堂演示场景

本节知识点
舰长通过会话下达命令。本地和远程会话接受相同的命令，远程结果需要等待。

运行前先想一想
开火之前，从哪个状态能看出轮到这位舰长？提交射击之后，什么时候才能读到结果？

本文件会用到的写法
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 点号从左侧对象上查找指定的属性或方法。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.board import Board
from teaching.network import Connection
from teaching.session import LocalSession


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def configure(parser):
    # 引号圈出文字，里面的字符组成字符串值。
    # 调用中的 名称=值 将这个值传给指定参数。
    parser.add_argument('--connect', metavar='HOST')
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    parser.add_argument('--port', type=int, default=65432)
    parser.add_argument('--name', default='Captain')


def show(captain_type, args):
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
    session = (Connection(args.connect, args.port, args.name)
               if args.connect else LocalSession(args.name))
    # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
    try:
        # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
        print('Waiting for placement…', flush=True)
        captain = captain_type(session)
        # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
        report = captain.deploy_and_fire(Board.random_fleet().ships, (3, 4))
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        # 值[键或下标] 访问一个元素。序列的下标从零开始，字典按键查找。
        print(f'Target (3, 4): {report["kind"]}', flush=True)
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        if args.connect:
            # Stay connected until the second player has fired, too.
            # lambda 用一个表达式创建小函数，冒号后是稍后调用时要计算的结果。
            captain.wait_for(lambda state: bool(state['incoming']))
    # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
    except RuntimeError as error:
        print(error)
    # 无论前面的操作成功还是抛出异常，最终都会执行 finally 进行清理。
    finally:
        session.close()
