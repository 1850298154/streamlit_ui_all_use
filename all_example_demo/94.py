import matplotlib
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import os

# ========== 第一步：强制设置无GUI后端（必配） ==========
matplotlib.use("Agg")  # 服务器/后台运行必配，避免GUI字体加载问题

# ========== 第二步：强制加载本地SimHei字体文件（Windows专属） ==========
# SimHei（黑体）的绝对路径，Windows系统默认存在
font_path = "C:/Windows/Fonts/simhei.ttf"
if not os.path.exists(font_path):
    raise FileNotFoundError(f"❌ 未找到黑体字体文件：{font_path}，请检查系统字体是否完整")

# 创建字体属性对象，强制绑定字体文件
chinese_font_prop = fm.FontProperties(fname=font_path)
chinese_font_name = chinese_font_prop.get_name()

# ========== 第三步：彻底覆盖所有字体配置，禁止回退到Arial ==========
# 核心：将所有字体族都指向中文字体，杜绝回退
plt.rcParams.clear()  # 清空原有配置，避免冲突
plt.rcParams.update({
    # 全局字体族：强制使用无衬线字体（即我们的SimHei）
    'font.family': 'sans-serif',
    # 无衬线字体列表：只保留SimHei，不允许回退到其他字体
    'font.sans-serif': [chinese_font_name],
    # 等宽字体：也用SimHei，解决monospace文本乱码
    'font.monospace': [chinese_font_name],
    # 解决负号显示为方块
    'axes.unicode_minus': False,
    # 禁用字体缓存，确保配置立即生效
    # 'font.cache_path': os.path.join(os.getenv('TEMP'), 'matplotlib_font_cache'),
})

# ========== 第四步：清除旧字体缓存（关键） ==========
try:
    # 获取缓存目录并清除fontlist相关缓存
    cache_dir = fm.get_cachedir()
    for f in os.listdir(cache_dir):
        if f.startswith('fontlist') and os.path.isfile(os.path.join(cache_dir, f)):
            os.remove(os.path.join(cache_dir, f))
    print("✅ 已清除旧字体缓存，配置生效")
except Exception as e:
    print(f"ℹ️ 清除缓存警告（不影响核心）：{e}")

# ========== 验证：打印当前生效的字体 ==========
print(f"✅ 当前生效的中文字体：{chinese_font_name}")
print(f"✅ 字体文件路径：{font_path}")




def test_chinese_font():
    """测试中文配置是否真正生效"""
    # 创建测试图
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # 测试内容：包含中文、负号、等宽文本
    ax.plot([-1, 0, 1, 2], [3, 1, 4, 2], label='测试曲线：贪心算法 - 负号测试 -5.2')
    ax.set_title('Matplotlib 中文测试（Windows）：标题+坐标轴+图例', fontsize=16)
    ax.set_xlabel('X轴：中文标签 123（测试）', fontsize=12)
    ax.set_ylabel('Y轴：中文标签 -1 ~ 5（测试）', fontsize=12)
    
    # 测试等宽文本
    mono_text = """
    等宽文本测试：
    ┌───────────┬─────────┐
    │ 算法名称   │ 耗时(秒) │
    ├───────────┼─────────┤
    │ 遗传算法   │ 181.5   │
    │ 模拟退火   │ 184.8   │
    └───────────┴─────────┘
    """
    ax.text(0.1, 0.1, mono_text, fontsize=10, transform=ax.transAxes,
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    # 图例
    ax.legend(fontsize=12)
    ax.grid(alpha=0.3)
    
    # 保存图片
    test_path = "chinese_test_final.png"
    plt.tight_layout()
    plt.savefig(test_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    # 验证结果
    if os.path.exists(test_path):
        size = os.path.getsize(test_path) / 1024
        print(f"\n✅ 测试图生成成功：{test_path}（大小：{size:.1f} KB）")
        print("🔍 验证标准：打开图片后，所有中文无方框/乱码、负号正常显示即为配置生效")
    else:
        print("\n❌ 测试图生成失败，请检查配置")

# 运行测试
if __name__ == "__main__":
    test_chinese_font()