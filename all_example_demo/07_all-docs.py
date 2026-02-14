"""
https://deepwiki.com/search/http_2b95d28d-e72e-4038-b979-03529d1100d5?mode=fast
"""
# streamlit_demo_all.py  
import streamlit as st  
import pandas as pd  
import numpy as np  
import time  
  
# 1 缓存示例：加载数据  
@st.cache_data  
def load_data():  
    np.random.seed(time.time_ns() % (2**32))
    return pd.DataFrame(np.random.randn(20, 3), columns=["A", "B", "C"])  
  
# 2 片段示例：局部刷新  
@st.fragment  
def fragment_chart():  
    st.subheader("片段图表（仅局部刷新）")  
    df = load_data()  
    st.line_chart(pd.DataFrame(np.random.randn(20, 3), columns=["A", "B", "C"])  )  
    if st.button("刷新片段"):  
        st.rerun()  

# 3 聊天页面  
def chat_page():  
    st.title("聊天示例")  
    if "messages" not in st.session_state:  
        st.session_state.messages = []  
    for msg in st.session_state.messages:  
        with st.chat_message(msg["role"]):  
            st.write(msg["content"])  
    prompt = st.chat_input("说点什么")  
    if prompt:  
        st.session_state.messages.append({"role": "user", "content": prompt})  
        with st.chat_message("user"):  
            st.write(prompt)  
        response = f"你说了：{prompt}"  
        st.session_state.messages.append({"role": "assistant", "content": response})  
        with st.chat_message("assistant"):  
            st.write(response)  
        with st.chat_message("tool"):  
            st.write(response)  
  
# 4 控件与布局页面  
def widgets_page():  
    st.title("控件与布局")  
    # 魔法写入  
    "这是用魔法直接写入的文本"  
    # st.write 写入  
    st.write("用 st.write 写入的 **粗体** 文本")  
    df = load_data()  
    st.write("数据框：", df)  

    # 布局  
    col1, col2, col3 = st.columns(3)  
    with col1:  
        st.button("按钮1")  
    with col2:  
        st.slider("滑块", 0, 100, 25)  
    with col3:  
        st.selectbox("选择", ["A", "B", "C"])  
  
    # 表单  
    with st.form("my_form"):  
        st.text_input("姓名")  
        st.number_input("年龄", 0, 120)  
        submitted = st.form_submit_button("提交")  
        if submitted:  
            st.success("表单已提交")  
  
    # 动态更新容器  
    placeholder = st.empty()  
    if st.button("开始计数"):  
        for i in range(5):  
            placeholder.write(f"计数：{i}")  
            time.sleep(5.5)  
        placeholder.empty()  
  
    # 侧边栏  
    with st.sidebar:  
        st.write("侧边栏内容")  
        st.checkbox("侧边栏复选框")  
  
    # 片段图表  
    fragment_chart()  
  
# 5 多页导航  
def main():  
    # 设置页面配置（主题相关）  
    st.set_page_config(page_title="Streamlit 综合演示", layout="wide")  
  
    # 定义页面  
    pages = [  
        st.Page(widgets_page, title="控件与布局", icon="🎛️"),  
        st.Page(chat_page, title="聊天", icon="💬"),  
    ]  
    pg = st.navigation(pages)  
    pg.run()  
  
if __name__ == "__main__":  
    main()