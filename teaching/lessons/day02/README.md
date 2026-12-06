# 第 2 课 · 数据结构

用元组、字典和列表描述舰队。元组保存一对坐标，字典为每个字段命名，列表将多条记录放在一起。

打开 [day02.py](../../playground/day02.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day02`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 修改表示坐标的元组。 | 巡洋舰出现在新位置。 |
| B | 把巡洋舰的 vertical 设为 True。 | 船占据的三个格子向下排列。 |
| C | 向舰队列表添加侦察舰记录。 | 画面中出现两艘船。 |

## 课堂讨论

在代码中分别指出一个元组、一个字典键和一个列表元素。

## 分步演示

- [分别用两个数和一个元组记录坐标](increments/00_scalars.py)
- [用元组选择一个格子](increments/01_position.py)
- [修改舰船字典里的字段](increments/02_ship_record.py)
- [从列表中选择并移动一条舰船记录](increments/03_fleet.py)
- [先预测再运行：观察元组、字典、列表和集合](increments/data_structures.py)
