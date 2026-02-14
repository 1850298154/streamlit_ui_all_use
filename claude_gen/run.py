#!/usr/bin/env python
"""Launch script for the Multi-Agent Visualization application.

This script activates the virtual environment and runs the Streamlit app.
"""

import os
import sys
import subprocess
from pathlib import Path

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent
VENV_DIR = PROJECT_ROOT / ".venv"
PYTHON_EXE = VENV_DIR / "Scripts" / "python.exe"
STREAMLIT_CMD = [str(PYTHON_EXE), "-m", "streamlit", "run", "src/app.py"]


def main():
    """Main entry point."""
    # Check if virtual environment exists
    if not PYTHON_EXE.exists():
        print("Virtual environment not found!")
        print("Please run: uv venv && uv pip install -e .")
        sys.exit(1)

    # Check if demo data exists
    agents_file = PROJECT_ROOT / "data" / "agents.json"
    if not agents_file.exists():
        print("Demo data not found. Generating...")
        subprocess.run([str(PYTHON_EXE), "-m", "src.data.demo_generator"], check=True)
        print("Demo data generated!")

    print("Starting Multi-Agent Visualization...")
    print("Open your browser at: http://localhost:8501")
    print("\nPress Ctrl+C to stop the server.\n")

    # Run Streamlit
    subprocess.call(STREAMLIT_CMD)


if __name__ == "__main__":
    main()
