# 第 5 题　双目测距
disparity = 520 - 445  # 左图横坐标减去右图横坐标，得到以像素为单位的视差。
focal_baseline = 800 * 0.25  # 焦距（像素）乘基线长度（米），是两次深度计算共同的分子。
depth = focal_baseline / disparity  # 除以当前视差，得到当前深度。
new_depth = focal_baseline / 90  # 除以前移后的 90 像素视差，得到新深度。
moved = depth - new_depth  # 用原深度减去新深度，得到目标向相机移动的距离。

print(disparity, f"{depth:.4f}")  # 依次输出当前视差（像素）、当前深度（米）。
print(f"{new_depth:.4f}", f"{moved:.4f}")  # 依次输出前移后的深度、前移距离，单位都是米。
