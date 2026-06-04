import streamlit as st
import pandas as pd
import numpy as np

# 文本显示
st.title("完整基础组件演示")
st.header("这是一个头部")
st.subheader("子头部")
st.text("固定宽度文本")
st.markdown("**Markdown** 支持 *格式化*")
st.latex(r"\sqrt{x^2 + y^2}")  # LaTeX公式

# 数据展示
df = pd.DataFrame({
    '日期': pd.date_range(start='2023-01-01', periods=10),
    '值': np.random.randn(10).cumsum()
})
st.dataframe(df.style.highlight_max(axis=0))  # 交互式DataFrame
st.table(df.head(3))  # 静态表格

# 指标显示
st.metric("温度", "25.6 °C", "1.2 °C")  # 当前值，变化值

# 图表
st.line_chart(df.set_index('日期'))  # 折线图
st.area_chart(df.set_index('日期'))  # 面积图
st.bar_chart(df.set_index('日期'))  # 柱状图
