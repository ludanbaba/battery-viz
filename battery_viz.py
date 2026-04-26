"""
动力电池后台数据可视化工具 - 阶段一
功能：读取 CSV，自选字段，生成多子图共享时间轴的交互式 HTML
约束：不降采样，全量渲染，使用 WebGL 支撑大数据
"""

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ===================== 用户配置区（只需要改这里）=====================

FILE_PATH = "battery_sample.csv"  # 你的数据文件路径
FIELDS_TO_PLOT = ["总电压", "总电流", "最高温度"]  # 想看的字段，从下面列表里挑
PLOT_TYPES = ["line", "line", "scatter"]  # 每个字段对应的图类型：line 或 scatter

# 时间列相关配置
TIME_COLUMN = "time"  # 时间列的列名，如果你的文件里叫别的名字，改这里
TIME_FORMAT = "%Y-%m-%d %H:%M:%S"  # 时间格式，你的数据是 2026-4-26 13:15:12

# 输出文件名
OUTPUT_HTML = "battery_plot.html"

# ===================== 主程序（现阶段不需要看懂）=====================


def main():
    # 1. 读取数据
    print(f"正在读取: {FILE_PATH} ...")
    if FILE_PATH.endswith(".csv"):
        df = pd.read_csv(FILE_PATH)
    elif FILE_PATH.endswith(".xlsx"):
        df = pd.read_excel(FILE_PATH)
    else:
        raise ValueError("只支持 .csv 或 .xlsx 格式")

    print(f"数据行数: {len(df):,}")
    print(f"可用字段: {list(df.columns)}")

    # 2. 处理时间列
    df[TIME_COLUMN] = pd.to_datetime(df[TIME_COLUMN], format=TIME_FORMAT)
    df = df.sort_values(by=TIME_COLUMN)

    # 3. 检查字段是否存在
    for field in FIELDS_TO_PLOT:
        if field not in df.columns:
            raise ValueError(f"字段 '{field}' 不在文件中。可用字段: {list(df.columns)}")

    n_fields = len(FIELDS_TO_PLOT)

    # 4. 创建多子图布局：每个字段一个子图，纵向堆叠，共享 X 轴
    fig = make_subplots(
        rows=n_fields,
        cols=1,
        shared_xaxes=True,  # 关键：共享 X 轴
        vertical_spacing=0.05,
        subplot_titles=FIELDS_TO_PLOT,
    )

    # 5. 逐个字段画图
    for i, (field, plot_type) in enumerate(zip(FIELDS_TO_PLOT, PLOT_TYPES)):
        row = i + 1

        # 大数据用 scattergl（WebGL 渲染），不降采样也能流畅显示几十万点
        mode = "lines" if plot_type == "line" else "markers"
        marker_size = 3 if plot_type == "scatter" else None

        trace = go.Scattergl(  # 使用 WebGL 而不是 SVG
            x=df[TIME_COLUMN],
            y=df[field],
            mode=mode,
            name=field,
            marker=dict(size=marker_size),
            line=dict(width=1),
        )

        fig.add_trace(trace, row=row, col=1)

        # 设置 Y 轴标题
        fig.update_yaxes(title_text=field, row=row, col=1)

    # 6. 全局样式
    fig.update_layout(
        title=f"动力电池后台数据 - {FILE_PATH}",
        height=300 * n_fields,  # 根据子图数量自动调整总高度
        hovermode="x unified",  # 悬停时所有子图同时显示该时间点的数值
        showlegend=False,
    )

    # 最底部子图显示 X 轴标题
    fig.update_xaxes(title_text="时间", row=n_fields, col=1)

    # 7. 保存
    fig.write_html(OUTPUT_HTML)
    print(f"图表已保存: {OUTPUT_HTML}")
    print("用浏览器双击打开即可交互（缩放、平移、悬停看数值）")


if __name__ == "__main__":
    main()
