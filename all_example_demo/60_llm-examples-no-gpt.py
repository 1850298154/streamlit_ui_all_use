"""
https://deepwiki.com/search/streamlit-streamlitdemo_594ff214-29d1-475e-877b-5369df8ea78a?mode=fast
"""


# streamlit_demo_all.py
import streamlit as st
import anthropic
from openai import OpenAI
from langchain.llms import OpenAI as LangChainOpenAI
from langchain.prompts import PromptTemplate
from langchain.agents import initialize_agent, AgentType
from langchain.callbacks import StreamlitCallbackHandler
from langchain.tools import DuckDuckGoSearchRun
from streamlit_feedback import streamlit_feedback
import trubrics

# === 侧边栏：API 密钥与链接 ===
with st.sidebar:
    openai_api_key = st.text_input("OpenAI API Key", key="openai_api_key", type="password")
    anthropic_api_key = st.text_input("Anthropic API Key", key="anthropic_api_key", type="password")
    st.markdown("[Get an OpenAI API key](https://platform.openai.com/account/api-keys)")
    st.markdown("[View source code](https://github.com/streamlit/llm-examples)")
    st.markdown("[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/streamlit/llm-examples?quickstart=1)")

# === 页面标题与说明 ===
st.title("🎈 Streamlit 全功能 Demo")
st.caption("基于 llm-examples 仓库的真实示例整合")

# === 1. 基础文本与信息展示 ===
st.subheader("1. 基础文本与信息")
st.info("这是 st.info 示例")
st.write("### 这是 st.write 的 Markdown 示例")
st.markdown("**这是 st.markdown 示例**")

# === 2. 会话状态管理 ===
st.subheader("2. 会话状态管理")
if "counter" not in st.session_state:
    st.session_state.counter = 0
if st.button("增加计数"):
    st.session_state.counter += 1
st.write(f"计数: {st.session_state.counter}")

# === 3. 文件上传与文本输入 ===
st.subheader("3. 文件上传与文本输入")
uploaded_file = st.file_uploader("上传文章", type=("txt", "md"))
question = st.text_input("问一个问题", placeholder="请输入问题", disabled=not uploaded_file)
if uploaded_file and question and anthropic_api_key:
    article = uploaded_file.read().decode()
    st.write("#### 文章内容预览")
    st.text_area("Article", article[:500] + "...", height=200)
    # 此处可调用 Anthropic API（见原示例）

# === 4. 表单提交 ===
st.subheader("4. 表单提交")
with st.form("my_form"):
    text = st.text_area("输入文本", "默认提示文本")
    submitted = st.form_submit_button("提交")
    if submitted:
        if openai_api_key:
            llm = LangChainOpenAI(temperature=0.7, openai_api_key=openai_api_key)
            response = llm(text)
            st.info(response)
        else:
            st.warning("请输入 OpenAI API Key")

# === 5. 聊天界面 ===
st.subheader("5. 聊天界面")
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "你好！有什么可以帮您？"}]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("请输入消息"):
    if not openai_api_key:
        st.info("请添加 OpenAI API Key 以继续。")
        st.stop()
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    client = OpenAI(api_key=openai_api_key)
    response = client.chat.completions.create(model="gpt-3.5-turbo", messages=st.session_state.messages)
    msg = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": msg})
    st.chat_message("assistant").write(msg)

# === 6. 反馈收集 ===
st.subheader("6. 用户反馈")
if st.session_state.messages and st.session_state.messages[-1]["role"] == "assistant":
    feedback = streamlit_feedback(
        feedback_type="thumbs",
        optional_text_label="[可选] 请提供解释",
        key=f"feedback_{len(st.session_state.messages)}",
    )
    if feedback and "TRUBRICS_EMAIL" in st.secrets:
        config = trubrics.init(email=st.secrets.TRUBRICS_EMAIL, password=st.secrets.TRUBRICS_PASSWORD)
        collection = trubrics.collect(component_name="default", model="gpt", response=feedback, metadata={"chat": st.session_state.messages})
        trubrics.save(config, collection)
        st.toast("反馈已记录！", icon="📝")

# === 7. LangChain 代理与搜索 ===
st.subheader("7. LangChain 代理与搜索")
if st.button("运行搜索代理"):
    if openai_api_key:
        llm = LangChainOpenAI(model_name="gpt-3.5-turbo", openai_api_key=openai_api_key, streaming=True)
        search = DuckDuckGoSearchRun(name="Search")
        search_agent = initialize_agent([search], llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, handle_parsing_errors=True)
        with st.chat_message("assistant"):
            st_cb = StreamlitCallbackHandler(st.container(), expand_new_thoughts=False)
            response = search_agent.run("最新科技新闻", callbacks=[st_cb])
            st.write(response)
    else:
        st.warning("请输入 OpenAI API Key")

# === 8. PromptTemplate 示例 ===
st.subheader("8. PromptTemplate 示例")
topic = st.text_input("输入博客主题")
if topic and openai_api_key:
    llm = LangChainOpenAI(model_name="text-davinci-003", openai_api_key=openai_api_key)
    template = "作为资深数据科学家，生成关于 {topic} 的博客大纲。"
    prompt = PromptTemplate(input_variables=["topic"], template=template)
    formatted = prompt.format(topic=topic)
    response = llm(formatted)
    st.info(response)
