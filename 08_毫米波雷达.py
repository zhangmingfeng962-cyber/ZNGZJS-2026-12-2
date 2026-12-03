# 第 8 题　毫米波雷达
light_speed = 3e8  # 光速为 3×10⁸ 米/秒。
distance = light_speed * 1.334e-8 / 2  # 光速乘回波往返时间（秒）再除以 2，得到单程距离。
wavelength = light_speed / 77e9  # 光速除以工作频率，77 GHz 等于 77×10⁹ Hz。
doppler_khz = 2 * 10 / wavelength / 1000  # 两倍的接近速度（10 米/秒）除以波长求频移，再除以 1000 换算为千赫。
print(f"{distance:.3f}", f"{wavelength:.6f}", f"{doppler_khz:.3f}")  # 依次输出距离（米）、波长（米）、频移（千赫）。
