"""
Unit tests for audio merger module.
"""

import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from audio_cli.merger import merge_audio_files
from audio_cli.utils import AudioCLIError


class TestMerger(unittest.TestCase):
    """Test cases for audio merging functionality."""
    
    def test_insufficient_input_files(self):
        """Test merge with less than 2 input files."""
        with self.assertRaises(AudioCLIError):
            merge_audio_files(['single.mp3'], 'output.mp3')
    
    def test_nonexistent_input_file(self):
        """Test merge with non-existent input file."""
        with self.assertRaises(AudioCLIError):
            merge_audio_files(['file1.mp3', 'nonexistent.mp3'], 'output.mp3')
    
    @patch('audio_cli.merger.AudioSegment')
    @patch('audio_cli.merger.validate_file_exists')
    @patch('audio_cli.merger.validate_audio_format')
    @patch('audio_cli.merger.validate_output_path')
    def test_successful_merge(self, mock_output_path, mock_validate_format,
                            mock_validate_exists, mock_audio_segment):
        """Test successful audio merging."""
        # Setup mocks
        input_paths = [Path('file1.mp3'), Path('file2.mp3')]
        mock_validate_exists.side_effect = input_paths
        output_path = Path('output.mp3')
        mock_output_path.return_value = output_path
        
        mock_audio1 = MagicMock()
        mock_audio2 = MagicMock()
        mock_audio1.__len__.return_value = 10000  # 10 seconds
        # Mock in-place addition to return the same object
        mock_audio1.__iadd__ = MagicMock(return_value=mock_audio1)
        
        mock_audio_segment.from_file.side_effect = [mock_audio1, mock_audio2]
        
        # Execute
        result = merge_audio_files(['file1.mp3', 'file2.mp3'], 'output.mp3')
        
        # Verify
        self.assertEqual(result, output_path)
        self.assertEqual(mock_audio_segment.from_file.call_count, 2)
        mock_audio1.export.assert_called_once()
    
    @patch('audio_cli.merger.AudioSegment')
    @patch('audio_cli.merger.validate_file_exists')
    @patch('audio_cli.merger.validate_audio_format')
    @patch('audio_cli.merger.validate_output_path')
    def test_merge_multiple_files(self, mock_output_path, mock_validate_format,
                                 mock_validate_exists, mock_audio_segment):
        """Test merging more than 2 files."""
        # Setup mocks
        input_paths = [Path('f1.mp3'), Path('f2.mp3'), Path('f3.mp3')]
        mock_validate_exists.side_effect = input_paths
        output_path = Path('output.mp3')
        mock_output_path.return_value = output_path
        
        mock_audio = MagicMock()
        mock_audio.__len__.return_value = 5000
        mock_audio_segment.from_file.return_value = mock_audio
        
        # Execute
        result = merge_audio_files(['f1.mp3', 'f2.mp3', 'f3.mp3'], 'output.mp3')
        
        # Verify
        self.assertEqual(result, output_path)
        self.assertEqual(mock_audio_segment.from_file.call_count, 3)


if __name__ == '__main__':
    unittest.main()
