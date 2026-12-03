# 第 4 题　点云分辨率
from math import pi  # 导入圆周率 π，用于把度换算成弧度。

lines = 16  # 雷达垂直方向的扫描线数。
points_per_line = 1440  # 每条线旋转一周采集的点数。
vertical_deg = 30 / (lines - 1)  # 垂直视场均分给相邻扫描线之间的 15 个间隔，单位是度。
horizontal_deg = 360 / points_per_line  # 一周 360 度均分给首尾相接的 1440 个间隔。
horizontal_rad = horizontal_deg * pi / 180  # 每度等于 π/180 弧度，乘以 π/180 完成换算。
total_points = lines * points_per_line  # 线数乘每条线的点数，得到一周的总点数。

print(f"{vertical_deg:g}", f"{horizontal_deg:g}", f"{horizontal_rad:.6f}")  # 依次输出垂直角间距（度）、水平角间距（度、弧度）。
print(total_points)  # 输出一周采集的总点数。
