# 第 2 课 · 数据结构

用舰船对象组建舰队。Board 容纳舰船。每艘船知道自己的位置、朝向和占用的格子。Board.place 负责检查能否部署。

打开 [day02.py](../../playground/day02.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day02`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 修改传给 Cruiser 的坐标元组。 | 巡洋舰出现在新位置。 |
| B | 创建一艘纵向的巡洋舰并部署到棋盘。 | 船占据的三个格子向下排列。 |
| C | 创建侦察舰，再用 self.place 部署。 | 画面中出现两艘船。 |

## 课堂讨论

哪个对象知道巡洋舰的长度？哪个对象检查舰船能否放在这里？

## 分步演示

- [分别用两个数和一个元组记录坐标](increments/00_scalars.py)
- [用元组选择一个格子](increments/01_position.py)
- [移动和旋转侦察舰](increments/02_ship.py)
- [选中并移动棋盘上的舰船](increments/03_fleet.py)
- [先预测再运行：观察元组、字典、列表和集合](increments/data_structures.py)
