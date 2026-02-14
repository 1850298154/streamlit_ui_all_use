"""
[text](https://deepwiki.com/search/streamlit-streamlitdemo_56f458be-12d6-4e0b-8189-e6d505462559?mode=fast)
"""
# streamlit_missing_demo.py  
import streamlit as st  
import pandas as pd  
import numpy as np  
import time  
import datetime  
import json  
import plotly.express as px  
import plotly.graph_objects as go  
import pydeck as pdk  
import altair as alt  
from pathlib import Path  
  
st.set_page_config(  
    page_title="Streamlit 缺失功能演示",  
    page_icon="🧩",  
    layout="wide",  
    initial_sidebar_state="expanded",  
    menu_items={  
        'Get Help': None,  
        'Report a bug': None,  
        'About': "演示未覆盖的 Streamlit API"  
    }  
)  
  
st.title("🧩 Streamlit 缺失功能演示")  
st.write("覆盖前两个 demo 未涉及的 API 与高级用法。")  
  
# ==================== 连接器 ====================  
st.header("1. 连接器 (st.connection)", divider="blue")  
try:  
    conn = st.connection("snowflake")  
    st.write("Snowflake 连接器已创建（需配置）")  
except Exception as e:  
    st.write("连接器创建失败（未配置）:", e) # [1](#3-0)   
  
# ==================== 多页导航 ====================  
st.header("2. 多页导航 (st.navigation)", divider="green")  
def page_a():  
    st.write("页面 A")  
def page_b():  
    st.write("页面 B")  
pg = st.navigation([st.Page(page_a, title="A"), st.Page(page_b, title="B")])  
pg.run() # [2](#3-1)   
  
# ==================== 上下文信息 ====================  
st.header("3. 上下文信息 (st.context)", divider="orange")  
st.write("URL:", st.context.url)  
st.write("是否嵌入:", st.context.is_embedded)  
st.write("主题类型:", st.context.theme.type)  
st.write("Cookies:", st.context.cookies)  
st.write("Headers:", st.context.headers)  
st.write("IP 地址:", st.context.ip_address) # [3](#3-2)   
  
# ==================== 执行控制 ====================  
st.header("4. 执行控制", divider="red")  
if st.button("st.rerun"):  
    st.rerun()  
if st.button("st.stop"):  
    st.stop()  
    st.write("不会显示") # [4](#3-3)   
  
# ==================== 高级缓存 ====================  
st.header("5. 高级缓存", divider="violet")  
@st.cache_data(ttl="10m", max_entries=10, show_spinner="缓存中...", persist="disk")  
def cached_data(x):  
    time.sleep(1)  
    return x * 2  
  
@st.cache_resource(ttl=None, show_spinner=False)  
def cached_resource():  
    time.sleep(1)  
    return {"resource": "singleton"}  
  
st.write("缓存数据:", cached_data(10))  
st.write("缓存资源:", cached_resource()) # [5](#3-4) # [6](#3-5)   
  
# ==================== 流式输出 ====================  
st.header("6. 流式输出 (st.write_stream)", divider="gray")  
def stream_generator():  
    for i in range(5):  
        yield f"块 {i}\n"  
        time.sleep(0.3)  
  
st.write_stream(stream_generator()) # [7](#3-6)   
  
# ==================== 所有列配置 ====================  
st.header("7. 数据编辑器所有列配置", divider="rainbow")  
df_all = pd.DataFrame({  
    "text": ["A", "B", "C"],  
    "number": [1, 2, 3],  
    "int": [1, 2, 3],  
    "float": [1.1, 2.2, 3.3],  
    "bool": [True, False, True],  
    "date": pd.to_datetime(["2024-01-01", "2024-01-02", "2024-01-03"]),  
    "time": pd.to_datetime(["10:00", "11:00", "12:00"]).time,  
    "datetime": pd.to_datetime(["2024-01-01 10:00", "2024-01-02 11:00", "2024-01-03 12:00"]),  
    "list": [[1, 2], [3, 4], [5, 6]],  
    "link": ["https://a.com", "https://b.com", "https://c.com"],  
    "image": ["https://picsum.photos/100/100?random=1"] * 3,  
    "progress": [0.2, 0.5, 0.8],  
    "json": [{"a": 1}, {"b": 2}, {"c": 3}],  
    "chart": [[1, 2, 3], [2, 3, 4], [3, 4, 5]]  
})  
  
st.data_editor(  
    df_all,  
    column_config={  
        "text": st.column_config.TextColumn("文本", max_chars=10),  
        "number": st.column_config.NumberColumn("数字", min_value=0, max_value=10, format="%.2f"),  
        "int": st.column_config.NumberColumn("整数", step=1),  
        "float": st.column_config.NumberColumn("浮点", format="%.2f"),  
        "bool": st.column_config.CheckboxColumn("布尔"),  
        "date": st.column_config.DateColumn("日期", format="YYYY-MM-DD"),  
        "time": st.column_config.TimeColumn("时间", format="HH:mm"),  
        "datetime": st.column_config.DatetimeColumn("日期时间", format="YYYY-MM-DD HH:mm"),  
        "list": st.column_config.ListColumn("列表"),  
        "link": st.column_config.LinkColumn("链接", display_text="访问"),  
        "image": st.column_config.ImageColumn("图片", width="small"),  
        "progress": st.column_config.ProgressColumn("进度"),  
        "json": st.column_config.JsonColumn("JSON"),  
        "chart": st.column_config.LineChartColumn("迷你折线图")  
    },  
    hide_index=True,  
    num_rows="dynamic"  
) # [8](#3-7)   
  
# ==================== 动画与进度 ====================  
st.header("8. 动画与进度", divider="blue")  
if st.button("播放气球"):  
    st.balloons()  
if st.button("下雪"):  
    st.snow()  
bar = st.progress(0)  
for i in range(100):  
    bar.progress(i + 1)  
    time.sleep(0.01) # [9](#3-8) # [10](#3-9)   
  
# ==================== 配置选项 ====================  
st.header("9. 配置选项 (st.get_option / st.set_option)", divider="green")  
st.write("当前主题:", st.get_option("theme.base"))  
if st.button("切换为暗色主题"):  
    st.set_option("theme.base", "dark")  
    st.rerun() # [11](#3-10)   
  
# ==================== 更多输入组件 ====================  
st.header("10. 更多输入组件", divider="orange")  
st.subheader("st.segmented_control 与 st.pills")  
seg = st.segmented_control("分段", ["A", "B", "C"], default="B")  
pills = st.pills("药丸", ["选项1", "选项2", "选项3"], selection_mode="multi")  
st.write("分段:", seg, "药丸:", pills)  
  
st.subheader("st.feedback")  
feedback = st.feedback()  
if feedback:  
    st.write("反馈:", feedback)  
  
st.subheader("st.date_input / st.datetime_input / st.time_input")  
d = st.date_input("日期", value=datetime.date(2024, 1, 1))  
# dt = st.datetime_input("日期时间", value=datetime.datetime(2024, 1, 1, 10, 0))  
t = st.time_input("时间", value=datetime.time(10, 0))  
# st.write(d, dt, t)  
  
st.subheader("st.select_slider")  
sel_slider = st.select_slider("选择滑块", options=["差", "中", "好"], value="中")  
st.write(sel_slider)  
  
st.subheader("st.text_area")  
area = st.text_area("多行文本", height=100)  
st.write(area)  
  
st.subheader("st.chat_input 回调")  
def on_chat_input():  
    st.session_state.chat_msg = st.session_state.chat_input  
if msg := st.chat_input("输入", key="chat_input", on_submit=on_chat_input):  
    st.write("收到:", msg) # [12](#3-11)   
  
# ==================== 更多图表 ====================  
st.header("11. 更多图表", divider="red")  
st.subheader("st.vega_lite_chart")  
st.vega_lite_chart({  
    "mark": "point",  
    "data": {"values": [{"a": 1, "b": 2}, {"a": 2, "b": 3}]},  
    "encoding": {"x": "a", "y": "b"}  
})  
  
st.subheader("st.graphviz_chart")  
st.graphviz_chart("""  
digraph {  
    A -> B  
    B -> C  
}  
""")  
  
st.subheader("st.bokeh_chart（跳过）")  
st.write("Bokeh 图表因依赖问题跳过") # [13](#3-12)   
  
# ==================== 更多容器 ====================  
st.header("12. 更多容器", divider="violet")  
with st.container():  
    st.write("在 container 中")  
with st.expander("展开器", expanded=True):  
    st.write("展开内容")  
empty = st.empty()  
empty.write("占位内容")  
time.sleep(1)  
empty.write("已更新")  
with st.status("运行中..."):  
    time.sleep(1)  
    st.write("完成") # [14](#3-13)   
  
# ==================== 更多工具 ====================  
st.header("13. 更多工具", divider="gray")  
st.subheader("st.echo")  
with st.echo():  
    st.write("这段代码会被 echo 显示")  
  
st.subheader("st.help")  
st.help(st.write)  
  
st.subheader("st.exception")  
try:  
    1 / 0  
except Exception as e:  
    st.exception(e) # [15](#3-14) # [16](#3-15)   
  
# ==================== 更多链接与徽章 ====================  
st.header("14. 更多链接与徽章", divider="rainbow")  
st.link_button("访问 Streamlit", "https://streamlit.io", type="primary")  
# st.page_link("app.py", label="当前页面", icon=":material/home:")  
st.badge("新", color="blue", icon=":material/new_releases:")  
st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png", icon_image="https://streamlit.io/images/brand/streamlit-mark-color.png") # [17](#3-16) # [18](#3-17)   
  
# ==================== 更多媒体 ====================  
st.header("15. 更多媒体", divider="blue")  
st.subheader("st.pdf（最小字节）")  
# st.pdf(b"%PDF-1.4")  
st.subheader("st.audio / st.video（字节）")  
st.audio(b"fake audio")  
st.video(b"fake video") # [19](#3-18) # [20](#3-19)   
  
# ==================== 更多表单 ====================  
st.header("16. 更多表单", divider="green")  
with st.form("clear_form", clear_on_submit=True):  
    st.write("提交后清空")  
    st.text_input("输入")  
    st.form_submit_button("提交")  
st.write("表单外") # [21](#3-20)   
  
# ==================== 更多侧边栏 ====================  
st.header("17. 更多侧边栏", divider="orange")  
with st.sidebar:  
    st.write("侧边栏内容")  
    st.slider("侧边栏滑块", 0, 100, 50)  
    st.checkbox("侧边栏复选框")  
    st.radio("侧边栏单选", ["A", "B", "C"])  
    st.selectbox("侧边栏下拉", ["A", "B", "C"])  
    st.multiselect("侧边栏多选", ["A", "B", "C"])  
    st.text_input("侧边栏输入")  
    st.text_area("侧边栏多行")  
    st.button("侧边栏按钮")  
    st.download_button("侧边栏下载", data="demo", file_name="demo.txt")  
    st.file_uploader("侧边栏上传")  
    st.color_picker("侧边栏颜色")  
    st.date_input("侧边栏日期")  
    st.time_input("侧边栏时间")  
    # st.datetime_input("侧边栏日期时间")  
    st.progress(0.5)  
    st.balloons()  
    st.snow()  
    st.success("侧边栏成功")  
    st.error("侧边栏错误")  
    st.warning("侧边栏警告")  
    st.info("侧边栏信息")  
    st.exception(Exception("侧边栏异常"))  
    st.spinner("侧边栏加载中")  
    st.toast("侧边栏提示")  
    st.help(st.write)  
    st.echo()  
    st.write("侧边栏 echo 结束")  
    st.json({"a": 1})  
    st.metric("侧边栏指标", 100, 10)  
    st.image("https://streamlit.io/images/brand/streamlit-mark-color.png")  
    st.audio(b"fake audio")  
    st.video(b"fake video")  
    # st.pdf(b"%PDF-1.4")  
    st.link_button("侧边栏链接", "https://streamlit.io")  
    # st.page_link("app.py", label="侧边栏页面链接")  
    st.badge("侧边栏徽章")  
    st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png")  
    st.dataframe(pd.DataFrame({"A": [1, 2], "B": [3, 4]}))  
    st.table(pd.DataFrame({"A": [1, 2], "B": [3, 4]}))  
    st.write_stream(["侧边栏流式", "输出"])  
    st.container()  
    st.expander("侧边栏展开")  
    st.columns(2)  
    st.tabs(["标签1", "标签2"])  
    st.chat_message("user")  
    st.popover("侧边栏弹出")  
    st.status("侧边栏状态")  
    st.form("侧边栏表单")  
    st.empty()  
    st.dialog("侧边栏对话框")  
    st.header("侧边栏标题")  
    st.subheader("侧边栏副标题")  
    st.caption("侧边栏说明")  
    st.divider()  
    # st.space()  
    st.text("侧边栏文本")  
    st.code("侧边栏代码")  
    st.html("侧边栏HTML")  
    st.latex("侧边栏LaTeX")  
    st.markdown("侧边栏**Markdown**")  
    st.write("侧边栏write")  
    st.error("侧边栏错误")  
    st.info("侧边栏信息")  
    st.success("侧边栏成功")  
    st.warning("侧边栏警告")  
    st.exception(Exception("侧边栏异常"))  
    st.progress(0.5)  
    st.spinner("侧边栏加载中")  
    st.toast("侧边栏提示")  
    st.balloons()  
    st.snow()  
    st.help(st.write)  
    st.echo()  
    st.write_stream(["侧边栏流式", "输出"])  
    st.link_button("侧边栏链接", "https://streamlit.io")  
    # st.page_link("app.py", label="侧边栏页面链接")  
    st.badge("侧边栏徽章")  
    st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png")  
    # st.pdf(b"%PDF-1.4")  
    st.audio(b"fake audio")  
    st.video(b"fake video")  
    st.image("https://streamlit.io/images/brand/streamlit-mark-color.png")  
    st.dataframe(pd.DataFrame({"A": [1, 2], "B": [3, 4]}))  
    st.table(pd.DataFrame({"A": [1, 2], "B": [3, 4]}))  
    st.json({"a": 1})  
    st.metric("侧边栏指标", 100, 10)  
    st.write("侧边栏内容结束")  
  
# ==================== 页  
