"""Main entry point for Streamlit application.

This file handles imports correctly for Streamlit execution context.
"""

import sys
from pathlib import Path

# Add src to path so absolute imports work
src_path = Path(__file__).parent
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from app import main

if __name__ == "__main__":
    main()
