"""
https://deepwiki.com/search/streamlit-streamlitdemo_594ff214-29d1-475e-877b-5369df8ea78a?mode=fast
"""

# streamlit_mock_demo.py  
import streamlit as st  
import time  
import random  
from itertools import cycle  
  
# === 侧边栏：模拟配置 ===  
with st.sidebar:  
    st.markdown("### 模拟配置")  
    enable_stream = st.checkbox("启用流式输出", value=True)  
    mock_delay = st.slider("模拟延迟（秒）", 0.0, 2.0, 0.5)  
    st.markdown("---")  
    st.markdown("[View source code](https://github.com/streamlit/llm-examples)")  
  
# === 页面标题 ===  
st.title("🎈 Streamlit 纯模拟 Demo")  
st.caption("不依赖任何大模型，纯前端模拟所有功能")  
  
# === 1. 基础文本与信息展示 ===  
st.subheader("1. 基础文本与信息")  
st.info("这是 st.info 示例")  
st.success("这是 st.success 示例")  
st.warning("这是 st.warning 示例")  
st.error("这是 st.error 示例")  
st.write("### 这是 st.write 的 Markdown 示例")  
st.markdown("**这是 st.markdown 示例**")  
  
# === 2. 会话状态管理 ===  
st.subheader("2. 会话状态管理")  
if "counter" not in st.session_state:  
    st.session_state.counter = 0  
col1, col2 = st.columns(2)  
with col1:  
    if st.button("增加计数"):  
        st.session_state.counter += 1  
with col2:  
    if st.button("重置计数"):  
        st.session_state.counter = 0  
st.write(f"计数: {st.session_state.counter}")  
  
# === 3. 文件上传与文本输入 ===  
st.subheader("3. 文件上传与文本输入")  
uploaded_file = st.file_uploader("上传文章", 
                                #  type=("txt", "md", )
                                 )  
question = st.text_input(  
    "问一个问题",  
    placeholder="请输入问题",  
    disabled=not uploaded_file,  
)  
if uploaded_file and question:  
    article = uploaded_file.read().decode()  
    st.write("#### 文章内容预览")  
    st.text_area("Article", article[:500] + "...", height=200)  
    # 模拟回答  
    mock_answer = f"模拟回答：关于《{question}》，根据上传文件，答案是：{random.choice(['是的', '不是', '可能'])}。"  
    st.write("### 模拟答案")  
    st.write(mock_answer)  
  
# === 4. 表单提交 ===  
st.subheader("4. 表单提交")  
with st.form("my_form"):  
    text = st.text_area("输入文本", "默认提示文本")  
    submitted = st.form_submit_button("提交")  
    if submitted:  
        # 模拟生成响应  
        mock_response = f"模拟生成：{text[::-1]}"  # 简单反转文本作为模拟  
        st.info(mock_response)  
  
# === 5. 聊天界面（支持流式模拟） ===  
st.subheader("5. 聊天界面（支持流式模拟）")  
if "messages" not in st.session_state:  
    st.session_state.messages = [{"role": "assistant", "content": "你好！我是模拟助手，有什么可以帮您？"}]  
  
for msg in st.session_state.messages:  
    st.chat_message(msg["role"]).write(msg["content"])  
  
def mock_stream_response(text: str):  
    """模拟流式输出生成器"""  
    words = text.split()  
    for i, word in enumerate(words):  
        yield word + (" " if i < len(words) - 1 else "")  
        time.sleep(mock_delay)  
  
if prompt := st.chat_input("请输入消息"):  
    st.session_state.messages.append({"role": "user", "content": prompt})  
    st.chat_message("user").write(prompt)  
    # 模拟助手回复  
    mock_reply = f"模拟回复：您说“{prompt}”，我正在思考..."  + "123  \t" * 3
    if enable_stream:  
        with st.chat_message("assistant"):  
            my_list = ["Loading... "+str(i) + " " for i in range(10)]
            message_placeholder = st.empty()  
            full_response = ""  
            for chunk in mock_stream_response(mock_reply):  
                full_response += chunk  
                message_placeholder.markdown(full_response + "▌")  
            #     message_placeholder.json(my_list)
            # message_placeholder.markdown(full_response)  
            # message_placeholder.json(my_list) #会覆盖上面的
            with st.empty():
                chunk_cycle = cycle(["⣾", "⣷", "⣯", "⣟", "⣻", "⣽", "⣾"])
                for seconds in range(10):
                    st.json(my_list[:seconds])
                    st.markdown(my_list[:seconds])
                    st.markdown(f"Loading... {next(chunk_cycle)}")
                    st.write(f"⏳ {seconds} seconds have passed")
                    time.sleep(1)
                st.write(":material/check: 10 seconds over!")
            with st.empty():
                for seconds in range(10):
                    st.markdown(my_list[:seconds]) #显示json
            # st.button("Rerun")
        st.session_state.messages.append({"role": "assistant", "content": mock_reply})  
    else:  
        st.chat_message("assistant").write(mock_reply)  
        st.session_state.messages.append({"role": "assistant", "content": mock_reply})  
  
# === 6. 模拟反馈收集 ===  
st.subheader("6. 模拟用户反馈")  
if st.session_state.messages and st.session_state.messages[-1]["role"] == "assistant":  
    feedback = st.radio("您对这次回复满意吗？", ["👍", "👎"], horizontal=True)  
    if st.button("提交反馈"):  
        st.toast("模拟反馈已记录！", icon="📝")  
        st.write(f"反馈记录：{feedback} - 对话轮次 {len(st.session_state.messages)}")  
  
# === 7. 模拟搜索代理 ===  
st.subheader("7. 模拟搜索代理")  
if st.button("运行模拟搜索代理"):  
    with st.spinner("模拟搜索中..."):  
        time.sleep(mock_delay * 2)  
    mock_search_result = f"模拟搜索结果：关于“最新科技新闻”，找到 {random.randint(1, 10)} 条相关结果。"  
    st.write(mock_search_result)  
  
# === 8. 模拟 PromptTemplate ===  
st.subheader("8. 模拟 PromptTemplate")  
topic = st.text_input("输入博客主题")  
if topic:  
    mock_outline = f"# {topic}\n- 引言\n- 背景\n- 方法\n- 结论"  
    st.info(mock_outline)  
  
# === 9. 更多原生组件展示 ===  
st.subheader("9. 更多原生组件展示")  
col1, col2 = st.columns(2)  
with col1:  
    st.slider("滑块示例", 0, 100, 25)  
    st.selectbox("下拉框", ["选项A", "选项B", "选项C"])  
    st.multiselect("多选框", ["A", "B", "C", "D"])  
with col2:  
    st.date_input("日期选择")  
    st.time_input("时间选择")  
    st.color_picker("颜色选择")  
    st.checkbox("同意条款")  
  
st.subheader("10. 进度条与状态")  
progress = st.progress(0)  
for i in range(100):  
    time.sleep(0.01)  
    progress.progress(i + 1)  
st.success("完成！")  
  
st.subheader("11. 数据展示（模拟）")  
df_data = {  
    "列A": [1, 2, 3, 4],  
    "列B": ["a", "b", "c", "d"],  
}  
st.write("### 模拟表格")  
st.write(df_data)  
st.write("### 模拟图表（使用 st.line_chart）")  
chart_data = [random.randint(0, 100) for _ in range(10)]  
st.line_chart(chart_data)  
  
st.subheader("12. 折叠与展开")  
with st.expander("点击展开详细信息"):  
    st.write("这是折叠区域的内容。")  
    st.code("print('Hello, Streamlit!')")  
  
st.subheader("13. 分栏布局")  
col1, col2, col3 = st.columns(3)  
with col1:  
    st.metric("指标A", "123", "12%")  
with col2:  
    st.metric("指标B", "456", "-5%")  
with col3:  
    st.metric("指标C", "789", "8%")
