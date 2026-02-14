"""
[text](https://deepwiki.com/search/streamlit-streamlitdemo_56f458be-12d6-4e0b-8189-e6d505462559?mode=fast)
"""


# streamlit_full_demo.py
import streamlit as st
import pandas as pd
import numpy as np
import time
import datetime
import altair as alt
from PIL import Image

# 页面配置
st.set_page_config(page_title="Streamlit 全功能演示", page_icon="🚀", layout="wide")

st.title("🚀 Streamlit 全功能演示")
st.write("本文件展示 Streamlit 的主要 API 和功能模块。")

# ==================== 文本与显示 ====================
st.header("1. 文本与显示元素", divider="blue")
st.caption("基础文本与格式化")
st.text("纯文本显示")
st.markdown("**Markdown** 加粗与 `代码`")
st.code("print('Hello, Streamlit!')", language="python")
st.latex(r"\int_a^b f(x)\,dx")
st.divider()

# ==================== 输入控件 ====================
st.header("2. 输入控件（Widgets）", divider="green")
col1, col2, col3 = st.columns(3)
with col1:
    st.button("普通按钮")
    st.download_button("下载", data="demo", file_name="demo.txt")
    st.link_button("访问 Streamlit", "https://streamlit.io")
with col2:
    st.checkbox("复选框")
    st.radio("单选", ["选项1", "选项2"])
    st.selectbox("下拉框", ["A", "B", "C"])
with col3:
    st.slider("滑块", 0, 100, 50)
    st.text_input("文本输入")
    st.number_input("数字输入", value=0)
st.divider()

# ==================== 数据展示 ====================
st.header("3. 数据展示", divider="orange")
df = pd.DataFrame(np.random.randn(10, 3), columns=["列1", "列2", "列3"])
st.dataframe(df, use_container_width=True)
st.table(df.head())
st.json({"key": "value"})
st.metric("指标", 123, delta=12)
st.divider()

# ==================== 图表 ====================
st.header("4. 图表", divider="red")
chart_data = pd.DataFrame(np.random.randn(20, 2), columns=["x", "y"])
st.line_chart(chart_data)
st.bar_chart(chart_data)
st.area_chart(chart_data)
st.scatter_chart(chart_data)
# Altair 示例
c = alt.Chart(chart_data).mark_circle().encode(x="x", y="y", size="y", color="y")
st.altair_chart(c, use_container_width=True)
st.divider()

# ==================== 布局 ====================
st.header("5. 布局容器", divider="violet")
with st.expander("展开查看更多"):
    st.write("这是展开内容")
tab1, tab2, tab3 = st.tabs(["标签1", "标签2", "标签3"])
with tab1:
    st.write("标签1内容")
with tab2:
    st.write("标签2内容")
with tab3:
    st.write("标签3内容")
col1, col2 = st.columns(2)
with col1:
    st.subheader("左侧列")
with col2:
    st.subheader("右侧列")
st.divider()

# ==================== 媒体 ====================
st.header("6. 媒体", divider="gray")
st.image("https://static.streamlit.io/examples/cat.jpg", caption="示例图片")
st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
st.video("https://www.w3schools.com/html/mov_bbb.mp4")
st.divider()

# ==================== 状态与会话 ====================
st.header("7. 状态与会话管理", divider="rainbow")
if "count" not in st.session_state:
    st.session_state.count = 0
if st.button("增加计数"):
    st.session_state.count += 1
st.write(f"计数: {st.session_state.count}")
st.write("查询参数:", st.query_params)
st.divider()

# ==================== 通知与反馈 ====================
st.header("8. 通知与反馈", divider="blue")
st.success("成功提示")
st.info("信息提示")
st.warning("警告提示")
st.error("错误提示")
st.balloons()
st.snow()
st.divider()

# ==================== 工具与辅助 ====================
st.header("9. 工具与辅助", divider="green")
with st.spinner("加载中..."):
    time.sleep(1)
st.write("加载完成！")
st.help(st.write)
st.echo()
st.write("这段代码会被 echo 显示")
st.divider()

# ==================== 侧边栏 ====================
st.sidebar.header("侧边栏")
st.sidebar.slider("侧边栏滑块", 0, 100, 25)
st.sidebar.checkbox("侧边栏复选框")
st.sidebar.write("侧边栏内容")
