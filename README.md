<<<<<<< HEAD
# Audio CLI Tools

Audio CLI tools: convert, merge, and trim audio files easily from the terminal — simple, practical, and lightweight.

## Features

- **Convert** audio files between formats (MP3, WAV, OGG, FLAC, M4A)
- **Merge** multiple audio files into a single file
- **Trim** audio clips to specific time ranges
- Clean, modular, and documented code
- Graceful error handling
- Cross-platform support (Windows, macOS, Linux)

## Requirements

- Python 3.7 or higher
- FFmpeg (required by pydub for audio processing)

### Installing FFmpeg

**Windows:**
- Download from [ffmpeg.org](https://ffmpeg.org/download.html)
- Add FFmpeg to your system PATH

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install ffmpeg
```

## Installation

### Install from source

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/audio-cli-tools.git
cd audio-cli-tools
```

2. Install the package:
```bash
pip install .
```

### Install in development mode

For development, install in editable mode:
```bash
pip install -e .
```

## Usage

After installation, the `audio-cli` command will be available globally.

### Convert Audio Format

Convert an MP3 file to WAV:
```bash
audio-cli convert song.mp3 --to wav
```

Convert an MP3 file to OGG with custom output path:
```bash
audio-cli convert song.mp3 --to ogg --output mysong.ogg
```

Supported formats: `mp3`, `wav`, `ogg`, `flac`, `m4a`

### Merge Audio Files

Merge multiple audio files into one:
```bash
audio-cli merge track1.mp3 track2.mp3 --output combined.mp3
```

Merge with mixed formats:
```bash
audio-cli merge intro.wav song.mp3 outro.ogg --output final.mp3
```

### Trim Audio Clips

Trim audio from 30 seconds to 1 minute:
```bash
audio-cli trim song.mp3 --start 00:00:30 --end 00:01:00
```

Trim with MM:SS format and custom output:
```bash
audio-cli trim song.mp3 --start 00:30 --end 01:00 --output clip.mp3
```

Time formats supported:
- `MM:SS` (e.g., `01:30` for 1 minute 30 seconds)
- `HH:MM:SS` (e.g., `00:01:30` for 1 minute 30 seconds)

### Get Help

View available commands:
```bash
audio-cli --help
```

View help for a specific command:
```bash
audio-cli convert --help
audio-cli merge --help
audio-cli trim --help
```

## Project Structure

```
audio-cli-tools/
│
├── audio_cli/
│   ├── __init__.py       # Package initialization
│   ├── main.py           # CLI entry point
│   ├── converter.py      # Audio format conversion
│   ├── merger.py         # Audio file merging
│   ├── trimmer.py        # Audio trimming
│   └── utils.py          # Shared utilities
│
├── tests/
│   ├── test_converter.py # Converter tests
│   ├── test_merger.py    # Merger tests
│   └── test_trimmer.py   # Trimmer tests
│
├── requirements.txt      # Python dependencies
├── setup.py              # Package configuration
├── README.md             # This file
├── LICENSE               # MIT License
└── .gitignore            # Git ignore patterns
```

## Development

### Running Tests

Run all tests:
```bash
python -m unittest discover tests
```

Run specific test file:
```bash
python -m unittest tests.test_converter
```

### Code Style

The codebase follows PEP 8 guidelines with comprehensive docstrings for all modules, classes, and functions.

## Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Write or update tests as needed
5. Ensure all tests pass
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

Please ensure your code follows the existing style and includes appropriate tests.

## Future Roadmap

- [ ] Add audio effects (fade in/out, volume adjustment)
- [ ] Support for batch processing multiple files
- [ ] Audio format detection without file extension
- [ ] Progress bars for long operations
- [ ] Audio metadata editing (ID3 tags)
- [ ] Silence detection and removal
- [ ] Audio quality presets (low, medium, high)
- [ ] Export audio analysis information

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [pydub](https://github.com/jiaaro/pydub) for audio processing
- Powered by [FFmpeg](https://ffmpeg.org/) for audio codec support

## Support

If you encounter any issues or have questions:
- Open an issue on [GitHub Issues](https://github.com/Eternal0404/audio-cli-tools/issues)
- Check existing issues for solutions
- Ensure FFmpeg is properly installed and accessible

## Author

Your Name - raiyanethar@gmail.com

Project Link: [https://github.com/Eternal0404/audio-cli-tools](https://github.com/Eternal0404/audio-cli-tools)
=======
# audio-cli-tools
"Audio CLI tools: convert, merge, and trim audio files easily from the terminal — simple, practical, and lightweight."
>>>>>>> f05f2ac532f53cd65cc0edffd1b4de912fdf6e07
