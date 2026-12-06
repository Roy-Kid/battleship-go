"""课堂游戏服务端

本节知识点
跟踪玩家命令如何抵达保存比赛状态的服务端，找出房间在哪里选择本局使用的规则。

本文件会用到的写法
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
- 点号从左侧对象上查找指定的属性或方法。
- 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import argparse

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.match import Match
# as 为导入的对象取一个本地名字，两个名称指向同一个对象。
from teaching.runtime.server import GameServer as RoomServer
from teaching.ship import FLEET


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class GameServer(RoomServer):
    # 赋值先计算等号右边，再把结果绑定到左边的目标。
    match_type = Match
    ship_types = FLEET


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def run():
    # 调用中的 名称=值 将这个值传给指定参数。
    # 引号圈出文字，里面的字符组成字符串值。
    parser = argparse.ArgumentParser(description='Battleship classroom server')
    parser.add_argument('--host', default='127.0.0.1')
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    parser.add_argument('--port', type=int, default=65432)
    args = parser.parse_args()
    # with 进入一个上下文，离开代码块时自动退出，发生异常时也会执行退出操作。
    # with 后的 as 把进入上下文时取得的值绑定给名字，供块内使用。
    with GameServer((args.host, args.port)) as server:
        # 逗号分开的目标按顺序解包。把左侧每个名字与右侧相同位置的值对应起来。
        host, port = server.server_address
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
        print(f'Server listening on {host}:{port}. Ctrl+C to stop.', flush=True)
        # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
        try:
            server.serve_forever()
        # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
        except KeyboardInterrupt:
            # pass 是空语句，用于语法上必须有代码块、此处又无需执行动作的地方。
            pass


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    run()
