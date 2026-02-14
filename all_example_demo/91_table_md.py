import re

def simple_md_newline_process(markdown_text: str) -> str:
    """
    极简版Markdown换行处理（精准匹配含分隔线的表格）：
    1. 全局替换所有\n为\n\n（实现普通文本换行）
    2. 仅恢复完整表格内的\n\n为\n（保护表格结构）
    """
    # 步骤1：全局替换所有换行符为双换行
    processed = markdown_text.replace("\n", "\n\n")
    
    # 步骤2：匹配包含分隔线的完整表格块，还原内部换行
    # 正则说明：匹配「表头行 + 分隔线行 + 表体行」的完整表格
    def restore_table_newlines(match):
        table_content = match.group(0)
        # 把表格内的双换行还原成单换行
        return table_content.replace("\n\n", "\n")
    
    # 完整表格正则：匹配 |表头| + |---| 分隔线 + 若干|表体| 行
    table_pattern = r"(\|.*?\|\n\n\|[-\s:|]+\|\n\n(?:\|.*?\|\n\n)*?\|.*?\|)"
    processed = re.sub(table_pattern, restore_table_newlines, processed, flags=re.DOTALL)
    
    return processed

# 测试调用
if __name__ == "__main__":
    test_md = """
这是普通文本第一行
这是普通文本第二行

| 左对齐 | 居中对齐 | 右对齐 |
|:------ |:-------: | ------:|
| 单元格1 | 单元格2 | 单元格3 |
| 换行的单元格
第二行内容 | 测试单元格 | 空值 |
    """
    result = simple_md_newline_process(test_md)
    print(result)