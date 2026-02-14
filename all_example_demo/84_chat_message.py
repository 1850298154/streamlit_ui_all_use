



import streamlit as st

# 页面标题
st.title("使用with的chat_message示例")

# 1. 用户消息（带with）
with st.chat_message("user"):
    st.write("你好！这是用户的消息")
    st.markdown("**这是加粗的用户消息**")
    st.code("print('用户发送的代码片段')")

# 2. 助手/AI消息（带with）
with st.chat_message("assistant"):
    st.write("你好！这是助手的回复")
    st.markdown("这是助手的多行回复：")
    st.write("- 第一点内容")
    st.write("- 第二点内容")





import streamlit as st

# 页面标题
st.title("不使用with的chat_message示例")

# 1. 直接调用chat_message（无with）
st.chat_message("user")  # 仅生成空的用户消息气泡
st.write("你好！这是用户的消息")  # 内容独立显示，不在气泡内
st.markdown("**这是加粗的用户消息**")  # 同样独立显示

# 2. 直接调用chat_message（无with）
st.chat_message("assistant")  # 仅生成空的助手消息气泡
st.write("你好！这是助手的回复")  # 内容独立显示




import streamlit as st

st.title("手动绑定的chat_message示例")

# 1. 用户消息（手动赋值）
user_msg = st.chat_message("user")
user_msg.write("你好！这是手动绑定的用户消息")
user_msg.markdown("**加粗内容**")

# 2. 助手消息（手动赋值）
assist_msg = st.chat_message("assistant")
assist_msg.write("这是手动绑定的助手回复")
