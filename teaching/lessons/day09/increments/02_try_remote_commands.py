"""第 9 课 · 用相同的操作指挥远程游戏

本节知识点
舰长通过会话下达命令。本地和远程会话接受相同的命令，远程结果需要等待。

运行前先想一想
开火之前，从哪个状态能看出轮到这位舰长？提交射击之后，什么时候才能读到结果？

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import argparse
# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from teaching.network import Connection
from teaching.lessons.day06.practice import training_fleet
from teaching.lessons.day09.solution import Captain


# def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
def main():
    # 点号从左侧对象上查找指定的属性或方法。
    # 调用中的 名称=值 将这个值传给指定参数。
    parser = argparse.ArgumentParser(description=__doc__)
    # 引号圈出文字，里面的字符组成字符串值。
    parser.add_argument('--name')
    parser.add_argument('--host', default='127.0.0.1')
    # 直接写出的整数字面量表示 int，可用于格数、坐标等。
    parser.add_argument('--port', type=int, default=65432)
    args = parser.parse_args()
    # or 只在左边为假值时才计算右边。
    session = Connection(args.host, args.port, args.name or input('Captain name: ').strip())
    # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
    try:
        # 练习 B — 两位玩家使用相同舰队，把目标改为 (9, 9)。
        # 元组按固定顺序保存多个值，用逗号分隔元素，例如先列号、后行号。
        target = (0, 0)
        report = Captain(session).deploy_and_fire(training_fleet(), target)
        print('Remote session')
        print('Target:', target, 'Report:', report)
        input('Wait for your partner to finish. Press Enter to leave. ')
    # except 处理指定类型的异常；写上 as 名字后，就可以用该名字读取捕获的异常。
    except (ValueError, RuntimeError) as error:
        # f 字符串会计算花括号中的表达式，把值嵌入文字。
        # 字面量中的 \n 代表一个换行符，可以用来标记一行的结束。
        parser.exit(1, f'{error}\n')
    except (EOFError, KeyboardInterrupt):
        # pass 是空语句，用于语法上必须有代码块、此处又无需执行动作的地方。
        pass
    # 无论前面的操作成功还是抛出异常，最终都会执行 finally 进行清理。
    finally:
        session.close()


# if 检查条件，== 比较值。直接运行文件或用 -m 启动时，__name__ 等于 '__main__'，这时才执行下面的入口。
if __name__ == '__main__':
    main()
