"""窗口与素材

本节知识点
从窗口初始化跟踪到场景绘制，找出字体或图片路径的来源。

本文件会用到的写法
- def 给一段操作命名；调用时才执行。冒号和缩进标出方法或函数的主体。
- 直接写出的整数字面量表示 int，可用于格数、坐标等。
"""

# import 加载模块，随后用模块名和点号访问其中的工具。
import pygame

# class 定义新类型，缩进在类下面的方法和属性都属于这个类。
class Window:
    """Subclasses select the asset directory for their game."""

    # self 指向本次接收调用的实例；通过 self 读写的实例属性跟着这个对象。
    # 创建实例时 Python 会调用 __init__，用传入的参数设置初始状态。
    # 参数定义里的等号指定默认值，调用时省略这个参数就会使用它。
    # 参数列表里单独的 * 表示后面的参数必须按名字传入。
    def __init__(self, size, title, *, fps=30):
        # 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
        # 点号从左侧对象上查找指定的属性或方法。
        pygame.init()
        # 赋值先计算等号右边，再把结果绑定到左边的目标。
        self.screen = pygame.display.set_mode(size)
        pygame.display.set_caption(title)
        self.clock = pygame.time.Clock()
        self.fps = fps

    # @classmethod 把接收调用的类传给 cls；cls(...) 创建该类的实例。
    @classmethod
    def image(cls, filename):
        # return 立即结束本次调用并交回结果。单独写 return 会返回 None。
        # / 做除法并产生浮点数结果。
        return pygame.image.load(str(cls.assets / filename)).convert_alpha()

    @classmethod
    def font(cls, size):
        # if 先检查条件，结果为真时才执行下面缩进的代码块。
        # not 将后面表达式的真假取反。
        if not pygame.font.get_init():
            pygame.font.init()
        # 引号圈出文字，里面的字符组成字符串值。
        return pygame.font.Font(str(cls.assets / 'font.ttf'), size)

    # True 和 False 是布尔值，可用来保存舰船朝向等两种状态。
    def run(self, frame, *, smoke=False, escape=True):
        # try 包住可能抛异常的操作，发生异常时转入匹配的处理分支。
        try:
            # while 在每轮开始前检查条件，条件为真时继续循环。
            while True:
                self.clock.tick(self.fps)
                events = pygame.event.get()
                # any 遇到第一个真值就停止，没有匹配项时返回 False。
                # 生成器表达式在使用者需要时才逐个产生值。
                # or 只在左边为假值时才计算右边。
                # == 比较两个值是否相等，结果为布尔值。
                # and 只在左边为真值时才计算右边。
                if any(event.type == pygame.QUIT or (
                    escape and event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
                ) for event in events):
                    # break 立即退出当前所在的最内层循环。
                    break
                # is 判断两个引用是否指向同一个对象。
                if frame(events) is False:
                    break
                pygame.display.flip()
                if smoke:
                    break
        # 无论前面的操作成功还是抛出异常，最终都会执行 finally 进行清理。
        finally:
            pygame.quit()
