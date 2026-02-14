


import matplotlib
import matplotlib.pyplot as plt
import platform

# ① 核心：设置无GUI后端（服务器/子线程/后台运行必配，避免GUI相关字体加载失败）
# 交互式环境（如Jupyter）可注释此行，或改为 'TkAgg'/'Qt5Agg'
matplotlib.use("Agg")  

# ② 系统适配：根据不同操作系统选择兼容的中文字体
system = platform.system()
if system == "Windows":
    # Windows 常用中文字体
    sans_font = ["SimHei", "Microsoft YaHei", "Arial Unicode MS"]
    mono_font = ["SimHei", "Microsoft YaHei Mono", "Consolas"]
    serif_font = ["SimSun", "Microsoft YaSerif"]
elif system == "Darwin":  # MacOS
    sans_font = ["PingFang SC", "Heiti SC", "Arial Unicode MS"]
    mono_font = ["Menlo", "PingFang SC", "Monaco"]
    serif_font = ["Songti SC", "STSong"]
else:  # Linux
    sans_font = ["WenQuanYi Zen Hei", "DejaVu Sans", "Noto Sans CJK SC"]
    mono_font = ["WenQuanYi Mono", "DejaVu Sans Mono", "Noto Sans Mono CJK SC"]
    serif_font = ["WenQuanYi Song", "Noto Serif CJK SC"]

# ③ 全局字体配置（覆盖所有字体族，解决不同文本场景乱码）
# 无衬线字体（标题、坐标轴、图例等核心场景）
plt.rcParams["font.sans-serif"] = sans_font
# 等宽字体（monospace 文本框/代码块场景）
plt.rcParams["font.monospace"] = mono_font
# 衬线字体（备用，部分特殊组件可能用到）
plt.rcParams["font.serif"] = serif_font
# 解决负号显示为方块的问题（必配）
plt.rcParams["axes.unicode_minus"] = False
# 可选：禁用字体缓存（避免缓存导致配置不生效）
matplotlib.rcParams['font.family'] = 'sans-serif'
# matplotlib.font_manager._rebuild()

# ④ Seaborn 兼容配置（如果使用 seaborn，避免其重置字体）
import seaborn as sns
sns.set(font='sans-serif')








import matplotlib

import matplotlib.pyplot as plt
import numpy as np
import os

def test_matplotlib_chinese_font():
    """测试 Matplotlib 中文配置是否生效（覆盖所有乱码场景）"""
    # 创建测试图（多子图布局，覆盖不同组件）
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('Matplotlib 中文配置测试 - 全场景验证', fontsize=18, fontweight='bold')

    # ========== 测试1：基础文本（标题、坐标轴、图例） ==========
    ax1 = axes[0, 0]
    x = np.linspace(-10, 10, 100)
    y = np.sin(x)
    ax1.plot(x, y, label='正弦曲线 - 负号测试：-5.2')
    ax1.set_title('基础文本测试（标题/图例/负号）', fontsize=14)
    ax1.set_xlabel('X轴标签：中文 + 数字 123', fontsize=12)
    ax1.set_ylabel('Y轴标签：正弦值（-1 ~ 1）', fontsize=12)
    ax1.legend(loc='upper right')
    ax1.grid(alpha=0.3)

    # ========== 测试2：等宽文本（monospace） ==========
    ax2 = axes[0, 1]
    ax2.axis('off')
    mono_text = """
    等宽文本测试（monospace）
    ┌─────────────┬──────────┐
    │ 算法名称    │ 耗时（秒）│
    ├─────────────┼──────────┤
    │ 贪心算法    │ 217.3    │
    │ 遗传算法    │ 181.5    │
    └─────────────┴──────────┘
    负号测试：-16.5%
    """
    ax2.text(0.1, 0.5, mono_text, fontsize=11, fontfamily='monospace',
             verticalalignment='center', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    ax2.set_title('等宽文本（monospace）测试', fontsize=14)

    # ========== 测试3：柱状图中文标注 ==========
    ax3 = axes[0, 2]
    categories = ['模拟退火', '蚁群算法', '遗传算法']
    values = [184.8, 191.5, 181.5]
    bars = ax3.bar(categories, values, color=['#66b3ff', '#ff99cc', '#99ff99'])
    # 标注数值（中文+数字）
    for bar, val in zip(bars, values):
        ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                 f'{val:.1f}秒', ha='center', fontsize=11)
    ax3.set_title('柱状图中文标注测试', fontsize=14)
    ax3.set_ylabel('耗时（秒）', fontsize=12)

    # ========== 测试4：雷达图中文刻度 ==========
    ax4 = axes[1, 0]
    # 切换为极坐标
    ax4 = plt.subplot(2, 3, 4, projection='polar')
    radar_categories = ['计算速度', '解质量', '全局搜索', '鲁棒性']
    N = len(radar_categories)
    angles = [n / N * 2 * np.pi for n in range(N)]
    angles += angles[:1]
    values = [5, 4, 3, 2]
    values += values[:1]
    ax4.plot(angles, values, 'o-', linewidth=2, label='遗传算法')
    ax4.set_xticks(angles[:-1])
    ax4.set_xticklabels(radar_categories, fontsize=11)
    ax4.set_title('雷达图中文刻度测试', fontsize=14, pad=20)
    ax4.legend()

    # ========== 测试5：3D图中文标签（可选） ==========
    ax5 = axes[1, 1]
    ax5 = plt.subplot(2, 3, 5, projection='3d')
    x = np.random.rand(10)
    y = np.random.rand(10)
    z = np.random.rand(10)
    ax5.scatter(x, y, z, c='r', marker='o')
    ax5.set_xlabel('X轴（3D）：随机值', fontsize=10)
    ax5.set_ylabel('Y轴（3D）：随机值', fontsize=10)
    ax5.set_zlabel('Z轴（3D）：随机值', fontsize=10)
    ax5.set_title('3D图中文标签测试', fontsize=14)

    # ========== 测试6：Seaborn 兼容（如果安装） ==========
    ax6 = axes[1, 2]
    try:
        import seaborn as sns
        sns_data = sns.load_dataset('tips')
        sns.barplot(x='day', y='total_bill', data=sns_data.head(10), ax=ax6)
        ax6.set_title('Seaborn 中文标题测试', fontsize=14)
        ax6.set_xlabel('星期（Seaborn兼容）', fontsize=12)
        ax6.set_ylabel('消费金额（元）', fontsize=12)
    except ImportError:
        ax6.text(0.2, 0.5, '未安装Seaborn，跳过测试', fontsize=12)
        ax6.set_title('Seaborn 兼容测试（未安装）', fontsize=14)

    # 保存测试图（验证保存时是否乱码）
    test_output_path = 'matplotlib_chinese_test.png'
    plt.tight_layout()
    plt.savefig(test_output_path, dpi=300, bbox_inches='tight')
    plt.close()

    # 验证结果
    if os.path.exists(test_output_path):
        file_size = os.path.getsize(test_output_path) / 1024
        print(f"✅ 测试图生成成功：{test_output_path}（大小：{file_size:.1f} KB）")
        print("🔍 验证标准：打开图片后，所有中文无方框/乱码、负号正常显示即为配置生效")
    else:
        print("❌ 测试图生成失败，请检查配置")

# 运行测试用例
if __name__ == "__main__":
    # 先执行前面的全场景配置，再运行测试
    test_matplotlib_chinese_font()