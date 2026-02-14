# single_page_with_query.py  
import streamlit as st  
from streamlit_agraph import agraph, Node, Edge, Config  
  
node_id = st.query_params.get("node", "")  
if node_id:  
    st.title(f"节点详情：{node_id}")  
    if node_id == "cto":  
        st.write("CTO 负责技术战略与研发管理。")  
    elif node_id == "cfo":  
        st.write("CFO 负责财务与风控。")  
    st.stop()  
  
st.title("组织架构")  
nodes = [  
    Node(id="cto", label="CTO", link=f"?node=cto"),  
    Node(id="cfo", label="CFO", link=f"?node=cfo"),  
]  
edges = [Edge(source="cto", target="cfo")]  
config = Config(width=700, height=400)  
agraph(nodes, edges, config)