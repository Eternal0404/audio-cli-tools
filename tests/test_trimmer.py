"""
Unit tests for audio trimmer module.
"""

import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from audio_cli.trimmer import trim_audio
from audio_cli.utils import AudioCLIError


class TestTrimmer(unittest.TestCase):
    """Test cases for audio trimming functionality."""
    
    def test_invalid_input_file(self):
        """Test trim with non-existent input file."""
        with self.assertRaises(AudioCLIError):
            trim_audio('nonexistent.mp3', '00:00', '00:30')
    
    def test_invalid_time_format(self):
        """Test trim with invalid time format."""
        with patch('audio_cli.trimmer.validate_file_exists') as mock_validate:
            mock_validate.return_value = Path('test.mp3')
            with patch('audio_cli.trimmer.validate_audio_format'):
                with self.assertRaises(AudioCLIError):
                    trim_audio('test.mp3', 'invalid', '00:30')
    
    def test_start_after_end(self):
        """Test trim with start time after end time."""
        with patch('audio_cli.trimmer.validate_file_exists') as mock_validate:
            mock_validate.return_value = Path('test.mp3')
            with patch('audio_cli.trimmer.validate_audio_format'):
                with self.assertRaises(AudioCLIError):
                    trim_audio('test.mp3', '00:30', '00:10')
    
    @patch('audio_cli.trimmer.AudioSegment')
    @patch('audio_cli.trimmer.validate_file_exists')
    @patch('audio_cli.trimmer.validate_audio_format')
    @patch('audio_cli.trimmer.validate_output_path')
    def test_successful_trim(self, mock_output_path, mock_validate_format,
                           mock_validate_exists, mock_audio_segment):
        """Test successful audio trimming."""
        # Setup mocks
        input_path = Path('test.mp3')
        output_path = Path('test_trimmed.mp3')
        mock_validate_exists.return_value = input_path
        mock_output_path.return_value = output_path
        
        mock_audio = MagicMock()
        mock_audio.__len__.return_value = 60000  # 60 seconds
        mock_trimmed = MagicMock()
        mock_trimmed.__len__.return_value = 10000  # 10 seconds
        mock_audio.__getitem__.return_value = mock_trimmed
        mock_audio_segment.from_file.return_value = mock_audio
        
        # Execute
        result = trim_audio('test.mp3', '00:10', '00:20')
        
        # Verify
        self.assertEqual(result, output_path)
        mock_trimmed.export.assert_called_once()
    
    @patch('audio_cli.trimmer.AudioSegment')
    @patch('audio_cli.trimmer.validate_file_exists')
    @patch('audio_cli.trimmer.validate_audio_format')
    @patch('audio_cli.trimmer.validate_output_path')
    def test_trim_with_custom_output(self, mock_output_path, mock_validate_format,
                                    mock_validate_exists, mock_audio_segment):
        """Test trim with custom output path."""
        # Setup mocks
        input_path = Path('test.mp3')
        output_path = Path('custom.mp3')
        mock_validate_exists.return_value = input_path
        mock_output_path.return_value = output_path
        
        mock_audio = MagicMock()
        mock_audio.__len__.return_value = 60000
        mock_trimmed = MagicMock()
        mock_trimmed.__len__.return_value = 10000
        mock_audio.__getitem__.return_value = mock_trimmed
        mock_audio_segment.from_file.return_value = mock_audio
        
        # Execute
        result = trim_audio('test.mp3', '00:10', '00:20', 'custom.mp3')
        
        # Verify
        self.assertEqual(result, output_path)
    
    @patch('audio_cli.trimmer.AudioSegment')
    @patch('audio_cli.trimmer.validate_file_exists')
    @patch('audio_cli.trimmer.validate_audio_format')
    @patch('audio_cli.trimmer.validate_output_path')
    def test_trim_hhmmss_format(self, mock_output_path, mock_validate_format,
                               mock_validate_exists, mock_audio_segment):
        """Test trim with HH:MM:SS time format."""
        # Setup mocks
        input_path = Path('test.mp3')
        output_path = Path('test_trimmed.mp3')
        mock_validate_exists.return_value = input_path
        mock_output_path.return_value = output_path
        
        mock_audio = MagicMock()
        mock_audio.__len__.return_value = 7200000  # 2 hours
        mock_trimmed = MagicMock()
        mock_trimmed.__len__.return_value = 600000  # 10 minutes
        mock_audio.__getitem__.return_value = mock_trimmed
        mock_audio_segment.from_file.return_value = mock_audio
        
        # Execute
        result = trim_audio('test.mp3', '00:10:00', '00:20:00')
        
        # Verify
        self.assertEqual(result, output_path)
        mock_trimmed.export.assert_called_once()


if __name__ == '__main__':
    unittest.main()
