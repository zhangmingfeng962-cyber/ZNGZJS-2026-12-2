# 第 9 题　传感器融合
radar_part = 12.0 * 0.5 + 11.9 * 0.2  # 毫米波雷达和激光雷达的距离各乘权重后相加。
camera_weight = 0.3  # 双目相机的融合权重。
normal = radar_part + 12.5 * camera_weight  # 加入相机的正常读数得到正常融合距离。
with_outlier = radar_part + 20.0 * camera_weight  # 代入相机的异常读数重新计算融合距离。
bias = with_outlier - normal  # 异常融合值减去正常融合值，得到融合结果增加的距离。
print(f"{normal:.2f}", f"{with_outlier:.2f}", f"{bias:.2f}")  # 依次输出正常融合值、异常融合值、差值，单位都是米。
