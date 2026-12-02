# 第 9 题  计算加权融合距离，并比较保留与剔除异常读数的结果。
radar = 12.0  # 记录毫米波雷达测出的距离，单位是米。
camera = 12.5  # 记录双目相机的正常距离读数，单位是米。
lidar = 11.9  # 记录激光雷达测出的距离，单位是米。
camera_bad = 20.0  # 记录题目指出的相机异常读数，单位是米。
w_radar = 0.5  # 记录毫米波雷达的融合权重。
w_camera = 0.3  # 记录双目相机的融合权重。
w_lidar = 0.2  # 记录激光雷达的融合权重。

radar_part = radar * w_radar + lidar * w_lidar  # 先算两路雷达读数的加权和，后面可以重复使用。
normal = radar_part + camera * w_camera  # 三路都正常时权重和为 1，直接相加得到融合距离。
with_outlier = radar_part + camera_bad * w_camera  # 将相机读数换成 20.0 m，重算融合距离。
without_outlier = radar_part / (w_radar + w_lidar)  # 去掉相机后，除以剩下的权重和，重新算加权平均。
bias = with_outlier - normal  # 计算异常读数把融合结果抬高了多少米。

print(f"三路正常时，融合距离为 {normal:.2f} m。")  # 输出正常的融合结果。
print(f"相机读出 {camera_bad:.1f} m，与两路雷达的 {radar:.1f} m、{lidar:.1f} m 相差很大。")  # 对照三路读数，说明相机值明显偏离。
print(f"直接融合会得到 {with_outlier:.2f} m，比正常结果高 {bias:.2f} m。")  # 用具体数字说明异常值会使距离被高估。
print(f"先剔除异常读数，再按剩余权重融合，得到 {without_outlier:.2f} m。")  # 输出剔除离群值并重新加权后的结果。
