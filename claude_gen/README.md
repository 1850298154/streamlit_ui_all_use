# Multi-Agent Visualization

A Streamlit-based application for visualizing multi-agent systems.

## Features

- **Multiple Visualization Modes**: Graphviz, Interactive Network (AGraph), and Plotly
- **Flexible Workspace Views**: Collapsible panels, Chat flow, Table, and Markdown views
- **Real-time Updates**: Auto-refresh with configurable polling interval
- **DAG/Tree Visualization**: Display agent relationships as directed acyclic graphs
- **Complete Session Logs**: View all agent activities including LLM calls and tool invocations

## Installation

```bash
# Install dependencies with uv
uv venv
uv pip install -e .
```

## Running the Application

```bash
# Generate demo data (first time)
python -m src.data.demo_generator

# Run Streamlit app
streamlit run src/app.py
```

## Project Structure

```
game/
├── src/
│   ├── app.py              # Main Streamlit application
│   ├── config.py           # Application configuration
│   ├── state_manager.py    # Session state management
│   ├── models/             # Data models
│   ├── data/               # Data loading & demo generation
│   ├── visualizations/     # Visualization modules
│   ├── workspace/          # Workspace view modules
│   ├── ui/                 # UI components
│   └── utils/              # Utility functions
├── data/                   # JSON data files
└── tests/                  # Test files
```

## Running Tests

```bash
pytest tests/
```

## License

MIT
