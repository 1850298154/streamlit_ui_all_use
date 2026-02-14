import streamlit as st  
  
# 初始化动态页面列表  
if "dynamic_pages" not in st.session_state:  
    st.session_state.dynamic_pages = []  
  
def make_new_page(page_id: int):  
    def page():  
        st.title(f"Dynamic Page {page_id}")  
        st.write(f"This is page {page_id}")  
    return page  
  
# 添加页面的按钮  
if st.button("Add a new page"):  
    new_id = len(st.session_state.dynamic_pages) + 1  
    st.session_state.dynamic_pages.append(  
        st.Page(make_new_page(new_id), title=f"Page {new_id}", url_path=f"page_{new_id}")  
    )  
    st.rerun()  
  
# 构建导航：默认页 + 动态页  
pages = [  
    st.Page(lambda: st.title("Home"), title="Home", url_path="home", default=True)  
] + st.session_state.dynamic_pages  
  
pg = st.navigation(pages)  
pg.run()