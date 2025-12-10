"""
Utility functions for audio CLI tools.
"""

import os
import sys
from pathlib import Path


class AudioCLIError(Exception):
    """Base exception for audio CLI errors."""
    pass


def validate_file_exists(filepath):
    """
    Validate that a file exists.
    
    Args:
        filepath: Path to the file to validate
        
    Returns:
        Path object of the validated file
        
    Raises:
        AudioCLIError: If file does not exist
    """
    path = Path(filepath)
    if not path.exists():
        raise AudioCLIError(f"File not found: {filepath}")
    if not path.is_file():
        raise AudioCLIError(f"Not a file: {filepath}")
    return path


def validate_output_path(filepath):
    """
    Validate that output path is writable.
    
    Args:
        filepath: Path to the output file
        
    Returns:
        Path object of the output file
        
    Raises:
        AudioCLIError: If output directory is not writable
    """
    path = Path(filepath)
    parent = path.parent
    
    if not parent.exists():
        raise AudioCLIError(f"Output directory does not exist: {parent}")
    
    if path.exists() and not os.access(path, os.W_OK):
        raise AudioCLIError(f"Cannot write to file: {filepath}")
    
    return path


def parse_time(time_str):
    """
    Parse time string in format HH:MM:SS or MM:SS to milliseconds.
    
    Args:
        time_str: Time string in format HH:MM:SS or MM:SS
        
    Returns:
        Time in milliseconds
        
    Raises:
        AudioCLIError: If time format is invalid
    """
    try:
        parts = time_str.split(':')
        if len(parts) == 2:
            # MM:SS format
            minutes, seconds = map(int, parts)
            hours = 0
        elif len(parts) == 3:
            # HH:MM:SS format
            hours, minutes, seconds = map(int, parts)
        else:
            raise ValueError("Invalid format")
        
        total_seconds = hours * 3600 + minutes * 60 + seconds
        return total_seconds * 1000  # Convert to milliseconds
    except (ValueError, AttributeError):
        raise AudioCLIError(f"Invalid time format: {time_str}. Use HH:MM:SS or MM:SS")


def get_supported_formats():
    """
    Get list of supported audio formats.
    
    Returns:
        List of supported file extensions
    """
    return ['.mp3', '.wav', '.ogg', '.flac', '.m4a']


def validate_audio_format(filepath):
    """
    Validate that file has a supported audio format.
    
    Args:
        filepath: Path to the audio file
        
    Raises:
        AudioCLIError: If format is not supported
    """
    path = Path(filepath)
    if path.suffix.lower() not in get_supported_formats():
        raise AudioCLIError(
            f"Unsupported format: {path.suffix}. "
            f"Supported formats: {', '.join(get_supported_formats())}"
        )


def print_error(message):
    """
    Print error message to stderr.
    
    Args:
        message: Error message to print
    """
    print(f"Error: {message}", file=sys.stderr)


def print_success(message):
    """
    Print success message to stdout.
    
    Args:
        message: Success message to print
    """
    print(f"✓ {message}")
