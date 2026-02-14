"""Test script to check import issues."""

import sys
from pathlib import Path

# Add src to path
src_path = Path(__file__).parent
sys.path.insert(0, str(src_path))

print("Python path:", sys.path[:3])
print("Script path:", __file__)

# Try importing
try:
    from src.config import get_agents_file, get_sessions_dir, AGENTS_FILE
    print("Success: src.config imports")
    print("Agents file:", get_agents_file())
except ImportError as e:
    print(f"Error importing src.config: {e}")
