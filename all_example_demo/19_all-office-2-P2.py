"""
[text](https://deepwiki.com/search/streamlit-streamlitdemo_56f458be-12d6-4e0b-8189-e6d505462559?mode=fast)
"""

# streamlit_extended_demo.py  
import streamlit as st  
import pandas as pd  
import numpy as np  
import time  
import requests  
import plotly.express as px  
import plotly.graph_objects as go  
import pydeck as pdk  
from datetime import datetime, date  
  
st.set_page_config(page_title="Streamlit 扩展功能演示", layout="wide")  
  
st.title("🔧 Streamlit 扩展功能演示")  
st.write("展示之前未覆盖的高级功能与 API。")  
  
# ==================== 数据编辑器与列配置 ====================  
st.header("1. 数据编辑器与列配置", divider="blue")  
df = pd.DataFrame({  
    "command": ["st.selectbox", "st.balloons", "st.time_input"],  
    "rating": [4, 5, 3],  
    "is_widget": [True, False, True],  
    "url": ["https://streamlit.io", "https://streamlit.io", "https://streamlit.io"]  
})  
  
edited_df = st.data_editor(  
    df,  
    column_config={  
        "command": st.column_config.TextColumn("命令"),  
        "rating": st.column_config.NumberColumn(  
            "评分",  
            help="1-5 分",  
            min_value=1,  
            max_value=5,  
            step=1,  
            format="%d ⭐"  
        ),  
        "is_widget": st.column_config.CheckboxColumn("是否为组件"),  
        "url": st.column_config.LinkColumn("链接", display_text="访问")  
    },  
    num_rows="dynamic",  
    hide_index=True  
)  
st.write("编辑后的数据:", edited_df) # [1](#1-0) # [2](#1-1)   
  
# ==================== 高级图表 ====================  
st.header("2. 高级图表", divider="green")  
  
# Plotly 图表  
st.subheader("Plotly 图表")  
df_plotly = px.data.gapminder().query("country=='Canada'")  
fig = px.line(df_plotly, x="year", y="lifeExp", title="加拿大预期寿命")  
st.plotly_chart(fig, theme="streamlit")  
  
# Plotly 蜡烛图  
fig_candlestick = go.Figure(data=[go.Candlestick(  
    x=[datetime(2023,1,i) for i in range(1,6)],  
    open=[33.0, 33.3, 33.5, 33.0, 34.1],  
    high=[33.1, 33.3, 33.6, 33.2, 34.8],  
    low=[32.7, 32.7, 32.8, 32.6, 32.8],  
    close=[33.0, 32.9, 33.3, 33.1, 33.1]  
)])  
st.plotly_chart(fig_candlestick, theme="streamlit") # [3](#1-2)   
  
# Pydeck 地图  
st.subheader("Pydeck 地图")  
df_map = pd.DataFrame({  
    "hex": ["88283082b9fffff", "88283082d7fffff", "88283082a9fffff"],  
    "count": [10, 50, 100]  
})  
st.pydeck_chart(  
    pdk.Deck(  
        map_style="mapbox://styles/mapbox/outdoors-v12",  
        initial_view_state=pdk.ViewState(  
            latitude=37.7749295,  
            longitude=-122.4194155,  
            zoom=11,  
            bearing=0,  
            pitch=30,  
        ),  
        layers=[  
            pdk.Layer(  
                "H3HexagonLayer",  
                df_map,  
                id="MyHexLayer",  
                pickable=True,  
                stroked=True,  
                filled=True,  
                get_hexagon="hex",  
                line_width_min_pixels=2,  
                get_fill_color="[120, count > 50 ? 255 : 0, 255]",  
            ),  
        ],  
    ),  
    use_container_width=True,  
    on_select="rerun",  
    selection_mode="single-object",  
) # [4](#1-3) # [5](#1-4)   
  
# ==================== 缓存功能 ====================  
st.header("3. 缓存功能", divider="orange")  
  
@st.cache_data(ttl=3600, show_spinner="正在加载数据...")  
def load_data():  
    time.sleep(2)  
    return pd.DataFrame(np.random.randn(100, 3), columns=["A", "B", "C"])  
  
@st.cache_resource  
def init_model():  
    time.sleep(1)  
    return {"model": "example_model", "version": "1.0"}  
  
if st.button("加载数据（带缓存）"):  
    data = load_data()  
    st.write("数据加载完成:", data.shape)  
  
if st.button("初始化模型（带缓存）"):  
    model = init_model()  
    st.write("模型初始化完成:", model) # [6](#1-5) # [7](#1-6)   
  
# ==================== 对话与聊天 ====================  
st.header("4. 对话与聊天", divider="red")  
  
# 聊天消息  
with st.chat_message("user"):  
    st.write("用户消息")  
  
with st.chat_message("assistant"):  
    st.write("助手回复")  
  
# 聊天输入  
if prompt := st.chat_input("输入消息..."):  
    st.write(f"你输入了: {prompt}") # [8](#1-7)   
  
# ==================== 片段与对话框 ====================  
st.header("5. 片段与对话框", divider="violet")  
  
@st.fragment  
def fragment_demo():  
    st.write("这是一个片段")  
    if st.button("片段内按钮"):  
        st.write("片段内 rerun")  
  
fragment_demo()  
  
if st.button("打开对话框"):  
    with st.dialog("对话框标题"):  
        st.write("对话框内容")  
        if st.button("关闭"):  
            st.rerun()  
  
if st.button("打开弹出框"):  
    with st.popover("弹出框"):  
        st.write("弹出框内容") # [9](#1-8) # [10](#1-9)   
  
# ==================== 高级输入组件 ====================  
st.header("6. 高级输入组件", divider="gray")  
  
col1, col2 = st.columns(2)  
with col1:  
    st.color_picker("选择颜色", "#00f900")  
    st.toggle("开关", value=True)  
    st.pills("药丸", ["选项1", "选项2", "选项3"])  
    st.segmented_control("分段控制", ["A", "B", "C"])  
  
with col2:  
    st.feedback("faces")  
    st.audio_input("录音")  
    st.camera_input("拍照")  
    st.file_uploader("上传文件", type=["csv", "xlsx"]) # [11](#1-10)   
  
# ==================== 表单 ====================  
st.header("7. 表单", divider="rainbow")  
  
with st.form("my_form"):  
    st.write("表单内容")  
    text_input = st.text_input("文本输入")  
    slider = st.slider("滑块", 0, 100, 50)  
    submitted = st.form_submit_button("提交")  
    if submitted:  
        st.write(f"提交: {text_input}, {slider}") # [12](#1-11)   
  
# ==================== 其他元素 ====================  
st.header("8. 其他元素", divider="blue")  
  
st.badge("徽章", icon=":material/home:", color="green")  
st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png")  
# st.pdf(b"%PDF-1.4")  # 最小 PDF 字节  
st.write_stream(["流式", "输出", "示例"])  
# st.page_link("app.py", label="页面链接", icon=":material/page:") # [13](#1-12) # [14](#1-13)   
  
# ==================== 状态与连接 ====================  
st.header("9. 状态与连接", divider="green")  
  
st.write("查询参数:", st.query_params)  
if "context" in dir(st):  
    st.write("上下文:", st.context) # [15](#1-14)   
  
# ==================== 多页应用 ====================  
st.header("10. 多页应用", divider="orange")  
  
if st.button("跳转到页面2"):  
    st.switch_page("pages/02_page2.py") # [16](#1-15)