import streamlit as st  
  
def home():  
    st.title("Home")  
    st.page_link("settings", label="Settings", icon="⚙️")  
  
def settings():  
    st.title("Settings")  
    st.write("Params:", st.query_params)  
  
pages = [  
    st.Page(home, title="Home", url_path="home", default=True),  
    st.Page("settings.py", title="Settings", url_path="settings"),  
]  
pg = st.navigation(pages, position="sidebar")  
pg.run()
"""
streamlit.errors.StreamlitAPIException: Unable to create Page. The file `settings.py` could not be found.

File "C:\Users\zooos\Desktop\agent_swarm\nav.py", line 13, in <module>
    st.Page("settings.py", title="Settings", url_path="settings"),
    ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
File "C:\Users\zooos\AppData\Roaming\Python\Python313\site-packages\streamlit\runtime\metrics_util.py", line 443, in wrapped_func
    result = non_optional_func(*args, **kwargs)
File "C:\Users\zooos\AppData\Roaming\Python\Python313\site-packages\streamlit\navigation\page.py", line 123, in Page
    return StreamlitPage(
        page, title=title, icon=icon, url_path=url_path, default=default
    )
File "C:\Users\zooos\AppData\Roaming\Python\Python313\site-packages\streamlit\navigation\page.py", line 186, in __init__
    raise StreamlitAPIException(
        f"Unable to create Page. The file `{page.name}` could not be found."
    )
"""