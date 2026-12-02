# 第 5 题  由左右图像的视差求深度，并计算目标向相机移动的距离。
baseline = 0.25  # 记录双目相机的基线长度，单位是米。
focal_px = 800  # 记录相机焦距，单位是像素。
left_x = 520  # 记录目标在左图中的横坐标，单位是像素。
right_x = 445  # 记录同一目标在右图中的横坐标，单位是像素。
new_disparity = 90  # 记录目标前移后的视差，单位是像素。

disparity = left_x - right_x  # 左图横坐标减去右图横坐标，得到当前视差。
depth = focal_px * baseline / disparity  # 用焦距乘基线再除以当前视差，得到原深度。
new_depth = focal_px * baseline / new_disparity  # 在深度公式中代入前移后的视差。
moved = depth - new_depth  # 原深度减去新深度，得到目标向相机移动的距离。

print(f"当前视差为 {disparity} 像素，当前深度为 {depth:.4f} m。")  # 输出当前视差和深度。
print(f"前移后的深度为 {new_depth:.4f} m。")  # 输出目标前移后的新深度。
print(f"目标向相机移动了 {moved:.4f} m。")  # 输出目标在深度方向上的移动距离。
