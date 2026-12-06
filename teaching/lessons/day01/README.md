# 第 1 课 · 变量与运算

用对象的状态控制舰船。每个 ShipSprite 独立保存位置、尺寸和角度。调用 rotate 会改变接收命令的那个实例。

打开 [day01.py](../../playground/day01.py)，设好断点，按 **F5**。也可以运行 `python -m teaching.playground.day01`。

| 填空 | 修改 | 预期现象 |
|---|---|---|
| A | 在 PracticeShip.__init__ 中修改初始坐标。 | x 增大时船向右移动，y 增大时船向下移动。 |
| B | 把选好的宽度与高度传给构造方法。 | 宽度和高度越小，画出来的船越小。 |
| C | 在 rotate 中将 self.angle 增加 90，然后按两次 R。 | 每按一次 R，船旋转四分之一圈。 |

## 课堂讨论

第一艘船旋转时，第二艘的角度会变吗？

## 分步演示

- [绘制海面和舰船，改变起点与绘制顺序](increments/01_scene.py)
- [比较原图与缩放、旋转后的舰船](increments/02_transform.py)
- [用方向键移动，R 旋转，加减键缩放，空格复位](increments/03_combined.py)
