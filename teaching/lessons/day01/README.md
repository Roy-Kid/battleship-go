# 第 1 课 · 变量与运算

移动、缩放并旋转一艘船。变量保存值，表达式用已有的值算出新值。

打开 [day01.py](../../playground/day01.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day01`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 修改起始位置 x 和 y。 | x 增大时船向右移动，y 增大时船向下移动。 |
| B | 修改 width 和 height。 | 宽度和高度越小，画出来的船越小。 |
| C | 在 turn 中返回原角度加 90，然后按两次 R。 | 每按一次 R，船旋转四分之一圈。 |

## 课堂讨论

按 R 和按方向键分别改变了哪些值？

## 分步演示

- [绘制海面和舰船，改变起点与绘制顺序](increments/01_scene.py)
- [比较原图与缩放、旋转后的舰船](increments/02_transform.py)
- [用方向键移动，R 旋转，加减键缩放，空格复位](increments/03_combined.py)
