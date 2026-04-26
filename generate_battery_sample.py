"""
生成模拟的动力电池后台数据
你可以修改 ROW_COUNT 来改变数据量
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# 生成 10000 行数据，时间间隔 10 秒，约 1.16 天
ROW_COUNT = 10000
START_TIME = datetime(2026, 4, 20, 8, 0, 0)
INTERVAL_SECONDS = 10

# 构造时间列
times = [START_TIME + timedelta(seconds=i * INTERVAL_SECONDS) for i in range(ROW_COUNT)]

# 构造模拟信号：使用正弦波 + 随机噪声，模拟真实车辆运行
# SOC 先缓慢上升（充电），再下降（行驶），再上升
soc = 30 + 20 * np.sin(np.linspace(0, 4 * np.pi, ROW_COUNT)) + np.random.normal(0, 1, ROW_COUNT)
soc = np.clip(soc, 10, 95)

# 电流：SOC 上升时负（充电），下降时正（放电）
current = -50 * np.gradient(soc) * 10 + np.random.normal(0, 5, ROW_COUNT)
current = np.clip(current, -120, 150)

# 电压：与 SOC 正相关，与电流（内阻压降）负相关
voltage = 320 + 1.0 * soc - 0.05 * current + np.random.normal(0, 1, ROW_COUNT)
voltage = np.clip(voltage, 300, 430)

# 温度：随电流绝对值和 SOC 变化
temp_max = 25 + 0.1 * np.abs(current) + 0.02 * (100 - soc) + np.random.normal(0, 0.5, ROW_COUNT)
temp_min = temp_max - 5 - np.random.uniform(0, 3, ROW_COUNT)

temp_max = np.clip(temp_max, 15, 55)
temp_min = np.clip(temp_min, 10, 50)

# 组装 DataFrame
df = pd.DataFrame({
    "time": [t.strftime("%Y-%m-%d %H:%M:%S") for t in times],
    "总电压": np.round(voltage, 2),
    "总电流": np.round(current, 2),
    "最高温度": np.round(temp_max, 2),
    "最低温度": np.round(temp_min, 2),
    "SOC": np.round(soc, 1),
})

# 插入几个明显异常点，方便你测试异常识别
df.loc[3000, "最高温度"] = 85.0
df.loc[3000, "最低温度"] = 82.0
df.loc[6000, "总电压"] = 210.0
df.loc[8000, "总电流"] = 300.0

# 保存
df.to_csv("battery_sample.csv", index=False)
print(f"已生成模拟数据: battery_sample.csv，共 {len(df):,} 行")
print("字段:", list(df.columns))
