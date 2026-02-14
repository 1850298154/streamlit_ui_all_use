
from markdown_it import MarkdownIt
from markdown_it.tree import SyntaxTreeNode

def process_markdown_newlines(markdown_text: str) -> str:
    """
    处理Markdown文本中的换行：
    - 仅对普通段落（paragraph）内的\n替换为\n\n
    - 表格、列表、代码块等Markdown语法内的换行保持不变
    """
    # 初始化Markdown解析器
    md = MarkdownIt()
    # 解析Markdown生成AST语法树
    # root = md.parse(markdown_text)
    root = SyntaxTreeNode(md.parse(markdown_text))   
    _orig_lines = markdown_text.splitlines(keepends=True) 
    def _raw_node_text(node: SyntaxTreeNode) -> str:
        # 尝试用节点的 map （行范围）返回原始片段（保留所有原始标记和换行）
        if getattr(node, "map", None):
            start, end = node.map
            # map 中的 end 可能等于 start+1，切片安全
            return "".join(_orig_lines[start:end])
        # 回退：如果有 content 就返回 content（适配内联或叶子节点）
        if node.content is not None:
            return node.content
        # 否则拼接子节点的原始文本
        return "".join(_raw_node_text(ch) for ch in node.children or [])
    # 递归遍历AST节点，处理文本
    def traverse_node(node: SyntaxTreeNode, in_paragraph=False) -> str:
        # 需要跳过的节点类型（这些节点内的换行不处理）
        skip_node_types = {
            "table", "thead", "tbody", "tr", "td", "th",  # 表格相关
            "list", "list_item",                         # 列表相关
            "code_block", "fence",                       # 代码块相关
            "blockquote",                                # 块引用
            "heading"                                    # 标题
        }
        
        # 如果是需要跳过的节点，直接返回原有文本
        if node.type in skip_node_types:
            return _raw_node_text(node)
        # 如果当前节点是段落，标记其子节点在段落上下文中
        if node.type == "paragraph":
            in_paragraph = True
        # 如果是文本节点（普通段落内的文本），替换换行
        if node.type == "text":
            # 只替换普通文本的\n为\n\n
            txt = node.content or ""
            return txt.replace("\n", "\n\n") if in_paragraph else txt
        
        # 递归处理子节点
        processed_children = []
        for child in node.children or []:
            processed_children.append(traverse_node(child))
        
        # 文本节点：只有在段落上下文中才替换单个换行 -> 双换行
        if node.type == "text":
            txt = node.content or ""
            return txt.replace("\n", "\n\n") if in_paragraph else txt

        # 其他节点：递归处理子节点（传递 in_paragraph 标志）
        return "".join(traverse_node(ch, in_paragraph) for ch in node.children or [])

    # 处理整个AST树并返回结果
    return traverse_node(root)

# 测试用例
if __name__ == "__main__":
    # 测试文本：包含段落、列表、表格
    test_markdown = """
这是普通段落第一行\n这是普通段落第二行

- 列表项1\n列表项1的换行（不应该被替换）
- 列表项2

| 表头1 | 表头2 |
|-------|-------|
| 单元格1\n单元格1换行 | 单元格2 |

```python
print("代码块\n换行也不替换")
```
    """
    
    # 处理换行
    processed = process_markdown_newlines(test_markdown)
    print("处理后的Markdown：")
    print(processed)
