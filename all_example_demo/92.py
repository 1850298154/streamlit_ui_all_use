import re

def simple_md_newline_process(markdown_text: str) -> str:
    """
    极简版：仅保护表格，普通文本换行正常替换，表格完全保留原样
    1. 先把完整表格替换成占位符（保护表格内所有换行）
    2. 普通文本的\n替换为\n\n
    3. 还原表格占位符（表格内容100%不变）
    """
    # 存储表格内容和占位符
    table_placeholder = "__TABLE_PLACEHOLDER__"
    tables = []
    temp_text = markdown_text

    # 步骤1：匹配所有完整表格（含表头、分隔线、表体），替换为占位符
    def capture_table(match):
        table_content = match.group(0)
        tables.append(table_content)
        return table_placeholder
    
    # 正则匹配完整表格（兼容各种对齐格式的分隔线）
    table_pattern = r"\|.*?\|\n\|[-\s:|]+\|\n(?:\|.*?\|\n?)*"
    temp_text = re.sub(table_pattern, capture_table, temp_text, flags=re.DOTALL)

    # 步骤2：替换普通文本的\n为\n\n
    temp_text = temp_text.replace("\n", "\n\n")

    # 步骤3：还原所有表格（表格内容完全不变）
    for table in tables:
        temp_text = temp_text.replace(table_placeholder, table, 1)

    return temp_text

# 测试调用（用你提供的示例文本）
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