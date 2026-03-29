import yt_dlp
import os
from pathlib import Path


class YTDLPHandler:
    def __init__(self, download_folder):
        self.download_folder = download_folder
        self.ensure_folder_exists()

    def ensure_folder_exists(self):
        Path(self.download_folder).mkdir(parents=True, exist_ok=True)

    def download_video(self, url, audio_only=False):
        """
        Download video from URL

        Args:
            url: YouTube URL to download
            audio_only: If True, download only audio

        Returns:
            dict with status and message
        """
        try:
            ydl_opts = {
                'outtmpl': os.path.join(self.download_folder, '%(title)s.%(ext)s'),
                'quiet': False,
                'no_warnings': False,
            }

            if audio_only:
                ydl_opts['format'] = 'bestaudio/best'
                ydl_opts['postprocessors'] = [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }]
            else:
                ydl_opts['format'] = 'best'

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                filename = ydl.prepare_filename(info)

            return {
                'status': 'success',
                'message': f'Downloaded: {info.get("title", "Unknown")}',
                'filename': os.path.basename(filename)
            }

        except Exception as e:
            return {
                'status': 'error',
                'message': f'Error downloading video: {str(e)}'
            }

    def get_video_info(self, url):
        """
        Get information about video without downloading

        Args:
            url: YouTube URL

        Returns:
            dict with video information
        """
        try:
            ydl_opts = {'quiet': True, 'no_warnings': True}

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)

            return {
                'status': 'success',
                'title': info.get('title'),
                'duration': info.get('duration'),
                'thumbnail': info.get('thumbnail'),
                'uploader': info.get('uploader'),
            }

        except Exception as e:
            return {
                'status': 'error',
                'message': f'Error fetching video info: {str(e)}'
            }
