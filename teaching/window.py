"""窗口与素材

本节知识点
从窗口初始化跟踪到场景绘制，找出字体或图片路径的来源。

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
- 点号从左侧对象上查找指定的属性或方法。
- 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from pathlib import Path

# import 加载模块，随后用模块名和点号访问其中的工具。
import pygame

# as 为导入的对象取一个本地名字，两个名称指向同一个对象。
from teaching.runtime.window import Window as PygameWindow

# / 做除法并产生浮点数结果。
# 引号圈出文字，里面的字符组成字符串值。
ASSETS = Path(__file__).resolve().parent / 'assets'


# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
# 类名后括号中是父类。子类继承其行为，也可以重新实现其中某个方法。
class Window(PygameWindow):
    assets = ASSETS

    # @classmethod 把接收调用的类传给 cls；cls(...) 创建该类的实例。
    @classmethod
    # def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
    def font(cls, size):
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        # not 将后面表达式的真假取反。
        if not pygame.font.get_init():
            pygame.font.init()
        face = pygame.font.match_font('pingfangsc,stheitilight,microsoftyahei,notosanscjksc,wenquanyizenhei')
        # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
        # A if 条件 else B 是选择值的表达式，只计算被选中的一支。
        # super() 用来找到继承的方法，调用时操作的仍是当前这个实例。
        return pygame.font.Font(face, size) if face else super().font(size)
