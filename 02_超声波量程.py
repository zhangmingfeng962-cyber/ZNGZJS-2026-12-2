# 第 2 题　超声波量程
echo_s = 12 / 1000  # 回波往返时间从毫秒换算为秒。
distance_cm = 340 * echo_s / 2 * 100  # 声速乘往返时间再除以 2 得单程距离，乘 100 化成厘米。
above_min_cm = distance_cm - 2  # 距离减去量程下限，结果小于 0 表示进入盲区。
below_max_cm = 400 - distance_cm  # 量程上限减去距离，结果小于 0 表示超出最大量程。
print(f"{distance_cm:g}", f"{above_min_cm:g}", f"{below_max_cm:g}")  # 依次输出距离、下限余量、上限余量，单位是厘米。
