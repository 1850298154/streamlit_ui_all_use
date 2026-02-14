import streamlit as st  
from streamlit_explorer import DirPicker, FilePicker  
import os  
  
st.set_page_config(page_title="Streamlit Explorer 全接口演示", layout="wide")  
st.title("📁 Streamlit Explorer 全接口演示")  
  
# === DirPicker 接口演示 ===  
st.header("1. DirPicker - 文件夹选择器")  
st.markdown("**接口签名**: `DirPicker(key: str, start_path: str = None) -> str | None`")  
  
col1, col2 = st.columns(2)  
  
with col1:  
    st.subheader("基本用法（默认起始路径）")  
    folder1 = DirPicker(key="demo_folder1")  
    if folder1:  
        st.success(f"选中文件夹: {folder1}")  
        st.code(f"返回值类型: {type(folder1)}")  
  
with col2:  
    st.subheader("自定义起始路径")  
    folder2 = DirPicker(key="demo_folder2", start_path=os.path.expanduser("~"))  
    if folder2:  
        st.success(f"选中文件夹: {folder2}")  
  
# === FilePicker 接口演示 ===  
st.header("2. FilePicker - 文件选择器")  
st.markdown("**接口签名**: `FilePicker(key: str, start_path: str = None, file_extensions: list = None) -> str | None`")  
  
col3, col4 = st.columns(2)  
  
with col3:  
    st.subheader("基本用法（显示所有文件）")  
    file1 = FilePicker(key="demo_file1")  
    if file1:  
        st.success(f"选中文件: {file1}")  
        # 读取并显示文件内容  
        try:  
            with open(file1, 'r', encoding='utf-8') as f:  
                content = f.read()  
            st.text_area("文件内容预览:", content, height=200)  
        except Exception as e:  
            st.error(f"无法读取文件: {e}")  
  
with col4:  
    st.subheader("扩展名过滤 + 自定义起始路径")  
    file2 = FilePicker(  
        key="demo_file2",  
        start_path=os.path.expanduser("~"),  
        file_extensions=['.txt', '.md', '.py', '.json']  
    )  
    if file2:  
        st.success(f"选中文件: {file2}")  
        st.info(f"文件扩展名: {os.path.splitext(file2)[1]}")  
  
# === 多实例共存演示 ===  
st.header("3. 多实例共存（不同 key）")  
st.markdown("每个 picker 必须使用唯一的 key 参数")  
  
col5, col6, col7 = st.columns(3)  
  
with col5:  
    st.subheader("输入文件夹")  
    input_dir = DirPicker(key="pipeline_input")  
    if input_dir:  
        st.info(f"📥 {input_dir}")  
  
with col6:  
    st.subheader("输出文件夹")  
    output_dir = DirPicker(key="pipeline_output")  
    if output_dir:  
        st.info(f"📤 {output_dir}")  
  
with col7:  
    st.subheader("配置文件")  
    config_file = FilePicker(  
        key="pipeline_config",  
        file_extensions=['.json', '.yaml', '.yml']  
    )  
    if config_file:  
        st.info(f"⚙️ {config_file}")  
  
# === 实际应用场景演示 ===  
st.header("4. 实际应用场景：文件处理管道")  
if input_dir and output_dir and config_file:  
    st.subheader("管道配置")  
    st.json({  
        "input_directory": input_dir,  
        "output_directory": output_dir,  
        "config_file": config_file  
    })  
      
    if st.button("🚀 开始处理", type="primary"):  
        with st.spinner("处理中..."):  
            # 模拟处理过程  
            import time  
            time.sleep(2)  
        st.success("处理完成！")  
  
# === 接口总结 ===  
st.header("5. 接口使用总结")  
with st.expander("查看接口详情"):  
    st.markdown("""  
    ### DirPicker  
    - **必需参数**: `key` (str) - 唯一标识符  
    - **可选参数**: `start_path` (str) - 起始路径，默认为用户主目录  
    - **返回值**: 选中的文件夹路径 (str) 或 None  
      
    ### FilePicker  
    - **必需参数**: `key` (str) - 唯一标识符  
    - **可选参数**:   
      - `start_path` (str) - 起始路径，默认为用户主目录  
      - `file_extensions` (list) - 文件扩展名过滤列表（如 ['.txt', '.pdf']）  
    - **返回值**: 选中的文件路径 (str) 或 None  
    """)