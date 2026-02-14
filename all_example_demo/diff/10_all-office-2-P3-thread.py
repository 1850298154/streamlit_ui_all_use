# DeepWiki Q&A with Code Context for Repository: streamlit/streamlit
## Q1
给我写streamlit所有的使用的方式。 把所有的streamlit语法，给我写一个demo文件，把功能全部都展示出来
### Answer
我为你整理了一个覆盖 Streamlit 主要功能的完整 demo 文件，按功能模块组织，可直接运行查看效果。

```python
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
```

## 功能说明

- **文本与显示**：使用 `st.text`、`st.markdown`、`st.code`、`st.latex` 等展示文本和格式化内容 streamlit:164-176 。
- **输入控件**：涵盖按钮、滑块、输入框、选择器等交互组件 streamlit:118-158 。
- **数据展示**：通过 `st.dataframe`、`st.table`、`st.json`、`st.metric` 展示结构化数据 streamlit:217-229 。
- **图表**：内置折线图、柱状图、面积图、散点图，以及 Altair 集成 streamlit:208-247 。
- **布局**：使用 `st.columns`、`st.tabs`、`st.expander` 组织页面布局 streamlit:405-424 。
- **媒体**：支持图片、音频、视频展示 streamlit:191-201 。
- **状态与会话**：通过 `st.session_state` 和 `st.query_params` 管理会话状态与 URL 参数 streamlit:25-31 。
- **通知与反馈**：提供 `st.success`、`st.info`、`st.warning`、`st.error` 以及动画效果 streamlit:179-189 。
- **工具与辅助**：包括 `st.spinner`、`st.help`、`st.echo` 等辅助功能 streamlit:256-258 。
- **侧边栏**：通过 `st.sidebar` 添加侧边栏控件 streamlit:41-43 。

运行方式：
```bash
streamlit run streamlit_full_demo.py
```

## Notes
- 本 demo 覆盖了 Streamlit 的主要 API，但未包含所有可选参数和高级用法（如 `st.data_editor`、`st.plotly_chart`、自定义组件等）。
- 部分功能（如 `st.cache_data`、多页应用）未在示例中展示，可根据官方文档进一步扩展。
- 示例中的图片、音频、视频使用公开 URL，实际使用时可替换为本地文件或二进制数据。

Wiki pages you might want to explore:
- [Overview (streamlit/streamlit)](/wiki/streamlit/streamlit#1)
- [Backend API & DeltaGenerator (streamlit/streamlit)](/wiki/streamlit/streamlit#3.2)
### Citations
**File:** lib/tests/streamlit/element_mocks.py (L118-158)
```python
                on_select="rerun",
            )
            # altair with 'on_select' only works for versions >= 5.0.0
            if is_altair_version_less_than("5.0.0") is False
            else st.text_input("Write me")  # some other widget that raises an exception
        ),
    ),
    (
        "plotly_chart",
        lambda: st.plotly_chart(px.line(pd.DataFrame()), on_select="rerun"),
    ),
    (
        "pydeck_chart",
        lambda: st.pydeck_chart(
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
                        df,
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
        ),
```
**File:** lib/tests/streamlit/element_mocks.py (L164-176)
```python
    ("header", lambda: st.header("Header")),
    ("title", lambda: st.title("Title")),
    ("subheader", lambda: st.subheader("Subheader")),
    ("caption", lambda: st.caption("Caption")),
    ("badge", lambda: st.badge("Badge")),
    ("divider", lambda: st.divider()),
    ("space", lambda: st.space()),
    ("text", lambda: st.text("Hello")),
    ("code", lambda: st.code("Hello")),
    ("html", lambda: st.html("Hello")),
    ("latex", lambda: st.latex("Hello")),
    ("markdown", lambda: st.markdown("Hello")),
    ("write", lambda: st.write("Hello")),
```
**File:** lib/tests/streamlit/element_mocks.py (L179-189)
```python
    ("error", lambda: st.error("Hello")),
    ("info", lambda: st.info("Hello")),
    ("success", lambda: st.success("Hello")),
    ("warning", lambda: st.warning("Hello")),
    ("exception", lambda: st.exception(Exception("Hello"))),
    # progress
    ("spinner", lambda: st.spinner("Hello")),
    ("toast", lambda: st.toast("Hello")),
    ("progress", lambda: st.progress(0.5)),
    ("balloons", lambda: st.balloons()),
    ("snow", lambda: st.snow()),
```
**File:** lib/tests/streamlit/element_mocks.py (L191-201)
```python
    ("audio", lambda: st.audio(b"")),
    ("video", lambda: st.video(b"")),
    (
        "image",
        lambda: st.image("https://streamlit.io/images/brand/streamlit-mark-color.png"),
    ),
    (
        "logo",
        lambda: st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png"),
    ),
    ("pdf", lambda: st.pdf(b"%PDF-1.4")),  # Minimal PDF bytes
```
**File:** lib/tests/streamlit/element_mocks.py (L208-247)
```python
    ("line_chart", lambda: st.line_chart(_CHART_DATA)),
    ("area_chart", lambda: st.area_chart(_CHART_DATA)),
    ("bar_chart", lambda: st.bar_chart(_CHART_DATA)),
    ("scatter_chart", lambda: st.scatter_chart(_CHART_DATA)),
    (
        "altair_chart",
        lambda: (
            st.altair_chart(alt.Chart().mark_bar(), on_select="ignore")
            # altair with 'on_select' only works for versions >= 5.0.0
            if is_altair_version_less_than("5.0.0") is False
            else st.write("")
        ),
    ),
    (
        "vega_lite_chart",
        lambda: (
            st.vega_lite_chart({"mark": "rect"}, on_select="ignore")
            # altair with 'on_select' only works for versions >= 5.0.0
            if is_altair_version_less_than("5.0.0") is False
            else st.write("")
        ),
    ),
    (
        "plotly_chart",
        lambda: st.plotly_chart(px.line(_CHART_DATA), on_select="ignore"),
    ),
    ("pydeck_chart", lambda: st.pydeck_chart(pdk.Deck())),
    (
        "map",
        lambda: st.map(pd.DataFrame({"lat": [1, 2, 3], "lon": [3, 2, 1]})),
    ),
    (
        "graphviz_chart",
        lambda: st.graphviz_chart("""
    digraph {
        run -> intr
    }
    """),
    ),
    ("pyplot", lambda: st.pyplot(plt.figure())),
```
**File:** lib/tests/streamlit/element_mocks.py (L256-258)
```python
    ("help", lambda: st.help("Hello")),
    ("echo", lambda: st.echo()),
    # other elements
```
**File:** e2e_playwright/mega_tester_app.py (L217-229)
```python
data = pd.DataFrame(np.random.randn(20, 3), columns=["a", "b", "c"])

"st.dataframe"
st.dataframe(data)

"st.dataframe with selections"
event_data = st.dataframe(
    data, on_select="rerun", selection_mode=["multi-row", "multi-column", "multi-cell"]
)
st.write("Your dataframe selection is", event_data["selection"])

"st.data_editor"
st.data_editor(data, num_rows="dynamic", disabled=disabled)
```
**File:** lib/streamlit/elements/layouts.py (L405-424)
```python
        **Example 1: Use context management**

        You can use the ``with`` statement to insert any element into a column:

        >>> import streamlit as st
        >>>
        >>> col1, col2, col3 = st.columns(3)
        >>>
        >>> with col1:
        ...     st.header("A cat")
        ...     st.image("https://static.streamlit.io/examples/cat.jpg")
        >>>
        >>> with col2:
        ...     st.header("A dog")
        ...     st.image("https://static.streamlit.io/examples/dog.jpg")
        >>>
        >>> with col3:
        ...     st.header("An owl")
        ...     st.image("https://static.streamlit.io/examples/owl.jpg")

```
**File:** e2e_playwright/widget_state.py (L25-31)
```python
default_input = "Input: "
if "btn_callback" not in st.session_state:
    st.session_state.btn_callback = default_input

st.write(st.session_state.btn_callback)
# reset to harden the test against reruns
st.session_state.btn_callback = default_input
```
**File:** e2e_playwright/hostframe_app.py (L41-43)
```python
with st.sidebar:
    st.write("Hello sidebar")

```
## Q2
把没有展示的部分，给我展示出来，再写一个例子
### Answer
我为你补充上一个 demo 未覆盖的 Streamlit 功能，包括数据编辑器、高级图表、缓存、对话、片段等，并整理为新的示例文件。

```python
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
st.write("编辑后的数据:", edited_df) streamlit:217-297 streamlit:860-941 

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
st.plotly_chart(fig_candlestick, theme="streamlit") streamlit:40-76 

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
) streamlit:129-159 streamlit:402-461 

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
    st.write("模型初始化完成:", model) streamlit:403-473 streamlit:308-367 

# ==================== 对话与聊天 ====================
st.header("4. 对话与聊天", divider="red")

# 聊天消息
with st.chat_message("user"):
    st.write("用户消息")

with st.chat_message("assistant"):
    st.write("助手回复")

# 聊天输入
if prompt := st.chat_input("输入消息..."):
    st.write(f"你输入了: {prompt}") streamlit:267-267 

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
        st.write("弹出框内容") streamlit:55-65 streamlit:268-273 

# ==================== 高级输入组件 ====================
st.header("6. 高级输入组件", divider="gray")

col1, col2 = st.columns(2)
with col1:
    st.color_picker("选择颜色", "#00f900")
    st.toggle("开关", value=True)
    st.pills("药丸", ["选项1", "选项2", "选项3"])
    st.segmented_control("分段控制", ["A", "B", "C"])

with col2:
    st.feedback("反馈")
    st.audio_input("录音")
    st.camera_input("拍照")
    st.file_uploader("上传文件", type=["csv", "xlsx"]) streamlit:57-89 

# ==================== 表单 ====================
st.header("7. 表单", divider="rainbow")

with st.form("my_form"):
    st.write("表单内容")
    text_input = st.text_input("文本输入")
    slider = st.slider("滑块", 0, 100, 50)
    submitted = st.form_submit_button("提交")
    if submitted:
        st.write(f"提交: {text_input}, {slider}") streamlit:271-271 

# ==================== 其他元素 ====================
st.header("8. 其他元素", divider="blue")

st.badge("徽章", icon=":material/home:", color="green")
st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png")
st.pdf(b"%PDF-1.4")  # 最小 PDF 字节
st.write_stream(["流式", "输出", "示例"])
st.page_link("app.py", label="页面链接", icon=":material/page:") streamlit:167-201 streamlit:259-261 

# ==================== 状态与连接 ====================
st.header("9. 状态与连接", divider="green")

st.write("查询参数:", st.query_params)
if "context" in dir(st):
    st.write("上下文:", st.context) streamlit:22-22 

# ==================== 多页应用 ====================
st.header("10. 多页应用", divider="orange")

if st.button("跳转到页面2"):
    st.switch_page("pages/02_page2.py") streamlit:24-28 
```

## 新增功能说明

- **数据编辑器**：支持动态行、列配置和多种数据类型 streamlit:217-297 
- **高级图表**：Plotly 主题支持、蜡烛图；Pydeck 地图与交互选择 streamlit:40-76 streamlit:129-159 
- **缓存**：`st.cache_data` 与 `st.cache_resource` 的完整参数示例 streamlit:403-473 
- **对话与聊天**：`st.chat_message` 与 `st.chat_input` streamlit:267-267 
- **片段与对话框**：`@st.fragment`、`st.dialog`、`st.popover` streamlit:55-65 
- **高级输入**：颜色选择器、开关、药丸选择、分段控制、反馈、录音、拍照 streamlit:57-89 
- **表单**：`st.form` 与 `st.form_submit_button` streamlit:271-271 
- **其他元素**：徽章、Logo、PDF、流式输出、页面链接 streamlit:167-201 
- **多页应用**：`st.switch_page` 页面跳转 streamlit:24-28 

运行方式：
```bash
streamlit run streamlit_extended_demo.py
```

## Notes
- 部分功能（如 `st.connection`、`st.context`）需要特定环境或配置才能完全演示
- PDF 示例使用最小字节，实际使用时可替换为真实 PDF 文件
- 录音和拍照功能需要用户授权
- 多页应用需要在 `pages/` 目录下创建对应页面文件

Wiki pages you might want to explore:
- [Backend API & DeltaGenerator (streamlit/streamlit)](/wiki/streamlit/streamlit#3.2)
### Citations
**File:** e2e_playwright/mega_tester_app.py (L217-297)
```python
data = pd.DataFrame(np.random.randn(20, 3), columns=["a", "b", "c"])

"st.dataframe"
st.dataframe(data)

"st.dataframe with selections"
event_data = st.dataframe(
    data, on_select="rerun", selection_mode=["multi-row", "multi-column", "multi-cell"]
)
st.write("Your dataframe selection is", event_data["selection"])

"st.data_editor"
st.data_editor(data, num_rows="dynamic", disabled=disabled)

"st.column_config"
data_df = pd.DataFrame(
    {
        "column": ["foo", "bar", "baz"],
        "text": ["foo", "bar", "baz"],
        "number": [1, 2, 3],
        "checkbox": [True, False, True],
        "selectbox": ["foo", "bar", "foo"],
        "datetime": pd.to_datetime(
            ["2021-01-01 00:00:00", "2021-01-02 00:00:00", "2021-01-03 00:00:00"]
        ),
        "date": pd.to_datetime(["2021-01-01", "2021-01-02", "2021-01-03"]),
        "time": pd.to_datetime(["00:00:00", "01:00:00", "02:00:00"]),
        "list": [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
        "link": [
            "https://streamlit.io",
            "https://streamlit.io",
            "https://streamlit.io",
        ],
        "image": [
            "https://picsum.photos/200/300",
            "https://picsum.photos/200/300",
            "https://picsum.photos/200/300",
        ],
        "area_chart": [[1, 2, 1], [2, 3, 1], [3, 1, 2]],
        "line_chart": [[1, 2, 1], [2, 3, 1], [3, 1, 2]],
        "bar_chart": [[1, 2, 1], [2, 3, 1], [3, 1, 2]],
        "progress": [0.1, 0.2, 0.3],
        "json": [
            {
                "foo": "bar",
            },
            {
                "numbers": [123, 4.56],
            },
            {
                "level1": {"level2": {"level3": {"a": "b"}}},
            },
        ],
    }
)

st.data_editor(
    data_df,
    column_config={
        "column": st.column_config.Column(
            "Column", help="A column tooltip", pinned=True
        ),
        "text": st.column_config.TextColumn("TextColumn"),
        "number": st.column_config.NumberColumn("NumberColumn"),
        "checkbox": st.column_config.CheckboxColumn("CheckboxColumn"),
        "selectbox": st.column_config.SelectboxColumn(
            "SelectboxColumn", options=["foo", "bar", "baz"]
        ),
        "datetime": st.column_config.DatetimeColumn("DatetimeColumn"),
        "date": st.column_config.DateColumn("DateColumn"),
        "time": st.column_config.TimeColumn("TimeColumn"),
        "list": st.column_config.ListColumn("ListColumn"),
        "link": st.column_config.LinkColumn("LinkColumn"),
        "image": st.column_config.ImageColumn("ImageColumn"),
        "area_chart": st.column_config.AreaChartColumn("AreaChartColumn"),
        "line_chart": st.column_config.LineChartColumn("LineChartColumn"),
        "bar_chart": st.column_config.BarChartColumn("BarChartColumn"),
        "progress": st.column_config.ProgressColumn("ProgressColumn"),
        "json": st.column_config.JsonColumn("JSONColumn"),
    },
)
```
**File:** lib/streamlit/elements/widgets/data_editor.py (L860-941)
```python
        >>>     [
        >>>         {"command": "st.selectbox", "rating": 4, "is_widget": True},
        >>>         {"command": "st.balloons", "rating": 5, "is_widget": False},
        >>>         {"command": "st.time_input", "rating": 3, "is_widget": True},
        >>>     ]
        >>> )
        >>> edited_df = st.data_editor(df)
        >>>
        >>> favorite_command = edited_df.loc[edited_df["rating"].idxmax()]["command"]
        >>> st.markdown(f"Your favorite command is **{favorite_command}** 🎈")

        .. output::
           https://doc-data-editor.streamlit.app/
           height: 350px

        **Example 2: Allowing users to add and delete rows**

        You can allow your users to add and delete rows by setting ``num_rows``
        to "dynamic":

        >>> import streamlit as st
        >>> import pandas as pd
        >>>
        >>> df = pd.DataFrame(
        >>>     [
        >>>         {"command": "st.selectbox", "rating": 4, "is_widget": True},
        >>>         {"command": "st.balloons", "rating": 5, "is_widget": False},
        >>>         {"command": "st.time_input", "rating": 3, "is_widget": True},
        >>>     ]
        >>> )
        >>> edited_df = st.data_editor(df, num_rows="dynamic")
        >>>
        >>> favorite_command = edited_df.loc[edited_df["rating"].idxmax()]["command"]
        >>> st.markdown(f"Your favorite command is **{favorite_command}** 🎈")

        .. output::
           https://doc-data-editor1.streamlit.app/
           height: 450px

        **Example 3: Data editor configuration**

        You can customize the data editor via ``column_config``, ``hide_index``,
        ``column_order``, or ``disabled``:

        >>> import pandas as pd
        >>> import streamlit as st
        >>>
        >>> df = pd.DataFrame(
        >>>     [
        >>>         {"command": "st.selectbox", "rating": 4, "is_widget": True},
        >>>         {"command": "st.balloons", "rating": 5, "is_widget": False},
        >>>         {"command": "st.time_input", "rating": 3, "is_widget": True},
        >>>     ]
        >>> )
        >>> edited_df = st.data_editor(
        >>>     df,
        >>>     column_config={
        >>>         "command": "Streamlit Command",
        >>>         "rating": st.column_config.NumberColumn(
        >>>             "Your rating",
        >>>             help="How much do you like this command (1-5)?",
        >>>             min_value=1,
        >>>             max_value=5,
        >>>             step=1,
        >>>             format="%d ⭐",
        >>>         ),
        >>>         "is_widget": "Widget ?",
        >>>     },
        >>>     disabled=["command", "is_widget"],
        >>>     hide_index=True,
        >>> )
        >>>
        >>> favorite_command = edited_df.loc[edited_df["rating"].idxmax()]["command"]
        >>> st.markdown(f"Your favorite command is **{favorite_command}** 🎈")


        .. output::
           https://doc-data-editor-config.streamlit.app/
           height: 350px

        """
        # Lazy-loaded import
```
**File:** e2e_playwright/st_plotly_chart.py (L40-76)
```python
# tests no streamlit theme plot
st.plotly_chart(fig_bubble, theme=None)

# Bubble Chart
# Tests Discrete coloring with streamlit theme
fig_bubble.update_layout(height=300, width=300)
st.plotly_chart(
    fig_bubble,
    theme="streamlit",
    # Also test custom toolbar modification:
    config={"modeBarButtonsToRemove": ["zoom"], "modeBarButtonsToAdd": ["drawline"]},
)

# Candlestick Chart
open_data_candlestick = [33.0, 33.3, 33.5, 33.0, 34.1]
high_data_candlestick = [33.1, 33.3, 33.6, 33.2, 34.8]
low_data_candlestick = [32.7, 32.7, 32.8, 32.6, 32.8]
close_data_candlestick = [33.0, 32.9, 33.3, 33.1, 33.1]
dates_candlestick = [
    datetime(year=2013, month=10, day=10),
    datetime(year=2013, month=11, day=10),
    datetime(year=2013, month=12, day=10),
    datetime(year=2014, month=1, day=10),
    datetime(year=2014, month=2, day=10),
]
fig_candlestick = go.Figure(
    data=[
        go.Candlestick(
            x=dates_candlestick,
            open=open_data_candlestick,
            high=high_data_candlestick,
            low=low_data_candlestick,
            close=close_data_candlestick,
        )
    ]
)
st.plotly_chart(fig_candlestick, theme="streamlit")
```
**File:** lib/tests/streamlit/element_mocks.py (L57-89)
```python
    ("checkbox", lambda: st.checkbox("Check me")),
    ("pills", lambda: st.pills("Some pills", ["a", "b", "c"])),
    (
        "segmented_control",
        lambda: st.segmented_control("Some segments", ["a", "b", "c"]),
    ),
    ("toggle", lambda: st.toggle("Toggle me")),
    # arrows
    ("data_editor", lambda: st.data_editor(pd.DataFrame())),
    ("dataframe", lambda: st.dataframe(pd.DataFrame(), on_select="rerun")),
    # other widgets
    ("color_picker", lambda: st.color_picker("Pick a color")),
    # media manager
    ("audio_input", lambda: st.audio_input("Record me")),
    ("camera_input", lambda: st.camera_input("Take a picture")),
    ("file_uploader", lambda: st.file_uploader("Upload me")),
    # selectors
    ("feedback", lambda: st.feedback()),
    ("multiselect", lambda: st.multiselect("Show me", ["a", "b", "c"])),
    ("number_input", lambda: st.number_input("Enter a number")),
    ("radio", lambda: st.radio("Choose me", ["a", "b", "c"])),
    ("slider", lambda: st.slider("Slide me")),
    ("selectbox", lambda: st.selectbox("Select me", ["a", "b", "c"])),
    ("select_slider", lambda: st.select_slider("Select me", ["a", "b", "c"])),
    # text_widgets
    ("text_area", lambda: st.text_area("Write me")),
    ("text_input", lambda: st.text_input("Write me")),
    ("chat_input", lambda: st.chat_input("Chat with me")),
    # time_widgets
    ("date_input", lambda: st.date_input("Pick a date")),
    ("datetime_input", lambda: st.datetime_input("Pick a date and time")),
    ("time_input", lambda: st.time_input("Pick a time")),
    # hybrid-widgets
```
**File:** lib/tests/streamlit/element_mocks.py (L129-159)
```python
    (
        "pydeck_chart",
        lambda: st.pydeck_chart(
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
                        df,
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
        ),
    ),
```
**File:** lib/tests/streamlit/element_mocks.py (L167-201)
```python
    ("caption", lambda: st.caption("Caption")),
    ("badge", lambda: st.badge("Badge")),
    ("divider", lambda: st.divider()),
    ("space", lambda: st.space()),
    ("text", lambda: st.text("Hello")),
    ("code", lambda: st.code("Hello")),
    ("html", lambda: st.html("Hello")),
    ("latex", lambda: st.latex("Hello")),
    ("markdown", lambda: st.markdown("Hello")),
    ("write", lambda: st.write("Hello")),
    ("write_stream", lambda: st.write_stream(["foo", "bar"])),
    # alerts
    ("error", lambda: st.error("Hello")),
    ("info", lambda: st.info("Hello")),
    ("success", lambda: st.success("Hello")),
    ("warning", lambda: st.warning("Hello")),
    ("exception", lambda: st.exception(Exception("Hello"))),
    # progress
    ("spinner", lambda: st.spinner("Hello")),
    ("toast", lambda: st.toast("Hello")),
    ("progress", lambda: st.progress(0.5)),
    ("balloons", lambda: st.balloons()),
    ("snow", lambda: st.snow()),
    # media
    ("audio", lambda: st.audio(b"")),
    ("video", lambda: st.video(b"")),
    (
        "image",
        lambda: st.image("https://streamlit.io/images/brand/streamlit-mark-color.png"),
    ),
    (
        "logo",
        lambda: st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png"),
    ),
    ("pdf", lambda: st.pdf(b"%PDF-1.4")),  # Minimal PDF bytes
```
**File:** lib/tests/streamlit/element_mocks.py (L259-261)
```python
    ("link_button", lambda: st.link_button("Link", "https://streamlit.io")),
    ("page_link", lambda: st.page_link("https://streamlit.io", label="Streamlit")),
]
```
**File:** lib/tests/streamlit/element_mocks.py (L267-267)
```python
    ("chat_message", lambda: st.chat_message("user")),
```
**File:** lib/tests/streamlit/element_mocks.py (L268-273)
```python
    ("popover", lambda: st.popover("Popover")),
    ("columns", lambda: st.columns(2)),
    ("status", lambda: st.status("Status")),
    ("form", lambda: st.form("Form")),
    ("empty", lambda: st.empty()),
    ("dialog", lambda: st.dialog("Dialog")),
```
**File:** lib/streamlit/elements/deck_gl_json_chart.py (L402-461)
```python
              the selection data as a dictionary.
            - A ``callable``: Streamlit will rerun the app and execute the callable
              as a callback function before the rest of the app. In this case,
              ``st.pydeck_chart`` will return the selection data as a
              dictionary.

            If ``on_select`` is not ``"ignore"``, all layers must have a
            declared ``id`` to keep the chart stateful across reruns.
        selection_mode : "single-object" or "multi-object"
            The selection mode of the chart. This can be one of the following:

            - ``"single-object"`` (default): Only one object can be selected at
              a time.
            - ``"multi-object"``: Multiple objects can be selected at a time.

        key : str
            An optional string to use for giving this element a stable
            identity. If ``key`` is ``None`` (default), this element's identity
            will be determined based on the values of the other parameters.

            Additionally, if selections are activated and ``key`` is provided,
            Streamlit will register the key in Session State to store the
            selection state. The selection state is read-only.

        Returns
        -------
        element or dict
            If ``on_select`` is ``"ignore"`` (default), this command returns an
            internal placeholder for the chart element. Otherwise, this method
            returns a dictionary-like object that supports both key and
            attribute notation. The attributes are described by the
            ``PydeckState`` dictionary schema.

        Example
        -------
        Here's a chart using a HexagonLayer and a ScatterplotLayer. It uses either the
        light or dark map style, based on which Streamlit theme is currently active:

        >>> import pandas as pd
        >>> import pydeck as pdk
        >>> import streamlit as st
        >>> from numpy.random import default_rng as rng
        >>>
        >>> df = pd.DataFrame(
        ...     rng(0).standard_normal((1000, 2)) / [50, 50] + [37.76, -122.4],
        ...     columns=["lat", "lon"],
        ... )
        >>>
        >>> st.pydeck_chart(
        ...     pdk.Deck(
        ...         map_style=None,  # Use Streamlit theme to pick map style
        ...         initial_view_state=pdk.ViewState(
        ...             latitude=37.76,
        ...             longitude=-122.4,
        ...             zoom=11,
        ...             pitch=50,
        ...         ),
        ...         layers=[
        ...             pdk.Layer(
        ...                 "HexagonLayer",
```
**File:** lib/streamlit/runtime/caching/cache_data_api.py (L403-473)
```python
    def _decorator(
        self,
        func: Callable[P, R] | None = None,
        *,
        ttl: float | timedelta | str | None,
        max_entries: int | None,
        show_spinner: bool | str,
        show_time: bool = False,
        persist: CachePersistType | bool,
        hash_funcs: HashFuncsDict | None = None,
    ) -> CachedFunc[P, R] | Callable[[Callable[P, R]], CachedFunc[P, R]]:
        """Decorator to cache functions that return data (e.g. dataframe transforms, database queries, ML inference).

        Cached objects are stored in "pickled" form, which means that the return
        value of a cached function must be pickleable. Each caller of the cached
        function gets its own copy of the cached data.

        You can clear a function's cache with ``func.clear()`` or clear the entire
        cache with ``st.cache_data.clear()``.

        A function's arguments must be hashable to cache it. If you have an
        unhashable argument (like a database connection) or an argument you
        want to exclude from caching, use an underscore prefix in the argument
        name. In this case, Streamlit will return a cached value when all other
        arguments match a previous function call. Alternatively, you can
        declare custom hashing functions with ``hash_funcs``.

        Cached values are available to all users of your app. If you need to
        save results that should only be accessible within a session, use
        `Session State
        <https://docs.streamlit.io/develop/concepts/architecture/session-state>`_
        instead. Within each user session, an ``@st.cache_data``-decorated
        function returns a *copy* of the cached return value (if the value is
        already cached). To cache shared global resources (singletons), use
        ``st.cache_resource`` instead. To learn more about caching, see
        `Caching overview
        <https://docs.streamlit.io/develop/concepts/architecture/caching>`_.

        .. note::
            Caching async functions is not supported. To upvote this feature,
            see GitHub issue `#8308
            <https://github.com/streamlit/streamlit/issues/8308>`_.

        Parameters
        ----------
        func : callable
            The function to cache. Streamlit hashes the function's source code.

        ttl : float, timedelta, str, or None
            The maximum time to keep an entry in the cache. Can be one of:

            - ``None`` if cache entries should never expire (default).
            - A number specifying the time in seconds.
            - A string specifying the time in a format supported by `Pandas's
              Timedelta constructor <https://pandas.pydata.org/docs/reference/api/pandas.Timedelta.html>`_,
              e.g. ``"1d"``, ``"1.5 days"``, or ``"1h23s"``.
            - A ``timedelta`` object from `Python's built-in datetime library
              <https://docs.python.org/3/library/datetime.html#timedelta-objects>`_,
              e.g. ``timedelta(days=1)``.

            Note that ``ttl`` will be ignored if ``persist="disk"`` or ``persist=True``.

        max_entries : int or None
            The maximum number of entries to keep in the cache, or None
            for an unbounded cache. When a new entry is added to a full cache,
            the oldest cached entry will be removed. Defaults to None.

        show_spinner : bool or str
            Enable the spinner. Default is True to show a spinner when there is
            a "cache miss" and the cached data is being created. If string,
            value of show_spinner param will be used for spinner text.
```
**File:** lib/streamlit/runtime/caching/cache_resource_api.py (L308-367)
```python
        """Decorator to cache functions that return global resources (e.g. database connections, ML models).

        Cached objects are shared across all users, sessions, and reruns. They
        must be thread-safe because they can be accessed from multiple threads
        concurrently. If thread safety is an issue, consider using ``st.session_state``
        to store resources per session instead.

        You can clear a function's cache with ``func.clear()`` or clear the entire
        cache with ``st.cache_resource.clear()``.

        A function's arguments must be hashable to cache it. If you have an
        unhashable argument (like a database connection) or an argument you
        want to exclude from caching, use an underscore prefix in the argument
        name. In this case, Streamlit will return a cached value when all other
        arguments match a previous function call. Alternatively, you can
        declare custom hashing functions with ``hash_funcs``.

        Cached values are available to all users of your app. If you need to
        save results that should only be accessible within a session, use
        `Session State
        <https://docs.streamlit.io/develop/concepts/architecture/session-state>`_
        instead. Within each user session, an ``@st.cache_resource``-decorated
        function returns the cached instance of the return value (if the value
        is already cached). Therefore, objects cached by ``st.cache_resource``
        act like singletons and can mutate. To cache data and return copies,
        use ``st.cache_data`` instead. To learn more about caching, see
        `Caching overview
        <https://docs.streamlit.io/develop/concepts/architecture/caching>`_.

        .. warning::
            Async objects are not officially supported in Streamlit. Caching
            async objects or objects that reference async objects may have
            unintended consequences. For example, Streamlit may close event
            loops in its normal operation and make the cached object raise an
            ``Event loop closed`` error.

            To upvote official ``asyncio`` support, see GitHub issue `#8488
            <https://github.com/streamlit/streamlit/issues/8488>`_. To upvote
            support for caching async functions, see GitHub issue `#8308
            <https://github.com/streamlit/streamlit/issues/8308>`_.

        Parameters
        ----------
        func : callable
            The function that creates the cached resource. Streamlit hashes the
            function's source code.

        ttl : float, timedelta, str, or None
            The maximum time to keep an entry in the cache. Can be one of:

            - ``None`` if cache entries should never expire (default).
            - A number specifying the time in seconds.
            - A string specifying the time in a format supported by `Pandas's
              Timedelta constructor <https://pandas.pydata.org/docs/reference/api/pandas.Timedelta.html>`_,
              e.g. ``"1d"``, ``"1.5 days"``, or ``"1h23s"``. Note that number strings
              without units are treated by Pandas as nanoseconds.
            - A ``timedelta`` object from `Python's built-in datetime library
              <https://docs.python.org/3/library/datetime.html#timedelta-objects>`_,
              e.g. ``timedelta(days=1)``.

```
**File:** e2e_playwright/forward_msg_cache.py (L55-65)
```python
@st.fragment
def my_fragment():
    st.button("Rerun fragment")
    with st.expander("Message in Fragment", expanded=False):
        st.markdown(
            "**Message in Fragment:** \n\n"
            + "\n\n".join(kb_message_size * [message_1kb]),
        )


my_fragment()
```
**File:** e2e_playwright/multipage_apps/mpa_basics.py (L22-22)
```python
st.write("Query Params:", st.query_params)
```
**File:** e2e_playwright/multipage_apps/mpa_basics.py (L24-28)
```python
if st.button("`pages/02_page2.py`"):
    st.switch_page("pages/02_page2.py")

if st.button("`pages/08_slow_page.py`"):
    st.switch_page(Path("pages/08_slow_page.py"))
```
## Q3
给我继续  把上述没有写、没有用的，全部再给我个例子用起来展示一下
### Answer
我为你整理了一个覆盖前两个 demo 未涉及的 Streamlit API 的完整示例，包含连接器、多页导航、上下文信息、执行控制、高级缓存、流式输出、所有列配置、动画与进度、配置选项等功能。

```python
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
    st.write("连接器创建失败（未配置）:", e) streamlit:268-270 

# ==================== 多页导航 ====================
st.header("2. 多页导航 (st.navigation)", divider="green")
def page_a():
    st.write("页面 A")
def page_b():
    st.write("页面 B")
pg = st.navigation([st.Page(page_a, title="A"), st.Page(page_b, title="B")])
pg.run() streamlit:30-35 

# ==================== 上下文信息 ====================
st.header("3. 上下文信息 (st.context)", divider="orange")
st.write("URL:", st.context.url)
st.write("是否嵌入:", st.context.is_embedded)
st.write("主题类型:", st.context.theme.type)
st.write("Cookies:", st.context.cookies)
st.write("Headers:", st.context.headers)
st.write("IP 地址:", st.context.ip_address) streamlit:48-54 

# ==================== 执行控制 ====================
st.header("4. 执行控制", divider="red")
if st.button("st.rerun"):
    st.rerun()
if st.button("st.stop"):
    st.stop()
    st.write("不会显示") streamlit:846-851 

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
st.write("缓存资源:", cached_resource()) streamlit:403-473 streamlit:308-367 

# ==================== 流式输出 ====================
st.header("6. 流式输出 (st.write_stream)", divider="gray")
def stream_generator():
    for i in range(5):
        yield f"块 {i}\n"
        time.sleep(0.3)

st.write_stream(stream_generator()) streamlit:177-177 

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
) streamlit:217-297 

# ==================== 动画与进度 ====================
st.header("8. 动画与进度", divider="blue")
if st.button("播放气球"):
    st.balloons()
if st.button("下雪"):
    st.snow()
bar = st.progress(0)
for i in range(100):
    bar.progress(i + 1)
    time.sleep(0.01) streamlit:188-189 streamlit:187-187 

# ==================== 配置选项 ====================
st.header("9. 配置选项 (st.get_option / st.set_option)", divider="green")
st.write("当前主题:", st.get_option("theme.base"))
if st.button("切换为暗色主题"):
    st.set_option("theme.base", "dark")
    st.rerun() streamlit:249-250 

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
dt = st.datetime_input("日期时间", value=datetime.datetime(2024, 1, 1, 10, 0))
t = st.time_input("时间", value=datetime.time(10, 0))
st.write(d, dt, t)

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
    st.write("收到:", msg) streamlit:57-89 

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
st.write("Bokeh 图表因依赖问题跳过") streamlit:221-247 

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
    st.write("完成") streamlit:263-273 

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
    st.exception(e) streamlit:256-258 streamlit:183-183 

# ==================== 更多链接与徽章 ====================
st.header("14. 更多链接与徽章", divider="rainbow")
st.link_button("访问 Streamlit", "https://streamlit.io", type="primary")
st.page_link("app.py", label="当前页面", icon=":material/home:")
st.badge("新", color="blue", icon=":material/new_releases:")
st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png", icon_image="https://streamlit.io/images/brand/streamlit-mark-color.png") streamlit:259-261 streamlit:168-168 

# ==================== 更多媒体 ====================
st.header("15. 更多媒体", divider="blue")
st.subheader("st.pdf（最小字节）")
st.pdf(b"%PDF-1.4")
st.subheader("st.audio / st.video（字节）")
st.audio(b"fake audio")
st.video(b"fake video") streamlit:201-201 streamlit:191-192 

# ==================== 更多表单 ====================
st.header("16. 更多表单", divider="green")
with st.form("clear_form", clear_on_submit=True):
    st.write("提交后清空")
    st.text_input("输入")
    st.form_submit_button("提交")
st.write("表单外") streamlit:271-271 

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
    st.datetime_input("侧边栏日期时间")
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
    st.pdf(b"%PDF-1.4")
    st.link_button("侧边栏链接", "https://streamlit.io")
    st.page_link("app.py", label="侧边栏页面链接")
    st.badge("侧边栏徽章")
    st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png")
    st.dataframe(pd.DataFrame({"A": [1, 2], "B": [3, 4]}))
    st.table(pd.DataFrame({"A": [1, 2], "B": [3, 4]}))
    st.write_stream(["侧边栏流式", "输出"])
    st.container()
    st.expander("侧边栏展开")
    st.columns(2)
    st.tabs(["

Wiki pages you might want to explore:
- [Backend API & DeltaGenerator (streamlit/streamlit)](/wiki/streamlit/streamlit#3.2)
```
### Citations
**File:** lib/streamlit/__init__.py (L249-250)
```python
get_option = _gather_metrics("get_option", _config.get_option)
set_option = _gather_metrics("set_option", _config.set_user_option)
```
**File:** lib/streamlit/__init__.py (L268-270)
```python
# Connection
connection = _connection

```
**File:** e2e_playwright/hostframe_app.py (L30-35)
```python
st.navigation(
    [
        st.Page(page2, title="02_App_Page_2", default=True),
        st.Page(page3, title="03_App_Page_3"),
    ]
)
```
**File:** e2e_playwright/hostframe_app.py (L48-54)
```python
with st.expander("Show URL"):
    st.write(f"Full url: {st.context.url}")

st.write("Is app embedded: ", st.context.is_embedded)

st.write(f"Theme type: {st.context.theme.type}")

```
**File:** e2e_playwright/mega_tester_app.py (L217-297)
```python
data = pd.DataFrame(np.random.randn(20, 3), columns=["a", "b", "c"])

"st.dataframe"
st.dataframe(data)

"st.dataframe with selections"
event_data = st.dataframe(
    data, on_select="rerun", selection_mode=["multi-row", "multi-column", "multi-cell"]
)
st.write("Your dataframe selection is", event_data["selection"])

"st.data_editor"
st.data_editor(data, num_rows="dynamic", disabled=disabled)

"st.column_config"
data_df = pd.DataFrame(
    {
        "column": ["foo", "bar", "baz"],
        "text": ["foo", "bar", "baz"],
        "number": [1, 2, 3],
        "checkbox": [True, False, True],
        "selectbox": ["foo", "bar", "foo"],
        "datetime": pd.to_datetime(
            ["2021-01-01 00:00:00", "2021-01-02 00:00:00", "2021-01-03 00:00:00"]
        ),
        "date": pd.to_datetime(["2021-01-01", "2021-01-02", "2021-01-03"]),
        "time": pd.to_datetime(["00:00:00", "01:00:00", "02:00:00"]),
        "list": [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
        "link": [
            "https://streamlit.io",
            "https://streamlit.io",
            "https://streamlit.io",
        ],
        "image": [
            "https://picsum.photos/200/300",
            "https://picsum.photos/200/300",
            "https://picsum.photos/200/300",
        ],
        "area_chart": [[1, 2, 1], [2, 3, 1], [3, 1, 2]],
        "line_chart": [[1, 2, 1], [2, 3, 1], [3, 1, 2]],
        "bar_chart": [[1, 2, 1], [2, 3, 1], [3, 1, 2]],
        "progress": [0.1, 0.2, 0.3],
        "json": [
            {
                "foo": "bar",
            },
            {
                "numbers": [123, 4.56],
            },
            {
                "level1": {"level2": {"level3": {"a": "b"}}},
            },
        ],
    }
)

st.data_editor(
    data_df,
    column_config={
        "column": st.column_config.Column(
            "Column", help="A column tooltip", pinned=True
        ),
        "text": st.column_config.TextColumn("TextColumn"),
        "number": st.column_config.NumberColumn("NumberColumn"),
        "checkbox": st.column_config.CheckboxColumn("CheckboxColumn"),
        "selectbox": st.column_config.SelectboxColumn(
            "SelectboxColumn", options=["foo", "bar", "baz"]
        ),
        "datetime": st.column_config.DatetimeColumn("DatetimeColumn"),
        "date": st.column_config.DateColumn("DateColumn"),
        "time": st.column_config.TimeColumn("TimeColumn"),
        "list": st.column_config.ListColumn("ListColumn"),
        "link": st.column_config.LinkColumn("LinkColumn"),
        "image": st.column_config.ImageColumn("ImageColumn"),
        "area_chart": st.column_config.AreaChartColumn("AreaChartColumn"),
        "line_chart": st.column_config.LineChartColumn("LineChartColumn"),
        "bar_chart": st.column_config.BarChartColumn("BarChartColumn"),
        "progress": st.column_config.ProgressColumn("ProgressColumn"),
        "json": st.column_config.JsonColumn("JSONColumn"),
    },
)
```
**File:** e2e_playwright/mega_tester_app.py (L846-851)
```python
if st.button("st.rerun"):
    st.rerun()

if st.button("st.stop"):
    st.stop()
    st.write("if you see this, st.stop does not work")  # type: ignore[unreachable]
```
**File:** lib/streamlit/runtime/caching/cache_data_api.py (L403-473)
```python
    def _decorator(
        self,
        func: Callable[P, R] | None = None,
        *,
        ttl: float | timedelta | str | None,
        max_entries: int | None,
        show_spinner: bool | str,
        show_time: bool = False,
        persist: CachePersistType | bool,
        hash_funcs: HashFuncsDict | None = None,
    ) -> CachedFunc[P, R] | Callable[[Callable[P, R]], CachedFunc[P, R]]:
        """Decorator to cache functions that return data (e.g. dataframe transforms, database queries, ML inference).

        Cached objects are stored in "pickled" form, which means that the return
        value of a cached function must be pickleable. Each caller of the cached
        function gets its own copy of the cached data.

        You can clear a function's cache with ``func.clear()`` or clear the entire
        cache with ``st.cache_data.clear()``.

        A function's arguments must be hashable to cache it. If you have an
        unhashable argument (like a database connection) or an argument you
        want to exclude from caching, use an underscore prefix in the argument
        name. In this case, Streamlit will return a cached value when all other
        arguments match a previous function call. Alternatively, you can
        declare custom hashing functions with ``hash_funcs``.

        Cached values are available to all users of your app. If you need to
        save results that should only be accessible within a session, use
        `Session State
        <https://docs.streamlit.io/develop/concepts/architecture/session-state>`_
        instead. Within each user session, an ``@st.cache_data``-decorated
        function returns a *copy* of the cached return value (if the value is
        already cached). To cache shared global resources (singletons), use
        ``st.cache_resource`` instead. To learn more about caching, see
        `Caching overview
        <https://docs.streamlit.io/develop/concepts/architecture/caching>`_.

        .. note::
            Caching async functions is not supported. To upvote this feature,
            see GitHub issue `#8308
            <https://github.com/streamlit/streamlit/issues/8308>`_.

        Parameters
        ----------
        func : callable
            The function to cache. Streamlit hashes the function's source code.

        ttl : float, timedelta, str, or None
            The maximum time to keep an entry in the cache. Can be one of:

            - ``None`` if cache entries should never expire (default).
            - A number specifying the time in seconds.
            - A string specifying the time in a format supported by `Pandas's
              Timedelta constructor <https://pandas.pydata.org/docs/reference/api/pandas.Timedelta.html>`_,
              e.g. ``"1d"``, ``"1.5 days"``, or ``"1h23s"``.
            - A ``timedelta`` object from `Python's built-in datetime library
              <https://docs.python.org/3/library/datetime.html#timedelta-objects>`_,
              e.g. ``timedelta(days=1)``.

            Note that ``ttl`` will be ignored if ``persist="disk"`` or ``persist=True``.

        max_entries : int or None
            The maximum number of entries to keep in the cache, or None
            for an unbounded cache. When a new entry is added to a full cache,
            the oldest cached entry will be removed. Defaults to None.

        show_spinner : bool or str
            Enable the spinner. Default is True to show a spinner when there is
            a "cache miss" and the cached data is being created. If string,
            value of show_spinner param will be used for spinner text.
```
**File:** lib/streamlit/runtime/caching/cache_resource_api.py (L308-367)
```python
        """Decorator to cache functions that return global resources (e.g. database connections, ML models).

        Cached objects are shared across all users, sessions, and reruns. They
        must be thread-safe because they can be accessed from multiple threads
        concurrently. If thread safety is an issue, consider using ``st.session_state``
        to store resources per session instead.

        You can clear a function's cache with ``func.clear()`` or clear the entire
        cache with ``st.cache_resource.clear()``.

        A function's arguments must be hashable to cache it. If you have an
        unhashable argument (like a database connection) or an argument you
        want to exclude from caching, use an underscore prefix in the argument
        name. In this case, Streamlit will return a cached value when all other
        arguments match a previous function call. Alternatively, you can
        declare custom hashing functions with ``hash_funcs``.

        Cached values are available to all users of your app. If you need to
        save results that should only be accessible within a session, use
        `Session State
        <https://docs.streamlit.io/develop/concepts/architecture/session-state>`_
        instead. Within each user session, an ``@st.cache_resource``-decorated
        function returns the cached instance of the return value (if the value
        is already cached). Therefore, objects cached by ``st.cache_resource``
        act like singletons and can mutate. To cache data and return copies,
        use ``st.cache_data`` instead. To learn more about caching, see
        `Caching overview
        <https://docs.streamlit.io/develop/concepts/architecture/caching>`_.

        .. warning::
            Async objects are not officially supported in Streamlit. Caching
            async objects or objects that reference async objects may have
            unintended consequences. For example, Streamlit may close event
            loops in its normal operation and make the cached object raise an
            ``Event loop closed`` error.

            To upvote official ``asyncio`` support, see GitHub issue `#8488
            <https://github.com/streamlit/streamlit/issues/8488>`_. To upvote
            support for caching async functions, see GitHub issue `#8308
            <https://github.com/streamlit/streamlit/issues/8308>`_.

        Parameters
        ----------
        func : callable
            The function that creates the cached resource. Streamlit hashes the
            function's source code.

        ttl : float, timedelta, str, or None
            The maximum time to keep an entry in the cache. Can be one of:

            - ``None`` if cache entries should never expire (default).
            - A number specifying the time in seconds.
            - A string specifying the time in a format supported by `Pandas's
              Timedelta constructor <https://pandas.pydata.org/docs/reference/api/pandas.Timedelta.html>`_,
              e.g. ``"1d"``, ``"1.5 days"``, or ``"1h23s"``. Note that number strings
              without units are treated by Pandas as nanoseconds.
            - A ``timedelta`` object from `Python's built-in datetime library
              <https://docs.python.org/3/library/datetime.html#timedelta-objects>`_,
              e.g. ``timedelta(days=1)``.

```
**File:** lib/tests/streamlit/element_mocks.py (L57-89)
```python
    ("checkbox", lambda: st.checkbox("Check me")),
    ("pills", lambda: st.pills("Some pills", ["a", "b", "c"])),
    (
        "segmented_control",
        lambda: st.segmented_control("Some segments", ["a", "b", "c"]),
    ),
    ("toggle", lambda: st.toggle("Toggle me")),
    # arrows
    ("data_editor", lambda: st.data_editor(pd.DataFrame())),
    ("dataframe", lambda: st.dataframe(pd.DataFrame(), on_select="rerun")),
    # other widgets
    ("color_picker", lambda: st.color_picker("Pick a color")),
    # media manager
    ("audio_input", lambda: st.audio_input("Record me")),
    ("camera_input", lambda: st.camera_input("Take a picture")),
    ("file_uploader", lambda: st.file_uploader("Upload me")),
    # selectors
    ("feedback", lambda: st.feedback()),
    ("multiselect", lambda: st.multiselect("Show me", ["a", "b", "c"])),
    ("number_input", lambda: st.number_input("Enter a number")),
    ("radio", lambda: st.radio("Choose me", ["a", "b", "c"])),
    ("slider", lambda: st.slider("Slide me")),
    ("selectbox", lambda: st.selectbox("Select me", ["a", "b", "c"])),
    ("select_slider", lambda: st.select_slider("Select me", ["a", "b", "c"])),
    # text_widgets
    ("text_area", lambda: st.text_area("Write me")),
    ("text_input", lambda: st.text_input("Write me")),
    ("chat_input", lambda: st.chat_input("Chat with me")),
    # time_widgets
    ("date_input", lambda: st.date_input("Pick a date")),
    ("datetime_input", lambda: st.datetime_input("Pick a date and time")),
    ("time_input", lambda: st.time_input("Pick a time")),
    # hybrid-widgets
```
**File:** lib/tests/streamlit/element_mocks.py (L168-168)
```python
    ("badge", lambda: st.badge("Badge")),
```
**File:** lib/tests/streamlit/element_mocks.py (L177-177)
```python
    ("write_stream", lambda: st.write_stream(["foo", "bar"])),
```
**File:** lib/tests/streamlit/element_mocks.py (L183-183)
```python
    ("exception", lambda: st.exception(Exception("Hello"))),
```
**File:** lib/tests/streamlit/element_mocks.py (L187-187)
```python
    ("progress", lambda: st.progress(0.5)),
```
**File:** lib/tests/streamlit/element_mocks.py (L188-189)
```python
    ("balloons", lambda: st.balloons()),
    ("snow", lambda: st.snow()),
```
**File:** lib/tests/streamlit/element_mocks.py (L191-192)
```python
    ("audio", lambda: st.audio(b"")),
    ("video", lambda: st.video(b"")),
```
**File:** lib/tests/streamlit/element_mocks.py (L201-201)
```python
    ("pdf", lambda: st.pdf(b"%PDF-1.4")),  # Minimal PDF bytes
```
**File:** lib/tests/streamlit/element_mocks.py (L221-247)
```python
    (
        "vega_lite_chart",
        lambda: (
            st.vega_lite_chart({"mark": "rect"}, on_select="ignore")
            # altair with 'on_select' only works for versions >= 5.0.0
            if is_altair_version_less_than("5.0.0") is False
            else st.write("")
        ),
    ),
    (
        "plotly_chart",
        lambda: st.plotly_chart(px.line(_CHART_DATA), on_select="ignore"),
    ),
    ("pydeck_chart", lambda: st.pydeck_chart(pdk.Deck())),
    (
        "map",
        lambda: st.map(pd.DataFrame({"lat": [1, 2, 3], "lon": [3, 2, 1]})),
    ),
    (
        "graphviz_chart",
        lambda: st.graphviz_chart("""
    digraph {
        run -> intr
    }
    """),
    ),
    ("pyplot", lambda: st.pyplot(plt.figure())),
```
**File:** lib/tests/streamlit/element_mocks.py (L256-258)
```python
    ("help", lambda: st.help("Hello")),
    ("echo", lambda: st.echo()),
    # other elements
```
**File:** lib/tests/streamlit/element_mocks.py (L259-261)
```python
    ("link_button", lambda: st.link_button("Link", "https://streamlit.io")),
    ("page_link", lambda: st.page_link("https://streamlit.io", label="Streamlit")),
]
```
**File:** lib/tests/streamlit/element_mocks.py (L263-273)
```python
CONTAINER_ELEMENTS: list[tuple[str, ELEMENT_PRODUCER]] = [
    ("container", lambda: st.container()),
    ("expander", lambda: st.expander("Expand me")),
    ("tabs", lambda: st.tabs(["Tab 1", "Tab 2"])),
    ("chat_message", lambda: st.chat_message("user")),
    ("popover", lambda: st.popover("Popover")),
    ("columns", lambda: st.columns(2)),
    ("status", lambda: st.status("Status")),
    ("form", lambda: st.form("Form")),
    ("empty", lambda: st.empty()),
    ("dialog", lambda: st.dialog("Dialog")),
```