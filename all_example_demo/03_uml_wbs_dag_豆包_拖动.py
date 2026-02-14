import streamlit as st
import json
import uuid

# ------------------------------
# 页面配置
# ------------------------------
st.set_page_config(
    page_title="UML 在线编辑器 - WBS & DAG",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📊 UML 在线编辑器（WBS / DAG）")
st.caption("支持：新增节点、删除节点、连线、拖拽、清空。仅实现核心结构编辑。")

# ------------------------------
# 初始化 session state
# ------------------------------
if "nodes" not in st.session_state:
    st.session_state.nodes = {}  # {id: {"label": "...", "type": "wbs/dag"}}
if "edges" not in st.session_state:
    st.session_state.edges = []  # [{"from": id, "to": id}]
if "mode" not in st.session_state:
    st.session_state.mode = "WBS"

# ------------------------------
# 侧边栏：模式选择 + 操作区
# ------------------------------
with st.sidebar:
    st.header("模式与操作")
    mode = st.radio("选择绘图模式", ["WBS 工作分解树", "DAG 有向无环图"],
                    index=0 if st.session_state.mode == "WBS" else 1)
    st.session_state.mode = "WBS" if mode == "WBS 工作分解树" else "DAG"

    st.subheader("节点操作")
    new_label = st.text_input("节点名称", value="任务/节点")
    if st.button("➕ 添加节点"):
        node_id = str(uuid.uuid4())[:8]
        st.session_state.nodes[node_id] = {
            "label": new_label,
            "type": st.session_state.mode.lower()
        }
        st.success(f"已添加：{new_label}")

    # 删除节点
    node_ids = list(st.session_state.nodes.keys())
    node_labels = [st.session_state.nodes[nid]["label"] for nid in node_ids]
    del_choice = st.selectbox("选择要删除的节点", options=node_ids,
                               format_func=lambda x: st.session_state.nodes[x]["label"])
    if st.button("🗑️ 删除选中节点"):
        if del_choice in st.session_state.nodes:
            del st.session_state.nodes[del_choice]
            # 同时删除相关边
            st.session_state.edges = [
                e for e in st.session_state.edges
                if e["from"] != del_choice and e["to"] != del_choice
            ]
            st.warning("节点已删除")

    # DAG 连线
    if st.session_state.mode == "DAG" and len(node_ids) >= 2:
        st.subheader("DAG 连线")
        from_node = st.selectbox("起点", node_ids, format_func=lambda x: st.session_state.nodes[x]["label"], key="from")
        to_node = st.selectbox("终点", node_ids, format_func=lambda x: st.session_state.nodes[x]["label"], key="to")
        if st.button("🔗 添加有向边"):
            if from_node != to_node:
                st.session_state.edges.append({"from": from_node, "to": to_node})
                st.success("连线已添加")
            else:
                st.error("不能连到自身")

    # 清空
    if st.button("🧹 清空全部"):
        st.session_state.nodes = {}
        st.session_state.edges = []
        st.info("已清空")

# ------------------------------
# 构造 vis-network 数据
# ------------------------------
def build_vis_data():
    nodes = []
    for nid, info in st.session_state.nodes.items():
        nodes.append({
            "id": nid,
            "label": info["label"],
            "shape": "box",
            "font": {"size": 14},
            "margin": 10
        })
    edges = []
    for e in st.session_state.edges:
        edges.append({
            "from": e["from"],
            "to": e["to"],
            "arrows": "to",
            "smooth": {"type": "cubicBezier"}
        })
    return nodes, edges

vis_nodes, vis_edges = build_vis_data()

# ------------------------------
# 前端 HTML + vis-network 渲染
# ------------------------------
st.subheader(f"当前：{st.session_state.mode} 编辑器")


html_template = f"""
<link href="https://cdn.jsdelivr.net/npm/vis-network@9.1.2/dist/vis-network.min.css" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/vis-network@9.1.2/dist/vis-network.min.js"></script>
<div id="network" style="width:100%;height:580px;border:1px solid #ddd;background:#fafafa;"></div>
<div style="margin-top:8px;">
  <button id="exportBtn">导出 JSON</button>
  <button id="copyBtn">复制到剪贴板</button>
  <textarea id="exportArea" style="width:100%;height:120px;margin-top:8px;"></textarea>
</div>
<script>
    // 初始化数据
    const nodes = new vis.DataSet({json.dumps(vis_nodes)});
    const edges = new vis.DataSet({json.dumps(vis_edges)});
    const container = document.getElementById("network");
    const data = {{nodes, edges}};
    const options = {{
        physics: {{
            enabled: {"false" if st.session_state.mode=="WBS" else "true"},
            stabilization: true
        }},
        layout: {{
            hierarchical: {{
                enabled: {"true" if st.session_state.mode=="WBS" else "false"},
                direction: "UD",
                sortMethod: "directed"
            }}
        }},
        interaction: {{
            dragNodes: true,
            dragView: true,
            zoomView: true
        }},
        // 开启交互式编辑：可用鼠标新增/删除节点与连线
        manipulation: {{
            enabled: true,
            addNode: function (data, callback) {{
                const label = prompt('节点名称:', '新节点');
                if (label === null) {{ callback(null); return; }}
                data.label = label || '节点';
                data.id = Math.random().toString(36).substr(2,8);
                callback(data);
            }},
            addEdge: function (data, callback) {{
                if (data.from === data.to) {{
                    alert('不能连到自身');
                    callback(null);
                }} else {{
                    callback(data);
                }}
            }}
        }}
    }};
    const network = new vis.Network(container, data, options);

    // 双击画布空白处可快速新增节点（在光标位置）
    network.on("doubleClick", function(params) {{
        if ((params.nodes && params.nodes.length) || !params.pointer || !params.pointer.DOM) return;
        const id = Math.random().toString(36).substr(2,8);
        const label = prompt('节点名称:', '新节点');
        if (label === null) return;
        nodes.add({{id: id, label: label, x: params.pointer.DOM.x, y: params.pointer.DOM.y}});
    }});

    // 导出当前图结构到页面 textarea
    function exportData() {{
        const out = {{
            nodes: nodes.get().map(n => ({{id: n.id, label: n.label, x: n.x, y: n.y}})),
            edges: edges.get().map(e => ({{from: e.from, to: e.to}}))
        }};
        const txt = JSON.stringify(out, null, 2);
        document.getElementById('exportArea').value = txt;
        return txt;
    }}
    document.getElementById('exportBtn').onclick = exportData;

    // 复制到剪贴板
    document.getElementById('copyBtn').onclick = async function() {{
        const txt = exportData();
        try {{
            await navigator.clipboard.writeText(txt);
            alert('已复制到剪贴板');
        }} catch (e) {{
            alert('复制失败，请手动复制文本框内容');
        }}
    }};
</script>
"""


st.components.v1.html(html_template, height=670, scrolling=False)

# ------------------------------
# 结构导出（JSON / 文本）
# ------------------------------
st.subheader("结构导出")
col1, col2 = st.columns(2)
with col1:
    st.code(json.dumps({"nodes": st.session_state.nodes, "edges": st.session_state.edges},
                       indent=2, ensure_ascii=False), language="json")
with col2:
    st.markdown("**使用说明**")
    st.markdown("- WBS：自动树形布局，可拖拽")
    st.markdown("- DAG：物理力导向布局，可连线")
    st.markdown("- 节点可拖动，滚轮缩放")