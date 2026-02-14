import streamlit as st
import pandas as pd

# -------------------------- 1. 渲染Markdown文本的对比 --------------------------
st.subheader("1. Markdown文本渲染对比")

# 定义一段带格式的Markdown文本
md_text = """
### 这是标题
- 列表项1
- 列表项2
**加粗文本** | *斜体文本*
[链接](https://streamlit.io)
"""

# 使用st.markdown渲染
st.markdown("📝 st.markdown 渲染结果：")
st.markdown(md_text)

# 使用st.write渲染（也能识别Markdown，但功能受限）
st.write("📝 st.write 渲染结果：")
st.write(md_text)

# -------------------------- 2. 输出不同数据类型的对比 --------------------------
st.subheader("2. 不同数据类型输出对比")

# 数字类型
st.markdown("#### 数字输出")
# st.markdown(123)  # ❌ 报错：st.markdown只接受字符串/字节类型
st.write("st.write 输出数字：", 123)  # ✅ 正常输出

# 列表/字典
st.markdown("#### 列表/字典输出")
data_list = [1, 2, 3]
data_dict = {"name": "张三", "age": 20}
# st.markdown(data_list)  # ❌ 报错
st.write("st.write 输出列表：", data_list)  # ✅ 格式化输出列表
st.write("st.write 输出字典：", data_dict)  # ✅ 格式化输出字典

# DataFrame
st.markdown("#### 表格输出")
df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
# st.markdown(df)  # ❌ 报错
st.write("st.write 输出DataFrame：", df)  # ✅ 渲染成交互式表格

# -------------------------- 3. Markdown高级选项对比 --------------------------
st.subheader("3. Markdown高级配置对比")

# 包含HTML的文本
html_text = "<div style='color: red; font-size: 20px;'>红色大字体文本</div>"

# st.markdown支持开启HTML渲染（默认关闭，需显式设置）
st.markdown("#### st.markdown 渲染HTML（开启unsafe_allow_html）：")
st.markdown(html_text, unsafe_allow_html=True)  # ✅ 渲染自定义HTML

# st.write不支持HTML配置，只能纯文本显示
st.markdown("#### st.write 渲染HTML：")
st.write(html_text)  # ❌ 只显示纯文本，不渲染HTML

