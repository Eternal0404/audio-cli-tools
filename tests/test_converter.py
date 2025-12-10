"""
Unit tests for audio converter module.
"""

import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from audio_cli.converter import convert_audio
from audio_cli.utils import AudioCLIError


class TestConverter(unittest.TestCase):
    """Test cases for audio conversion functionality."""
    
    def test_invalid_input_file(self):
        """Test conversion with non-existent input file."""
        with self.assertRaises(AudioCLIError):
            convert_audio('nonexistent.mp3', 'wav')
    
    def test_invalid_output_format(self):
        """Test conversion with unsupported output format."""
        with patch('audio_cli.converter.validate_file_exists') as mock_validate:
            mock_validate.return_value = Path('test.mp3')
            with patch('audio_cli.converter.validate_audio_format'):
                with self.assertRaises(AudioCLIError):
                    convert_audio('test.mp3', 'xyz')
    
    @patch('audio_cli.converter.AudioSegment')
    @patch('audio_cli.converter.validate_file_exists')
    @patch('audio_cli.converter.validate_audio_format')
    @patch('audio_cli.converter.validate_output_path')
    def test_successful_conversion(self, mock_output_path, mock_validate_format, 
                                   mock_validate_exists, mock_audio_segment):
        """Test successful audio conversion."""
        # Setup mocks
        input_path = Path('test.mp3')
        output_path = Path('test.wav')
        mock_validate_exists.return_value = input_path
        mock_output_path.return_value = output_path
        
        mock_audio = MagicMock()
        mock_audio_segment.from_file.return_value = mock_audio
        
        # Execute
        result = convert_audio('test.mp3', 'wav')
        
        # Verify
        self.assertEqual(result, output_path)
        mock_audio.export.assert_called_once()
    
    @patch('audio_cli.converter.AudioSegment')
    @patch('audio_cli.converter.validate_file_exists')
    @patch('audio_cli.converter.validate_audio_format')
    @patch('audio_cli.converter.validate_output_path')
    def test_conversion_with_custom_output(self, mock_output_path, mock_validate_format,
                                          mock_validate_exists, mock_audio_segment):
        """Test conversion with custom output path."""
        # Setup mocks
        input_path = Path('test.mp3')
        output_path = Path('custom_output.wav')
        mock_validate_exists.return_value = input_path
        mock_output_path.return_value = output_path
        
        mock_audio = MagicMock()
        mock_audio_segment.from_file.return_value = mock_audio
        
        # Execute
        result = convert_audio('test.mp3', 'wav', 'custom_output.wav')
        
        # Verify
        self.assertEqual(result, output_path)
        mock_audio.export.assert_called_once()


if __name__ == '__main__':
    unittest.main()
