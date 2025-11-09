"""
audio_tools.py - Simple audio compression & preprocessing utilities for AI models.
"""

from pydub import AudioSegment

def compress_audio(input_file: str, output_file: str, target_bitrate: str = "64k") -> None:
    """
    Compress an audio file using pydub.

    Args:
        input_file: path to input audio file
        output_file: path to save compressed audio
        target_bitrate: target bitrate, e.g., "64k"

    Returns:
        None
    """
    audio = AudioSegment.from_file(input_file)
    audio.export(output_file, bitrate=target_bitrate, format="mp3")
