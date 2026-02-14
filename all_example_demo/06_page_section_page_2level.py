# import streamlit as st  
  
# def page_home(): st.title("Home")  
# def page_dash(): st.title("Dashboard")  
# def page_reports(): st.title("Reports")  
# def page_settings(): st.title("Settings")  
# def page_users(): st.title("Users")  
  
# pages = {  
#     "General": [  
#         st.Page(page_home, title="Home", icon="🏠"),  
#         st.Page(page_dash, title="Dashboard", icon="📊"),  
#     ],  
#     "Admin": [  
#         st.Page(page_settings, title="Settings", icon="⚙️"),  
#         st.Page(page_users, title="Users", icon="👥"),  
#     ],  
#     "Reports": [  
#         st.Page(page_reports, title="Reports", icon="📄"),  
#     ],  
# }  
  
# pg = st.navigation(pages, position="sidebar")  
# pg.run()

import streamlit as st  
  
def page_a(): st.title("Page A")  
def page_b1(): st.title("Page B1")  
def page_b2(): st.title("Page B2")  
def page_b3_1(): st.title("Page B3-1")  
def page_c(): st.title("Page C")  
  
pages = {  
    "Section A": [  
        st.Page(page_a, title="Page A", icon="📄"),  
    ],  
    "Section B": [  
        st.Page(page_b1, title="→ B1", icon="📄"),  
        st.Page(page_b2, title="→ B2", icon="📄"),  
        st.Page(page_b3_1, title="  → B3-1", icon="📄"),  # 前导空格模拟三级  
    ],  
    "Section C": [  
        st.Page(page_c, title="Page C", icon="📄"),  
    ],  
}  
  
pg = st.navigation(pages, position="sidebar")  
pg.run()