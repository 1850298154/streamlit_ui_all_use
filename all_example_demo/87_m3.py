
from markdown_it import MarkdownIt

md = MarkdownIt("commonmark")


def fix_newlines(md_text: str) -> str:
    tokens = md.parse(md_text)

    for i, tok in enumerate(tokens):
        # 只处理 paragraph
        if tok.type == "paragraph_open":
            inline = tokens[i + 1]

            if inline.type == "inline":
                for child in inline.children or []:
                    if child.type == "text":
                        child.content = child.content.replace("\n", "\n\n")

    # ⚠️ 注意：不要用 md.render()
    return md.renderer.render(tokens, md.options, {})
    return md.parse(tokens, md.options, {})


if __name__ == "__main__":
    text = """hello
world

| a | b |
|---|---|
| 1 | 2 |

- item1
- item2

```

code
block

```
"""

    print(fix_newlines(text))