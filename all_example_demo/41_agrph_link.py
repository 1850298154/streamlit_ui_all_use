
"""
https://deepwiki.com/search/streamlit-streamlitdemo_d357d287-aeef-49fc-af30-51cf584f0185?mode=fast


streamlit-agraph 全功能演示
涵盖：基础图、交互配置、层次布局、分组、TripleStore、JSON 加载
运行：streamlit run agraph_full_demo.py
"""
import streamlit as st
import json
from streamlit_agraph import (
    agraph,
    Node,
    Edge,
    Config,
    ConfigBuilder,
    TripleStore,
    data,
)

st.set_page_config(layout="wide")
st.title("🔬 streamlit-agraph 全功能演示")

# # ---------------------------
# # 1. 基础图（带图片节点）
# # ---------------------------
# st.header("1️⃣ 基础图（带图片节点）")
# nodes_basic = [
#     Node(
#         id="Spiderman",
#         label="Peter Parker",
#         size=25,
#         shape="circularImage",
#         image="http://marvel-force-chart.surge.sh/marvel_force_chart_img/top_spiderman.png",
#         link="https://marvel.com/starlord",
#     ),
#     Node(
#         id="Captain_Marvel",
#         size=25,
#         shape="circularImage",
#         image="http://marvel-force-chart.surge.sh/marvel_force_chart_img/top_captainmarvel.png",
#         link="https://marvel.com/captainmarvel",
#     ),
# ]
# edges_basic = [
#     Edge(source="Captain_Marvel", target="Spiderman", label="friend_of")
# ]
# config_basic = Config(width=750, height=400, directed=True, physics=True)
# return_basic = agraph(nodes=nodes_basic, edges=edges_basic, config=config_basic)
# st.write("选中节点/边：", return_basic)

# # ---------------------------
# # 2. 交互式配置构建器（ConfigBuilder）
# # ---------------------------
# st.header("2️⃣ 交互式配置构建器（ConfigBuilder）")
# st.info("在左侧边栏调整配置，实时生效。")
# nodes_builder = [
#     Node(id="A", label="A", size=30, color="#97C2FC"),
#     Node(id="B", label="B", size=30, color="#FB7E81"),
#     Node(id="C", label="C", size=30, color="#7BE141"),
# ]
# edges_builder = [Edge(source="A", target="B"), Edge(source="B", target="C")]
# config_builder = ConfigBuilder(nodes=nodes_builder)
# config_built = config_builder.build()
# return_builder = agraph(nodes=nodes_builder, edges=edges_builder, config=config_built)
# st.write("选中节点/边：", return_builder)

# # ---------------------------
# # 3. 层次布局（Hierarchical）
# # ---------------------------
# st.header("3️⃣ 层次布局（Hierarchical）")
# nodes_hier = [
#     Node(id="root", label="Root", size=35, shape="box"),
#     Node(id="cto", label="CTO", size=30, group="tech"),
#     Node(id="cfo", label="CFO", size=30, group="finance"),
#     Node(id="dev_lead", label="Dev Lead", size=25, group="tech"),
#     Node(id="acc_lead", label="Acc Lead", size=25, group="finance"),
# ]
# edges_hier = [
#     Edge(source="cto", target="root", label="reports_to"),
#     Edge(source="cfo", target="root", label="reports_to"),
#     Edge(source="dev_lead", target="cto", label="reports_to"),
#     Edge(source="acc_lead", target="cfo", label="reports_to"),
# ]
# config_hier = Config(
#     width=800,
#     height=500,
#     directed=True,
#     hierarchical=True,
#     physics=False,
#     levelSeparation=150,
#     nodeSpacing=120,
#     direction="UD",
#     sortMethod="directed",
#     groups={
#         "tech": {"color": "#97C2FC"},
#         "finance": {"color": "#FB7E81"},
#     },
# )
# return_hier = agraph(nodes=nodes_hier, edges=edges_hier, config=config_hier)
# st.write("选中节点/边：", return_hier)

# # ---------------------------
# # 4. TripleStore 语义图
# # ---------------------------
# st.header("4️⃣ TripleStore 语义图")
# store = TripleStore()
# store.add_triple("Albert Einstein", "developed", "Theory of Relativity")
# store.add_triple("Theory of Relativity", "published in", "1915")
# store.add_triple(
#     "Albert Einstein",
#     "won",
#     "Nobel Prize",
#     image="https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Einstein_1921_by_F_Schmutzer_-_restoration.jpg/1200px-Einstein_1921_by_F_Schmutzer_-_restoration.jpg",
# )
# nodes_triple = list(store.getNodes())
# edges_triple = list(store.getEdges())
# config_triple = Config(width=800, height=400, directed=True)
# return_triple = agraph(nodes=nodes_triple, edges=edges_triple, config=config_triple)
# st.write("选中节点/边：", return_triple)

# ---------------------------
# 5. 从 JSON 加载图数据（示例：marvel.json）
# ---------------------------
st.header("5️⃣ 从 JSON 加载图数据（示例：marvel.json）")
st.info("若本地无 marvel.json，可使用下方内联示例数据。")
# 内联示例数据（模拟 marvel.json 结构）
marvel_example = {
    "name": "Marvel Universe",
    "img": "https://example.com/marvel.png",
                    "link": "https://marvel.com/ironman",
    "children": [
        {
            "name": "Avengers",
            "children": [
                {
                    "hero": "Iron Man",
                    "link": "https://marvel.com/ironman",
                    "img": "https://example.com/ironman.png",
                },
                {
                    "hero": "Thor",
                    "link": "https://marvel.com/thor",
                    "img": "https://example.com/thor.png",
                },
            ],
        },
        {
            "name": "Guardians",
            "children": [
                {
                    "hero": "Star-Lord",
                    "link": "https://marvel.com/starlord",
                    "img": "https://example.com/starlord.png",
                }
            ],
        },
    ],
}

def load_from_inline(data_obj):
    nodes, edges = [], []
    root = data_obj
    nodes.append(
        Node(
            id=root["name"],
            # title=root["link"],
            title='http://localhost:8507/cto',

            # label=root["name"],
            # shape="circularImage",
            # # image=root["img"],
            # image="http://marvel-force-chart.surge.sh/marvel_force_chart_img/top_spiderman.png",
            # # link="https://marvel.com/starlord",
        )
    )
    # for sub in root["children"]:
    #     nodes.append(
    #         Node(
    #             id=sub["name"],
    #                 title=root["link"],
    #             # link=hero["link"],
    #             # link="https://marvel.com/starlord",
    #             # shape="circularImage",
    #             # # image=hero["img"],
    #             # image="http://marvel-force-chart.surge.sh/marvel_force_chart_img/top_spiderman.png",
    #             )
    #         )
    #     edges.append(Edge(source=sub["name"], target=root["name"], label="subgroup_of"))
    #     for hero in sub["children"]:
    #         nodes.append(
    #             Node(
    #                 id=hero["hero"],
    #                 title=hero["link"],
    #                 # link=hero["link"],
    #                 # link="https://marvel.com/starlord",
    #                 # shape="circularImage",
    #                 # # image=hero["img"],
    #                 # image="http://marvel-force-chart.surge.sh/marvel_force_chart_img/top_spiderman.png",
    #                 # group=sub["name"],
    #             )
    #         )
    #         edges.append(Edge(source=hero["hero"], target=sub["name"], label="belongs_to"))
    return nodes, edges

nodes_json, edges_json = load_from_inline(marvel_example)
config_json = Config(width=800, height=500, directed=True, physics=True)
return_json = agraph(nodes=nodes_json, edges=edges_json, config=config_json)
st.write("选中节点/边：", return_json)

# # ---------------------------
# # 6. 配置持久化（保存/加载 JSON）
# # ---------------------------
# st.header("6️⃣ 配置持久化（保存/加载 JSON）")
# if st.button("保存当前配置为 config.json"):
#     config_json.save("config.json")
#     st.success("已保存到 config.json")
# if st.button("从 config.json 加载配置"):
#     try:
#         cfg_loaded = Config(from_json="read.json")
#         st.success("加载成功，可重新渲染任意图以生效")
#     except Exception as e:
#         st.error(f"加载失败：{e}")

# # ---------------------------
# # 7. 完整最小示例（复制即用）
# # ---------------------------
# st.header("7️⃣ 完整最小示例（复制即用）")
# st.markdown("""
# ```python
# import streamlit as st
# from streamlit_agraph import agraph, Node, Edge, Config

# nodes = [Node(id="A", label="A"), Node(id="B", label="B")]
# edges = [Edge(source="A", target="B")]
# config = Config(width=500, height=400, directed=True)
# return_value = agraph(nodes, edges, config)
# st.write(return_value)
# ```
# """)

# # ---------------------------
# # 8. 常见问题与提示
# # ---------------------------
# st.header("8️⃣ 常见问题与提示")
# st.markdown(
#     """
# - **唯一节点 ID**：重复 ID 会触发警告，请确保唯一。
# - **层次与物理互斥**：开启 hierarchical 时会自动关闭 physics。
# - **分组着色**：在 Node 上设置 `group`，并在 Config 中定义 `groups` 字典。
# - **交互返回值**：agraph 返回用户点击的节点 ID 或边信息，可用于联动。
# - **图片节点**：使用 shape="circularImage" 并提供 image URL。
# """
# )

# # ---------------------------
# # 引用说明（代码依据）
# # ---------------------------
# st.header("📚 引用说明（代码依据）")
# st.markdown(
#     """
# - 基础图示例：README.md 基础用法与图片节点示例。
# - ConfigBuilder：config.py 中的 ConfigBuilder 类与交互式小部件。
# - 层次布局：config.py 中的 hierarchical 布局参数与 Config 类。
# - TripleStore：triplestore.py 中的 TripleStore 与 add_triple 方法。
# - JSON 加载：data.py 中的 load_graph_data 实现模式。
# - 配置持久化：config.py 中的 save 与 from_json 方法。
# """
# )


import streamlit as st  
  
def cto_page():  
    st.title("CTO")  
    st.write("这是 CTO 页面内容")  
  
cto = st.Page(cto_page, title="CTO", url_path="http://localhost:8507/cto")  
pg = st.navigation([cto])  
pg.run()


# from streamlit.components.v1 import declare_component  
  
# # 方式1：本地路径（绝对路径）  
# declare_component("agraph", path="http://localhost:8507/component/streamlit_agraph.agraph/cto")  
# declare_component("agraph", path="/absolute/path/to/streamlit_agraph")  
  
# # 方式2：远程URL  
# declare_component("agraph", url="http://localhost:8507/component/streamlit_agraph.agraph/cto")
# declare_component("agraph", url="http://your-component-server.com/streamlit_agraph/")