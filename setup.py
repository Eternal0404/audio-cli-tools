"""
Setup configuration for audio-cli-tools package.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

setup(
    name='audio-cli-tools',
    version='1.0.0',
    author='Your Name',
    author_email='your.email@example.com',
    description='Audio CLI tools: convert, merge, and trim audio files easily from the terminal',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/YOUR_USERNAME/audio-cli-tools',
    packages=find_packages(),
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Intended Audience :: End Users/Desktop',
        'Topic :: Multimedia :: Sound/Audio :: Conversion',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.7',
    install_requires=[
        'pydub>=0.25.1',
    ],
    entry_points={
        'console_scripts': [
            'audio-cli=audio_cli.main:main',
        ],
    },
    keywords='audio cli converter merger trimmer mp3 wav ogg',
    project_urls={
        'Bug Reports': 'https://github.com/YOUR_USERNAME/audio-cli-tools/issues',
        'Source': 'https://github.com/YOUR_USERNAME/audio-cli-tools',
    },
)
