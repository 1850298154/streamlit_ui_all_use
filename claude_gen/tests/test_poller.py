"""Tests for file polling functionality."""

import time
from pathlib import Path

import pytest

from src.data.poller import FilePoller


class TestFilePoller:
    """Tests for the FilePoller class."""

    def test_register_file(self, temp_directory):
        """Test registering a file for polling."""
        poller = FilePoller()
        test_file = temp_directory / "test.txt"
        test_file.write_text("test")

        poller.register_file(test_file)
        assert str(test_file) in poller._file_states

    def test_has_changed_no_change(self, temp_directory):
        """Test has_changed returns False for unchanged file."""
        poller = FilePoller()
        test_file = temp_directory / "test.txt"
        test_file.write_text("test")

        poller.register_file(test_file)
        assert poller.has_changed(test_file) is False

    def test_has_changed_with_content_change(self, temp_directory):
        """Test has_changed returns True when content changes."""
        poller = FilePoller()
        test_file = temp_directory / "test.txt"
        test_file.write_text("test")

        poller.register_file(test_file)
        assert poller.has_changed(test_file) is False

        # Modify content
        test_file.write_text("modified")
        assert poller.has_changed(test_file) is True

    def test_has_changed_after_second_check(self, temp_directory):
        """Test has_changed returns False after detecting change."""
        poller = FilePoller()
        test_file = temp_directory / "test.txt"
        test_file.write_text("test")

        poller.register_file(test_file)

        # First change detection
        test_file.write_text("modified")
        assert poller.has_changed(test_file) is True

        # Second check should return False (already detected)
        assert poller.has_changed(test_file) is False

    def test_poll_directory(self, temp_directory):
        """Test polling all files in a directory."""
        poller = FilePoller()

        # Create test files
        file1 = temp_directory / "test1.txt"
        file2 = temp_directory / "test2.json"
        file1.write_text("test1")
        file2.write_text("test2")

        results = poller.poll_directory(temp_directory, "*.txt")
        assert file1 in results
        assert file2 not in results  # Different pattern

    def test_poll_directory_register_new(self, temp_directory):
        """Test polling with register_new option."""
        poller = FilePoller()

        file1 = temp_directory / "test1.txt"
        file2 = temp_directory / "test2.txt"
        file1.write_text("test1")

        # Register existing file
        poller.poll_directory(temp_directory, "*.txt", register_new=True)
        assert str(file1) in poller._file_states

        # New file should be registered
        file2.write_text("test2")
        poller.poll_directory(temp_directory, "*.txt", register_new=True)
        assert str(file2) in poller._file_states

    def test_get_changed_files(self, temp_directory):
        """Test getting list of changed files."""
        poller = FilePoller()

        file1 = temp_directory / "test1.txt"
        file2 = temp_directory / "test2.txt"
        file1.write_text("test1")
        file2.write_text("test2")

        poller.poll_directory(temp_directory, "*.txt", register_new=True)

        # Modify one file
        file1.write_text("modified")

        changed = poller.get_changed_files(temp_directory, "*.txt")
        assert file1 in changed
        assert file2 not in changed

    def test_clear(self, temp_directory):
        """Test clearing registered files."""
        poller = FilePoller()

        file1 = temp_directory / "test.txt"
        file1.write_text("test")
        poller.register_file(file1)

        assert len(poller._file_states) > 0

        poller.clear()
        assert len(poller._file_states) == 0

    def test_unregister_file(self, temp_directory):
        """Test unregistering a file."""
        poller = FilePoller()

        file1 = temp_directory / "test.txt"
        file1.write_text("test")
        poller.register_file(file1)

        assert str(file1) in poller._file_states

        poller.unregister_file(file1)
        assert str(file1) not in poller._file_states

    def test_nonexistent_file(self, temp_directory):
        """Test handling of non-existent files."""
        poller = FilePoller()
        test_file = temp_directory / "nonexistent.txt"

        # Register non-existent file
        poller.register_file(test_file)
        assert str(test_file) in poller._file_states

        # has_changed should return False for non-existent file
        assert poller.has_changed(test_file) is False

    def test_hash_computation(self, temp_directory):
        """Test file hash computation."""
        poller = FilePoller()
        test_file = temp_directory / "test.txt"
        test_file.write_text("test content")

        hash1 = poller._compute_hash(test_file)
        assert hash1

        # Same content should produce same hash
        hash2 = poller._compute_hash(test_file)
        assert hash1 == hash2

        # Different content should produce different hash
        test_file.write_text("different content")
        hash3 = poller._compute_hash(test_file)
        assert hash1 != hash3

    def test_mtime_only_change(self, temp_directory):
        """Test that mtime-only changes don't trigger detection."""
        poller = FilePoller()
        test_file = temp_directory / "test.txt"
        test_file.write_text("test")

        poller.register_file(test_file)

        # Sleep to ensure mtime changes
        time.sleep(0.01)

        # Touch file without changing content
        import os
        os.utime(test_file, (time.time(), time.time()))

        # Should not detect change (hash same)
        assert poller.has_changed(test_file) is False
