# 2_detail_page.py  
import streamlit as st  
  
node_id = st.query_params.get("node", "")  
st.title(f"详情页：{node_id}")  
  
if node_id == "cto":  
    st.write("CTO 负责技术战略与研发管理。")  
elif node_id == "cfo":  
    st.write("CFO 负责财务与风控。")  
else:  
    st.write("未找到该节点信息。")