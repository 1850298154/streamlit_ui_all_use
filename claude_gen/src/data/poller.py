"""File change polling mechanism for real-time updates.

This module provides efficient file change detection using modification time
and content hashing. Designed to work with Streamlit's rerun mechanism.
"""

import hashlib
import time
from pathlib import Path
from typing import Dict, Set, List
from dataclasses import dataclass, field


@dataclass
class FileState:
    """Track state of a single file for change detection."""

    mtime: float = 0.0
    hash_value: str = ""


class FilePoller:
    """Efficient file change polling mechanism.

    Uses file modification time and content hashing to detect changes.
    The mtime check is fast (no file read), and hash is only computed
    if mtime has changed.

    Example:
        poller = FilePoller(poll_interval=1)
        poller.register_file(Path("data/agents.json"))
        poller.register_file(Path("data/sessions/agent_001.json"))

        while True:
            changes = poller.poll_directory(Path("data/sessions"), "*.json")
            for file_path, changed in changes.items():
                if changed:
                    print(f"File changed: {file_path}")
            time.sleep(poller.poll_interval)
    """

    def __init__(self, poll_interval: int = 1):
        """Initialize the poller.

        Args:
            poll_interval: Seconds between poll checks. Default is 1 second.
        """
        self.poll_interval = poll_interval
        self._file_states: Dict[str, FileState] = {}

    def register_file(self, file_path: Path) -> None:
        """Register a file for polling.

        Args:
            file_path: Path to the file to monitor.
        """
        path_str = str(file_path)

        if file_path.exists():
            self._file_states[path_str] = FileState(
                mtime=file_path.stat().st_mtime,
                hash_value=self._compute_hash(file_path),
            )
        else:
            # Register with default state if file doesn't exist yet
            self._file_states[path_str] = FileState()

    def unregister_file(self, file_path: Path) -> None:
        """Remove a file from polling.

        Args:
            file_path: Path to the file to stop monitoring.
        """
        path_str = str(file_path)
        self._file_states.pop(path_str, None)

    def has_changed(self, file_path: Path) -> bool:
        """Check if a registered file has changed.

        Uses both mtime and hash for efficiency:
        1. First checks mtime (fast, no file read)
        2. Only hashes if mtime changed

        Args:
            file_path: Path to the file to check.

        Returns:
            True if the file has changed since last check, False otherwise.
        """
        path_str = str(file_path)

        if not file_path.exists():
            # File doesn't exist - no change to detect
            return False

        if path_str not in self._file_states:
            # File not registered, register it now
            self.register_file(file_path)
            return False  # New file, not a change

        state = self._file_states[path_str]

        # Check modification time first (fast check)
        current_mtime = file_path.stat().st_mtime
        if current_mtime == state.mtime:
            return False  # No change based on mtime

        # Verify with hash (slower check, but more accurate)
        current_hash = self._compute_hash(file_path)

        # Update mtime regardless (even if hash is same)
        state.mtime = current_mtime

        if current_hash != state.hash_value:
            # File actually changed
            state.hash_value = current_hash
            return True

        # Hash same, just mtime updated (possible on some filesystems)
        return False

    def poll_directory(
        self,
        directory: Path,
        pattern: str = "*.json",
        register_new: bool = True,
    ) -> Dict[Path, bool]:
        """Poll all files in a directory matching a pattern.

        Args:
            directory: Directory to poll.
            pattern: File pattern to match (e.g., "*.json").
            register_new: Whether to register new files found in the directory.

        Returns:
            Dictionary mapping file paths to whether they changed.
        """
        results: Dict[Path, bool] = {}

        if not directory.exists():
            return results

        for file_path in directory.glob(pattern):
            if file_path.is_file():
                if register_new and str(file_path) not in self._file_states:
                    self.register_file(file_path)
                results[file_path] = self.has_changed(file_path)

        return results

    def get_changed_files(
        self,
        directory: Path,
        pattern: str = "*.json",
    ) -> List[Path]:
        """Get list of files that have changed in a directory.

        Args:
            directory: Directory to poll.
            pattern: File pattern to match (e.g., "*.json").

        Returns:
            List of file paths that have changed.
        """
        poll_results = self.poll_directory(directory, pattern)
        return [path for path, changed in poll_results.items() if changed]

    def clear(self) -> None:
        """Clear all registered files from the poller."""
        self._file_states.clear()

    @staticmethod
    def _compute_hash(file_path: Path) -> str:
        """Compute MD5 hash of file content.

        Args:
            file_path: Path to the file.

        Returns:
            MD5 hash as a hex string.
        """
        try:
            with open(file_path, "rb") as f:
                return hashlib.md5(f.read()).hexdigest()
        except (IOError, OSError):
            return ""


class StreamlitPoller:
    """Streamlit-integrated polling with auto-rerun support.

    This class wraps FilePoller and provides integration with Streamlit's
    rerun mechanism for automatic UI updates when files change.

    Example:
        poller = StreamlitPoller(poll_interval=1, enable_auto_rerun=True)
        poller.setup_monitoring(
            data_dir=Path("data"),
            agent_file=Path("data/agents.json"),
            sessions_dir=Path("data/sessions"),
        )

        # In the main app loop
        if poller.should_refresh():
            # Reload data
            pass
    """

    def __init__(self, poll_interval: int = 1, enable_auto_rerun: bool = True):
        """Initialize the Streamlit-integrated poller.

        Args:
            poll_interval: Seconds between poll checks.
            enable_auto_rerun: Whether to trigger st.rerun() when files change.
        """
        self.poller = FilePoller(poll_interval)
        self.enable_auto_rerun = enable_auto_rerun
        self._monitoring_paths: Set[Path] = set()

    def setup_monitoring(
        self,
        data_dir: Path,
        agent_file: Path,
        sessions_dir: Path,
    ) -> None:
        """Set up file monitoring for the application.

        Args:
            data_dir: Main data directory.
            agent_file: Path to the agents.json file.
            sessions_dir: Directory containing session JSON files.
        """
        # Register agent file
        if agent_file.exists():
            self.poller.register_file(agent_file)
            self._monitoring_paths.add(agent_file)

        # Register session files
        if sessions_dir.exists():
            for session_file in sessions_dir.glob("*.json"):
                if session_file.is_file():
                    self.poller.register_file(session_file)
                    self._monitoring_paths.add(session_file)

    def check_changes(self) -> Dict[Path, bool]:
        """Check all monitored files for changes.

        Returns:
            Dictionary mapping file paths to whether they changed.
        """
        results = {}
        for file_path in self._monitoring_paths:
            results[file_path] = self.poller.has_changed(file_path)
        return results

    def has_any_changes(self) -> bool:
        """Check if any monitored file has changed.

        Returns:
            True if any file has changed, False otherwise.
        """
        for file_path in self._monitoring_paths:
            if self.poller.has_changed(file_path):
                return True
        return False

    def get_poll_interval(self) -> int:
        """Get the poll interval.

        Returns:
            Poll interval in seconds.
        """
        return self.poller.poll_interval

    def set_poll_interval(self, interval: int) -> None:
        """Set the poll interval.

        Args:
            interval: Poll interval in seconds.
        """
        self.poller.poll_interval = interval
