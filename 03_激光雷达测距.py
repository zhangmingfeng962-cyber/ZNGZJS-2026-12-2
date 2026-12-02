# 第 3 题  用飞行时间计算激光雷达斜距，再求正前方的距离分量。
round_trip_us = 0.4  # 记录激光往返时间，单位是微秒。
light_speed = 3e8  # 记录光速 3×10⁸ 米/秒。
cos_30 = 0.866  # 采用题目给出的 cos 30° 近似值。

round_trip_s = round_trip_us / 1_000_000  # 1 秒等于 100 万微秒，把时间换算成秒。
distance = light_speed * round_trip_s / 2  # 光速乘往返时间再除以 2，得到目标斜距。
forward_distance = distance * cos_30  # 斜距乘夹角的余弦，得到雷达正前方的分量。

print(f"目标斜距为 {distance:.2f} m。")  # 输出目标到雷达的斜距。
print(f"纵向距离分量为 {forward_distance:.2f} m。")  # 输出斜距在正前方方向上的投影。
