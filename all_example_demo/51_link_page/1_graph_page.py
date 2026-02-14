# 1_graph_page.py  
import streamlit as st  
from streamlit_agraph import agraph, Node, Edge, Config  
  
st.set_page_config(page_title="组织架构图")  
st.title("组织架构")  
  
nodes = [  
    Node(id="cto", label="CTO", link="/Detail_Page?node=cto"),  
    Node(id="cfo", label="CFO", link="/Detail_Page?node=cfo"),  
]  
edges = [Edge(source="cto", target="cfo")]  
config = Config(width=700, height=400)  
agraph(nodes, edges, config)