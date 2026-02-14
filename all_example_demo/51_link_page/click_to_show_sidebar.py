# click_to_show_sidebar.py  
import streamlit as st  
from streamlit_agraph import agraph, Node, Edge, Config  
  
st.title("组织架构（单击查看详情）")  
nodes = [  
    Node(id="cto", label="CTO"),  
    Node(id="cfo", label="CFO"),  
]  
edges = [Edge(source="cto", target="cfo")]  
config = Config(width=700, height=400)  
selected = agraph(nodes, edges, config)  
  
with st.sidebar:  
    st.header("节点详情")  
    if selected == "cto":  
        st.write("CTO 负责技术战略与研发管理。")  
    elif selected == "cfo":  
        st.write("CFO 负责财务与风控。")  
    else:  
        st.write("请单击节点查看详情。")