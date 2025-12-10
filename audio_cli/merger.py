"""
Audio merger module.
"""

from pydub import AudioSegment
from pathlib import Path
from .utils import (
    validate_file_exists,
    validate_output_path,
    validate_audio_format,
    AudioCLIError,
    print_success
)


def merge_audio_files(input_files, output_file):
    """
    Merge multiple audio files into a single file.
    
    Args:
        input_files: List of paths to input audio files
        output_file: Path to output merged audio file
    
    Returns:
        Path to the merged audio file
        
    Raises:
        AudioCLIError: If merging fails
    """
    # Validate inputs
    if len(input_files) < 2:
        raise AudioCLIError("At least 2 input files are required for merging")
    
    input_paths = []
    for input_file in input_files:
        path = validate_file_exists(input_file)
        validate_audio_format(path)
        input_paths.append(path)
    
    # Validate output
    output_path = validate_output_path(output_file)
    
    try:
        # Load first audio file
        print(f"Loading {input_paths[0].name}...")
        combined = AudioSegment.from_file(str(input_paths[0]))
        
        # Append remaining files
        for i, input_path in enumerate(input_paths[1:], 1):
            print(f"Loading {input_path.name}...")
            audio = AudioSegment.from_file(str(input_path))
            combined += audio
        
        # Determine output format from extension
        output_format = output_path.suffix.lstrip('.').lower()
        if not output_format:
            output_format = 'mp3'  # Default to mp3
            output_path = output_path.with_suffix('.mp3')
        
        print(f"Merging {len(input_paths)} files...")
        
        # Set export parameters
        export_params = {}
        if output_format == 'mp3':
            export_params['bitrate'] = '192k'
        elif output_format == 'ogg':
            export_params['codec'] = 'libvorbis'
        
        combined.export(str(output_path), format=output_format, **export_params)
        
        duration_seconds = len(combined) / 1000
        print_success(
            f"Merged {len(input_paths)} files into {output_path} "
            f"(duration: {duration_seconds:.2f}s)"
        )
        return output_path
        
    except Exception as e:
        raise AudioCLIError(f"Merge failed: {str(e)}")


def merge_command(args):
    """
    Handle the merge subcommand.
    
    Args:
        args: Parsed command-line arguments
    """
    try:
        merge_audio_files(args.inputs, args.output)
    except AudioCLIError as e:
        from .utils import print_error
        print_error(str(e))
        return 1
    return 0
