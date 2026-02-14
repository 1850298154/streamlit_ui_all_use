"""
https://deepwiki.com/search/http_8db78f71-d952-42f9-a022-df6564a5bb61?mode=fast
"""
# demo.py  
import streamlit as st  
from pathlib import Path  
  
# ----------------------------------------------------------------------  
# 1. 共享组件（在入口文件定义，跨页面保持状态）  
# ----------------------------------------------------------------------  
st.sidebar.header("共享控件")  
st.sidebar.selectbox("全局选择", ["A", "B", "C"], key="global_select")  
st.sidebar.checkbox("全局开关", key="global_toggle")  
st.sidebar.write("当前查询参数:", st.query_params)  
  
# ----------------------------------------------------------------------  
# 2. 动态增页：使用 session_state 存储页面列表  
# ----------------------------------------------------------------------  
if "dynamic_pages" not in st.session_state:  
    st.session_state.dynamic_pages = []  
  
def make_dyn_page(pid: int):  
    def page():  
        st.title(f"动态页面 {pid}")  
        st.write(f"这是动态生成的页面 {pid}")  
        st.write("全局选择:", st.session_state.global_select)  
    return page  
  
if st.button("➕ 动态新增页面"):  
    new_id = len(st.session_state.dynamic_pages) + 1  
    st.session_state.dynamic_pages.append(  
        st.Page(make_dyn_page(new_id), title=f"动态页 {new_id}", url_path=f"dyn_{new_id}", icon="🧩")  
    )  
    st.rerun()  
  
# ----------------------------------------------------------------------  
# 3. 定义普通页面（函数或文件）  
# ----------------------------------------------------------------------  
def home():  
    st.title("首页")  
    st.write("这是首页，展示全局状态与跳转用法。")  
    st.write("全局选择:", st.session_state.global_select)  
    st.write("全局开关:", st.session_state.global_toggle)  
  
def dash():  
    st.title("仪表盘")  
    st.write("仪表盘内容")  
    st.write("查询参数:", st.query_params)  
  
def reports():  
    st.title("报表")  
    st.write("报表内容")  
  
def settings():  
    st.title("设置")  
    st.write("设置页面")  
  
def users():  
    st.title("用户管理")  
    st.write("用户管理页面")  
  
def about():  
    st.title("关于")  
    st.write("关于本应用")  
  
# ----------------------------------------------------------------------  
# 4. 使用 st.Page 自定义属性（title、icon、url_path、default）  
# ----------------------------------------------------------------------  
p_home = st.Page(home, title="首页", icon="🏠", url_path="home", default=True)  
p_dash = st.Page(dash, title="仪表盘", icon="📊", url_path="dash")  
p_reports = st.Page(reports, title="报表", icon="📄", url_path="reports")  
p_settings = st.Page(settings, title="设置", icon="⚙️", url_path="settings")  
p_users = st.Page(users, title="用户", icon="👥", url_path="users")  
p_about = st.Page(about, title="关于", icon="ℹ️", url_path="about")  
  
# ----------------------------------------------------------------------  
# 5. 分组（字典）实现“文件夹”式折叠导航  
# ----------------------------------------------------------------------  
pages_grouped = {  
    "通用": [p_home, p_dash],  
    "管理": [p_settings, p_users],  
    "报表": [p_reports],  
    "": [p_about],  # 空分组键表示根级显示  
}  
  
# ----------------------------------------------------------------------  
# 6. 动态增页与分组合并  
# ----------------------------------------------------------------------  
if st.session_state.dynamic_pages:  
    pages_grouped["动态"] = st.session_state.dynamic_pages  
  
# ----------------------------------------------------------------------  
# 7. 导航配置（位置、展开）  
# ----------------------------------------------------------------------  
nav_position = st.sidebar.selectbox("导航位置", ["sidebar", "top", "hidden"], key="nav_pos")  
expanded = st.sidebar.checkbox("默认展开导航", value=True, key="nav_exp")  
  
pg = st.navigation(pages_grouped, position=nav_position, expanded=expanded)  
pg.run()  
  
# ----------------------------------------------------------------------  
# 8. 页面跳转与传参示例（st.switch_page）  
# ----------------------------------------------------------------------  
st.subheader("页面跳转示例")  
col1, col2, col3 = st.columns(3)  
with col1:  
    if st.button("跳转到仪表盘"):  
        st.switch_page(p_dash)  
with col2:  
    if st.button("跳转到报表并传参"):  
        st.switch_page(p_reports)  
with col3:  
    if st.button("跳转到动态页1（如果存在）"):  
        if st.session_state.dynamic_pages:  
            st.switch_page(st.session_state.dynamic_pages[0])  
  
# ----------------------------------------------------------------------  
# 9. 页面链接示例（st.page_link）：内部、外部、图标、禁用、宽度、帮助  
# ----------------------------------------------------------------------  
st.subheader("页面链接示例")  
st.page_link(p_home, label="首页（内部）", icon="🏠")  
st.page_link(p_dash, label="仪表盘（内部）", icon="📊", help="跳转到仪表盘")  
st.page_link("https://streamlit.io", label="Streamlit 官网（外部）", icon="🌎")  
st.page_link(p_about, label="关于（禁用）", disabled=True)  
st.page_link(p_settings, label="设置（拉伸宽度）", use_container_width=True)  
  
# ----------------------------------------------------------------------  
# 10. 模拟多级树状结构（在 title 中使用符号缩进）  
# ----------------------------------------------------------------------  
st.subheader("模拟多级树状结构（仅视觉）")  
multi_level_pages = {  
    "产品": [  
        st.Page(lambda: st.title("产品总览"), title="产品总览", icon="📦"),  
        st.Page(lambda: st.title("硬件"), title="→ 硬件", icon="🔩"),  
        st.Page(lambda: st.title("传感器"), title="  → 传感器", icon="📡"),  
        st.Page(lambda: st.title("软件"), title="→ 软件", icon="💻"),  
        st.Page(lambda: st.title("固件"), title="  → 固件", icon="🔧"),  
    ],  
    "支持": [  
        st.Page(lambda: st.title("文档"), title="文档", icon="📚"),  
        st.Page(lambda: st.title("FAQ"), title="→ FAQ", icon="❓"),  
    ],  
}  
# 仅演示，不实际加入导航  
if st.checkbox("显示多级示例导航（仅演示）"):  
    st.json({k: [p.title for p in v] for k, v in multi_level_pages.items()})  
  
# ----------------------------------------------------------------------  
# 11. 查询参数读写示例  
# ----------------------------------------------------------------------  
st.subheader("查询参数读写")  
st.write("当前查询参数:", st.query_params)  
if st.button("设置查询参数 foo=bar"):  
    st.query_params["foo"] = "bar"  
    st.rerun()  
if st.button("清除所有查询参数"):  
    st.query_params.clear()  
    st.rerun()