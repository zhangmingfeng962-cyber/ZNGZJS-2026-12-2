# 第 3 题　激光雷达测距
round_trip_s = 0.4 / 1_000_000  # 激光往返时间从微秒换算为秒。
distance = 3e8 * round_trip_s / 2  # 光速乘往返时间再除以 2，得到以米为单位的斜距。
forward_distance = distance * 0.866  # 斜距乘题给的 cos 30° 近似值，得到纵向距离。
print(f"{distance:.2f}", f"{forward_distance:.2f}")  # 依次输出斜距、纵向距离，单位都是米。
