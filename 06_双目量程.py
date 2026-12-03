# 第 6 题　双目量程
focal_baseline = 600 * 0.15  # 计算焦距（像素）与基线长度（米）的乘积。
near = focal_baseline / 120  # 除以最大视差 120 像素，得到最近可测距离。
far = focal_baseline / 5  # 除以最小视差 5 像素，得到最远可测距离。
print(f"{near:g}", f"{far:g}")  # 依次输出最近、最远可测距离，单位都是米。
