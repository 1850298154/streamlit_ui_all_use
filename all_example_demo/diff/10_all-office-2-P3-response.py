"""
[text](https://deepwiki.com/search/streamlit-streamlitdemo_56f458be-12d6-4e0b-8189-e6d505462559?mode=fast)
"""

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
    st.write("连接器创建失败（未配置）:", e) [1](#2-0) 

# ==================== 多页导航 ====================
st.header("2. 多页导航 (st.navigation)", divider="green")
def page_a():
    st.write("页面 A")
def page_b():
    st.write("页面 B")
pg = st.navigation([st.Page(page_a, title="A"), st.Page(page_b, title="B")])
pg.run() [2](#2-1) 

# ==================== 上下文信息 ====================
st.header("3. 上下文信息 (st.context)", divider="orange")
st.write("URL:", st.context.url)
st.write("是否嵌入:", st.context.is_embedded)
st.write("主题类型:", st.context.theme.type)
st.write("Cookies:", st.context.cookies)
st.write("Headers:", st.context.headers)
st.write("IP 地址:", st.context.ip_address) [3](#2-2) 

# ==================== 执行控制 ====================
st.header("4. 执行控制", divider="red")
if st.button("st.rerun"):
    st.rerun()
if st.button("st.stop"):
    st.stop()
    st.write("不会显示") [4](#2-3) 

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
st.write("缓存资源:", cached_resource()) [5](#2-4) [6](#2-5) 

# ==================== 流式输出 ====================
st.header("6. 流式输出 (st.write_stream)", divider="gray")
def stream_generator():
    for i in range(5):
        yield f"块 {i}\n"
        time.sleep(0.3)

st.write_stream(stream_generator()) [7](#2-6) 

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
) [8](#2-7) 

# ==================== 动画与进度 ====================
st.header("8. 动画与进度", divider="blue")
if st.button("播放气球"):
    st.balloons()
if st.button("下雪"):
    st.snow()
bar = st.progress(0)
for i in range(100):
    bar.progress(i + 1)
    time.sleep(0.01) [9](#2-8) [10](#2-9) 

# ==================== 配置选项 ====================
st.header("9. 配置选项 (st.get_option / st.set_option)", divider="green")
st.write("当前主题:", st.get_option("theme.base"))
if st.button("切换为暗色主题"):
    st.set_option("theme.base", "dark")
    st.rerun() [11](#2-10) 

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
    st.write("收到:", msg) [12](#2-11) 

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
st.write("Bokeh 图表因依赖问题跳过") [13](#2-12) 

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
    st.write("完成") [14](#2-13) 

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
    st.exception(e) [15](#2-14) [16](#2-15) 

# ==================== 更多链接与徽章 ====================
st.header("14. 更多链接与徽章", divider="rainbow")
st.link_button("访问 Streamlit", "https://streamlit.io", type="primary")
st.page_link("app.py", label="当前页面", icon=":material/home:")
st.badge("新", color="blue", icon=":material/new_releases:")
st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png", icon_image="https://streamlit.io/images/brand/streamlit-mark-color.png") [17](#2-16) [18](#2-17) 

# ==================== 更多媒体 ====================
st.header("15. 更多媒体", divider="blue")
st.subheader("st.pdf（最小字节）")
st.pdf(b"%PDF-1.4")
st.subheader("st.audio / st.video（字节）")
st.audio(b"fake audio")
st.video(b"fake video") [19](#2-18) [20](#2-19) 

# ==================== 更多表单 ====================
st.header("16. 更多表单", divider="green")
with st.form("clear_form", clear_on_submit=True):
    st.write("提交后清空")
    st.text_input("输入")
    st.form_submit_button("提交")
st.write("表单外") [21](#2-20) 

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
