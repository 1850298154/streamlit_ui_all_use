import streamlit as st
from streamlit_agraph import Node, Edge, Config, agraph
import plotly.graph_objects as go
# import graphviz
import pandas as pd

st.sidebar.title("设置")
tab1, tab2, tab3 = st.tabs(["数据", "网络", "聊天"])

with tab1:
    st.title("数据仪表板")
    st.header("数据表格")
    st.dataframe(pd.DataFrame({"A": [1, 2], "B": [3, 4]}))
    st.divider()
    st.selectbox("选择:", ["选项1", "选项2"])
    st.slider("数值:", 0, 100, 50)

with tab2:
    st.markdown("### 代理网络")
    # with st.expander("Plotly图"):
    #     fig = go.Figure(data=go.Scatter(x=[1,2], y=[3,4]))
    #     st.plotly_chart(fig)
    with st.expander("Agraph"):
        agraph(nodes=[Node(id="a"), Node(id="b")], edges=[Edge(source="a", target="b")], config=Config(width=400))
    # g = graphviz.Digraph("G")
    # g.edge("A", "B")
    # st.graphviz_chart(g)

with tab3:
    st.json({"key": "value"})
    st.chat_message("user").write("你好")
    col1, col2 = st.columns(2)
    col1.button("确定")
    col2.button("取消")
    st.container().write("容器内容")

st.session_state.count = st.session_state.get("count", 0) + 1
st.caption(f"会话计数: {st.session_state.count}")
