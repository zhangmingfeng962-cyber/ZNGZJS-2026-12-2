# 第 4 题  计算雷达点云的垂直角间距、水平角间距和一周总点数。
from math import radians  # 从 Python 标准库导入角度转弧度的函数。

lines = 16  # 记录雷达在垂直方向上的线数。
vertical_view_deg = 30  # 记录最上方与最下方扫描线之间的视场角，单位是度。
points_per_line = 1440  # 记录每条线旋转一周采集的点数。

vertical_deg = vertical_view_deg / (lines - 1)  # 按均匀分布计算，16 条线之间有 15 个间隔。
horizontal_deg = 360 / points_per_line  # 水平首尾相接，一周中每个点对应一个角间隔。
horizontal_rad = radians(horizontal_deg)  # 把水平角间距由度换算成弧度。
total_points = lines * points_per_line  # 将每条线的点数乘以线数，得到一周的总点数。

print(f"垂直角间距为 {vertical_deg:g}°。")  # 输出以度为单位的垂直角间距。
print(f"水平角间距为 {horizontal_deg:g}°，约 {horizontal_rad:.6f} rad。")  # 输出水平角间距的两种单位。
print(f"旋转一周共采集 {total_points} 个点。")  # 输出雷达旋转一周采集的点数。
