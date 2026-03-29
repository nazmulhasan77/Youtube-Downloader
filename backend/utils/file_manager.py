import os
import shutil
from pathlib import Path


class FileManager:
    """Utility class for file operations"""

    @staticmethod
    def delete_file(file_path):
        """Delete a file"""
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                return {'status': 'success', 'message': f'File deleted: {file_path}'}
            else:
                return {'status': 'error', 'message': 'File not found'}
        except Exception as e:
            return {'status': 'error', 'message': str(e)}

    @staticmethod
    def get_folder_size(folder_path):
        """Get total size of folder"""
        try:
            total_size = 0
            for dirpath, dirnames, filenames in os.walk(folder_path):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    if os.path.exists(filepath):
                        total_size += os.path.getsize(filepath)
            return total_size
        except Exception as e:
            return None

    @staticmethod
    def clear_downloads(folder_path):
        """Clear all downloads"""
        try:
            for filename in os.listdir(folder_path):
                file_path = os.path.join(folder_path, filename)
                if os.path.isfile(file_path):
                    os.remove(file_path)
            return {'status': 'success', 'message': 'All downloads cleared'}
        except Exception as e:
            return {'status': 'error', 'message': str(e)}
