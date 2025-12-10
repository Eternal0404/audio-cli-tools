"""
Audio format converter module.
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


def convert_audio(input_file, output_format, output_file=None):
    """
    Convert audio file to a different format.
    
    Args:
        input_file: Path to input audio file
        output_format: Target format (wav, ogg, mp3, etc.)
        output_file: Optional path to output file. If not provided,
                    creates output in same directory with new extension.
    
    Returns:
        Path to the converted audio file
        
    Raises:
        AudioCLIError: If conversion fails
    """
    # Validate input
    input_path = validate_file_exists(input_file)
    validate_audio_format(input_path)
    
    # Normalize output format
    output_format = output_format.lower().lstrip('.')
    
    # Validate output format
    if f'.{output_format}' not in ['.mp3', '.wav', '.ogg', '.flac', '.m4a']:
        raise AudioCLIError(
            f"Unsupported output format: {output_format}. "
            f"Supported: mp3, wav, ogg, flac, m4a"
        )
    
    # Determine output file path
    if output_file is None:
        output_path = input_path.with_suffix(f'.{output_format}')
    else:
        output_path = Path(output_file)
    
    validate_output_path(output_path)
    
    try:
        # Load audio file
        print(f"Loading {input_path.name}...")
        audio = AudioSegment.from_file(str(input_path))
        
        # Convert and export
        print(f"Converting to {output_format.upper()}...")
        
        # Set export parameters based on format
        export_params = {}
        if output_format == 'mp3':
            export_params['bitrate'] = '192k'
        elif output_format == 'ogg':
            export_params['codec'] = 'libvorbis'
        
        audio.export(str(output_path), format=output_format, **export_params)
        
        print_success(f"Converted to {output_path}")
        return output_path
        
    except Exception as e:
        raise AudioCLIError(f"Conversion failed: {str(e)}")


def convert_command(args):
    """
    Handle the convert subcommand.
    
    Args:
        args: Parsed command-line arguments
    """
    try:
        output_file = args.output if hasattr(args, 'output') else None
        convert_audio(args.input, args.to, output_file)
    except AudioCLIError as e:
        from .utils import print_error
        print_error(str(e))
        return 1
    return 0
