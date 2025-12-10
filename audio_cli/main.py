"""
Main entry point for audio-cli tool.
"""

import argparse
import sys
from .converter import convert_command
from .merger import merge_command
from .trimmer import trim_command


def create_parser():
    """
    Create and configure the argument parser.
    
    Returns:
        Configured ArgumentParser instance
    """
    parser = argparse.ArgumentParser(
        prog='audio-cli',
        description='Audio CLI Tools - Convert, merge, and trim audio files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  audio-cli convert song.mp3 --to wav
  audio-cli convert song.mp3 --to ogg --output mysong.ogg
  audio-cli merge track1.mp3 track2.mp3 --output combined.mp3
  audio-cli trim song.mp3 --start 00:00:30 --end 00:01:00
  audio-cli trim song.mp3 --start 00:30 --end 01:00 --output clip.mp3
        """
    )
    
    parser.add_argument(
        '--version',
        action='version',
        version='%(prog)s 1.0.0'
    )
    
    # Create subparsers for commands
    subparsers = parser.add_subparsers(
        dest='command',
        help='Available commands',
        required=True
    )
    
    # Convert subcommand
    convert_parser = subparsers.add_parser(
        'convert',
        help='Convert audio file to different format',
        description='Convert audio file to a different format (MP3, WAV, OGG, etc.)'
    )
    convert_parser.add_argument(
        'input',
        help='Input audio file'
    )
    convert_parser.add_argument(
        '--to',
        required=True,
        choices=['wav', 'ogg', 'mp3', 'flac', 'm4a'],
        help='Target format'
    )
    convert_parser.add_argument(
        '--output',
        help='Output file path (optional)'
    )
    convert_parser.set_defaults(func=convert_command)
    
    # Merge subcommand
    merge_parser = subparsers.add_parser(
        'merge',
        help='Merge multiple audio files',
        description='Merge multiple audio files into a single file'
    )
    merge_parser.add_argument(
        'inputs',
        nargs='+',
        help='Input audio files (at least 2)'
    )
    merge_parser.add_argument(
        '--output',
        required=True,
        help='Output file path'
    )
    merge_parser.set_defaults(func=merge_command)
    
    # Trim subcommand
    trim_parser = subparsers.add_parser(
        'trim',
        help='Trim audio file to time range',
        description='Trim audio file to a specific time range'
    )
    trim_parser.add_argument(
        'input',
        help='Input audio file'
    )
    trim_parser.add_argument(
        '--start',
        required=True,
        help='Start time (HH:MM:SS or MM:SS)'
    )
    trim_parser.add_argument(
        '--end',
        required=True,
        help='End time (HH:MM:SS or MM:SS)'
    )
    trim_parser.add_argument(
        '--output',
        help='Output file path (optional)'
    )
    trim_parser.set_defaults(func=trim_command)
    
    return parser


def main():
    """
    Main entry point for the CLI tool.
    """
    parser = create_parser()
    
    # Parse arguments
    args = parser.parse_args()
    
    # Execute the appropriate command
    try:
        exit_code = args.func(args)
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
        sys.exit(130)
    except Exception as e:
        print(f"Unexpected error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
