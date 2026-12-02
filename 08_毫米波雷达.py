# 第 8 题  计算毫米波雷达测得的距离、工作波长和多普勒频移。
frequency_hz = 77e9  # 记录工作频率，77 GHz 等于 77×10⁹ Hz。
echo_s = 1.334e-8  # 记录回波往返时间，单位是秒。
light_speed = 3e8  # 记录光速，单位是米/秒。
speed = 10  # 按题意规定朝向雷达为正，记录目标的径向速度，单位是米/秒。

distance = light_speed * echo_s / 2  # 光速乘往返时间再除以 2，得到单程距离。
wavelength = light_speed / frequency_hz  # 光速除以工作频率，得到以米为单位的波长。
doppler_khz = (2 * speed / wavelength) / 1000  # 用两倍速度除以波长求频移，再从 Hz 换算成 kHz。

print(f"目标距离为 {distance:.3f} m。")  # 输出毫米波雷达测出的目标距离。
print(f"雷达波长约为 {wavelength:.6f} m（{wavelength * 1000:.3f} mm）。")  # 以米和毫米显示波长。
print(f"多普勒频移约为 {doppler_khz:.3f} kHz。")  # 输出题目指定单位的多普勒频移。
