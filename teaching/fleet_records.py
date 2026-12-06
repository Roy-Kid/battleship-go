"""舰队消息

本节知识点
跟踪还原舰队时如何用舰船名称找到对应的类。

本文件会用到的写法
- 赋值先计算等号右边，再把结果绑定到左边的目标。
"""

# from … import … 把指定的名称引入本文件，下面可以直接使用这些名称。
from functools import partial

# as 为导入的对象取一个本地名字，两个名称指向同一个对象。
from teaching.runtime.fleet import decode_fleet as decode_records, encode_fleet as encode_fleet
from teaching.ship import FLEET

# 名称后的圆括号表示调用函数、方法或类，括号内是这次传入的值。
# 调用中的 名称=值 将这个值传给指定参数。
decode_fleet = partial(decode_records, ship_types=FLEET)
