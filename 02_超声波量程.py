# 第 2 题  计算超声波测距结果，并判断它是否在有效量程内。
echo_ms = 12  # 记录 Echo 高电平的持续时间，单位是毫秒。
sound_speed = 340  # 记录题目给出的声速，单位是米/秒。
min_cm = 2  # 记录有效量程下限，单位是厘米。
max_cm = 400  # 记录有效量程上限，单位是厘米。

echo_s = echo_ms / 1000  # 把回波往返时间从毫秒换算成秒。
distance_cm = sound_speed * echo_s / 2 * 100  # 往返路程除以 2 得单程距离，再换算成厘米。

print(f"目标距离为 {distance_cm:.2f} cm。")  # 输出计算出的目标距离。
if distance_cm < min_cm:  # 小于量程下限时进入盲区。
    print(f"在量程外，目标进入了小于 {min_cm} cm 的盲区。")  # 输出盲区判断及原因。
elif distance_cm > max_cm:  # 大于量程上限时超出最大量程。
    print(f"在量程外，目标超过了 {max_cm} cm 的最大量程。")  # 输出超量程判断及原因。
else:  # 剩下的距离都在量程上下限之间，包含两个端点。
    print(f"在有效量程内，目标距离处于 {min_cm}～{max_cm} cm 之间（含端点）。")  # 说明距离满足量程条件。
