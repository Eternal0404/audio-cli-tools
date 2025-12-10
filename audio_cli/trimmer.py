"""
Audio trimmer module.
"""

from pydub import AudioSegment
from pathlib import Path
from .utils import (
    validate_file_exists,
    validate_output_path,
    validate_audio_format,
    parse_time,
    AudioCLIError,
    print_success
)


def trim_audio(input_file, start_time, end_time, output_file=None):
    """
    Trim an audio file to a specific time range.
    
    Args:
        input_file: Path to input audio file
        start_time: Start time in format HH:MM:SS or MM:SS
        end_time: End time in format HH:MM:SS or MM:SS
        output_file: Optional path to output file. If not provided,
                    creates output with '_trimmed' suffix.
    
    Returns:
        Path to the trimmed audio file
        
    Raises:
        AudioCLIError: If trimming fails
    """
    # Validate input
    input_path = validate_file_exists(input_file)
    validate_audio_format(input_path)
    
    # Parse times
    start_ms = parse_time(start_time)
    end_ms = parse_time(end_time)
    
    if start_ms >= end_ms:
        raise AudioCLIError("Start time must be before end time")
    
    # Determine output file path
    if output_file is None:
        stem = input_path.stem
        suffix = input_path.suffix
        output_path = input_path.parent / f"{stem}_trimmed{suffix}"
    else:
        output_path = Path(output_file)
    
    validate_output_path(output_path)
    
    try:
        # Load audio file
        print(f"Loading {input_path.name}...")
        audio = AudioSegment.from_file(str(input_path))
        
        # Check if times are within audio duration
        duration_ms = len(audio)
        if start_ms >= duration_ms:
            raise AudioCLIError(
                f"Start time ({start_time}) is beyond audio duration "
                f"({duration_ms / 1000:.2f}s)"
            )
        
        if end_ms > duration_ms:
            print(f"Warning: End time exceeds audio duration, trimming to end")
            end_ms = duration_ms
        
        # Trim audio
        print(f"Trimming from {start_time} to {end_time}...")
        trimmed = audio[start_ms:end_ms]
        
        # Determine output format
        output_format = output_path.suffix.lstrip('.').lower()
        if not output_format:
            output_format = input_path.suffix.lstrip('.').lower()
            output_path = output_path.with_suffix(input_path.suffix)
        
        # Set export parameters
        export_params = {}
        if output_format == 'mp3':
            export_params['bitrate'] = '192k'
        elif output_format == 'ogg':
            export_params['codec'] = 'libvorbis'
        
        trimmed.export(str(output_path), format=output_format, **export_params)
        
        trimmed_duration = len(trimmed) / 1000
        print_success(
            f"Trimmed to {output_path} "
            f"(duration: {trimmed_duration:.2f}s)"
        )
        return output_path
        
    except AudioCLIError:
        raise
    except Exception as e:
        raise AudioCLIError(f"Trim failed: {str(e)}")


def trim_command(args):
    """
    Handle the trim subcommand.
    
    Args:
        args: Parsed command-line arguments
    """
    try:
        output_file = args.output if hasattr(args, 'output') else None
        trim_audio(args.input, args.start, args.end, output_file)
    except AudioCLIError as e:
        from .utils import print_error
        print_error(str(e))
        return 1
    return 0
