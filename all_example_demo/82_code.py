code = "{\"tool_call_purpose\":\"分析数据并创建可视化图表\",\"python_code_snippet\":\"\\nimport pandas as pd\\nimport matplotlib.pyplot as plt\\nimport os\\n\\n# 读取数据\\nfile_path = r'D:\\\\zyt\\\\git_ln\\\\algo_agent\\\\wst\\\\0138_20260213_094943_415165\\\\upload_files\\\\test.csv'\\ndf = pd.read_csv(file_path)\\n\\n# 按年龄排序\\ndf_sorted = df.sort_values('age')\\nprint(\\\"按年龄排序后的数据:\\\")\\nprint(df_sorted)\\n\\n# 设置中文字体（避免中文乱码）\\nplt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']\\nplt.rcParams['axes.unicode_minus'] = False\\n\\n# 创建图表\\nfig, axes = plt.subplots(2, 2, figsize=(15, 12))\\nfig.suptitle('年龄与身高数据分析', fontsize=16, fontweight='bold')\\n\\n# 图1：散点图 + 趋势线\\nax1 = axes[0, 0]\\nax1.scatter(df_sorted['age'], df_sorted['high'], c='blue', s=100, alpha=0.7, edgecolors='black')\\nax1.plot(df_sorted['age'], df_sorted['high'], 'r--', alpha=0.5)\\nax1.set_xlabel('年龄 (岁)')\\nax1.set_ylabel('身高\\nax1.set_title('年龄与身高的关系（散点图）')\\nax1.grid(True, alpha=0.3)\\nfor i, row in df_sorted.iterrows():\\n    ax1.annotate(f'({int(row[\\\"age\\\"])}, {int(row[\\\"high\\\"])}', \\n                 xy=(row['age'], row['high']), \\n                 xytext=(5, 5), textcoords='offset points')\\n\\n# 图2：柱状图\\nax2 = axes[0, 1]\\nbars = ax2.bar(df_sorted['age'].astype(str), df_sorted['high'], \\n               color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'], \\n               edgecolor='black', linewidth=1.5)\\nax2.set_xlabel('年龄 (岁)')\\nax2.set_ylabel('身高\\nax2.set_title('不同年龄的身高（柱状图）')\\nax2.grid(True, alpha=0.3, axis='y')\\nfor bar, height in zip(bars, df_sorted['high']):\\n    ax2.text(bar.get_x() + bar.get_width()/2, height + 2, \\n             f'{int(height)}', ha='center', va='bottom', fontweight='bold')\\n\\n# 图3：折线图\\nax3 = axes[1, 0]\\nax3.plot(df_sorted['age'], df_sorted['high'], 'o-', linewidth=2, markersize=10, \\n         color='#E74C3C', markerfacecolor='#C0392B', markeredgecolor='black', markeredgewidth=2)\\nax3.set_xlabel('年龄 (岁)')\\nax3.set_ylabel('身高\\nax3.set_title('身高随年龄变化趋势（折线图）')\\nax3.grid(True, alpha=0.3)\\nfor i, row in df_sorted.iterrows():\\n    ax3.plot(row['age'], row['high'], 'o', markersize=10, \\n             color='#E74C3C', markerfacecolor='#C0392B', markeredgecolor='black')\\n\\n# 图4：统计信息图表\\nax4 = axes[1, 1]\\nlabels = ['最小值', '平均值', '最大值']\\nage_stats = [df['age'].min(), df['age'].mean(), df['age'].max()]\\nhigh_stats = [df['high'].min(), df['high'].mean(), df['high'].max()]\\n\\nx = range(len(labels))\\nwidth = 0.35\\n\\nbars1 = ax4.bar([i - width/2 for i in x], age_stats, width, \\n                label='年龄', color='#3498DB', edgecolor='black')\\nbars2 = ax4.bar([i + width/2 for i in x], high_stats, width, \\n                label='身高', color='#2ECC71', edgecolor='black')\\n\\nax4.set_xlabel('统计指标')\\nax4.set_ylabel('数值')\\nax4.set_title('数据统计信息')\\nax4.set_xticks(x)\\nax4.set_xticklabels(labels)\\nax4.legend()\\nax4.grid(True, alpha=0.3, axis='y')\\n\\n# 添加数值标签\\nfor bars in [bars1, bars2]:\\n    for bar in bars:\\n        height = bar.get_height()\\n        ax4.text(bar.get_x() + bar.get_width()/2, height,\\n                f'{height:.1f}', ha='center', va='bottom')\\n\\nplt.tight_layout()\\n\\n# 保存图片\\noutput_dir = r'D:\\\\zyt\\\\git_ln\\\\algo_agent\\\\wst\\\\0138_20260213_094943_415165\\\\upload_files'\\noutput_path = os.path.join(output_dir, 'test_analysis.png')\\nplt.savefig(output_path, dpi=300, bbox_inches='tight')\\nprint(f\\\"\\\\n图表已保存到: {output_path}\\\")\\n\\n# 显示图表\\nplt.show()\\n\\n# 输出分析结论\\nprint(\\\"\\\\n\\\" + \\\"=\\\"*50)\\nprint(\\\"数据分析结论:\\\")\\nprint(\\\"=\\\"*50)\\nprint(f\\\"1. 数据量: {len(df)} 条记录\\\")\\nprint(f\\\"2. 年龄范围: {df['age'].min()} - {df['age'].max()} 岁\\\")\\nprint(f\\\"3. 身高范围: {df['high'].min()} - {df['high'].max()} cm\\\")\\nprint(f\\\"4. 平均年龄: {df['age'].mean():.2f} 岁\\\")\\nprint(f\\\"5. 平均身高: {df['high'].mean():.2f} cm\\\")\\nprint(f\\\"6. 年龄与身高的相关性:\\\")\\ncorrelation = df['age'].corr(df['high'])\\nprint(f\\\"   相关系数: {correlation:.4f}\\\")\\nif correlation > 0.7:\\n    print(\\\"   结论: 年龄与身高呈强正相关（随着年龄增长，身高增加）\\\")\\nelif correlation > 0.3:\\n    print(\\\"   结论: 年龄与身高呈中等正相关\\\")\\nelse:\\n    print(\\\"   结论: 年龄与身高相关性较弱\\\")\\n\"}"


import streamlit as st
import json
x =  json.loads(code)
st.code(x['python_code_snippet'])

m = r"""
## 分析数据并创建可视化图表
1. ![alt text](data:image/webp;base64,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)
2. ![alt text](D:\zyt\git_ln\algo_agent\zfig\README\Figure_5.png)
3. ![alt text](D:\zyt\git_ln\algo_agent\zfig\README\Figure_5.png)
4. ![alt text](D:/zyt/git_ln/algo_agent/zfig/README/Figure_5.png)
5. ![alt text](C:\Users\zooos\Desktop\agent_swarm\static\Figure_5.png)
6. ![alt text](static\Figure_5.png)
# 7. alt text](/static/Figure_5.png)
8. ![alt text](static/Figure_5.png)
# 9. alt text](app/static/Figure_5.png)
10. alt text](/app/static/Figure_5.png)



"""
st.markdown(m, unsafe_allow_html=True)









import streamlit as st
import re



# 在 Streamlit 应用中显示 Markdown 内容，同时处理图片
def render_markdown_with_images(markdown_text):
    # 匹配 Markdown 图片语法 ![alt text](image_url)
    pattern = re.compile(r'!\[.*?\]\((.*?)\)')

    # 记录上一个位置
    last_pos = 0

    # 查找所有匹配项
    for match in pattern.finditer(markdown_text):
        # 显示上一个位置到匹配位置之间的文本
        st.markdown(markdown_text[last_pos:match.start()], unsafe_allow_html=True)

        # 显示图片
        img_url = match.group(1)
        st.image(img_url)

        # 更新上一个位置
        last_pos = match.end()

    # 显示剩余的文本
    st.markdown(markdown_text[last_pos:], unsafe_allow_html=True)

# 调用函数显示内容
render_markdown_with_images(m)




import streamlit as st
import base64
from pathlib import Path

# 定义函数：将本地图片转为Base64编码
def img_to_base64(img_path):
    img_bytes = Path(img_path).read_bytes()  # 读取图片二进制
    return base64.b64encode(img_bytes).decode()  # 转Base64字符串

# 你的Windows本地图片原路径（直接写，无需移动）
img_path = r"D:\zyt\git_ln\algo_agent\zfig\README\Figure_5.png"
img_base64 = img_to_base64(img_path)

# Markdown中嵌入Base64图片
md_content = f"""
# Base64方式加载图片
![年龄与身高分析图](data:image/png;base64,{img_base64})
"""
st.markdown(md_content, unsafe_allow_html=True)

code = """
import streamlit as st
st.write("Hello, Streamlit!")
"""

exec(code)