# 第 6 题  根据可分辨视差的上下限计算最近和最远可测距离。
focal_px = 600  # 记录焦距，单位是像素。
baseline = 0.15  # 记录双目相机的基线长度，单位是米。
min_disparity = 5  # 记录最小可分辨视差，单位是像素。
max_disparity = 120  # 记录最大可分辨视差，单位是像素。

near = focal_px * baseline / max_disparity  # 深度与视差成反比，最大视差对应最近距离。
far = focal_px * baseline / min_disparity  # 最小视差对应最远距离。

print(f"最近可测距离为 {near:g} m。")  # 输出双目相机的量程下限。
print(f"最远可测距离为 {far:g} m。")  # 输出双目相机的量程上限。
