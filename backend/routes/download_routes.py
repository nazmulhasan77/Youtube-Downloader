from flask import Blueprint, request, jsonify, send_file
from pathlib import Path
import os

download_bp = Blueprint('download', __name__, url_prefix='/api')


def init_download_routes(app, ytdlp_handler, config):
    """Initialize download routes with dependencies"""

    @download_bp.route('/download', methods=['POST'])
    def download():
        """Download video endpoint"""
        data = request.get_json()
        url = data.get('url')
        audio_only = data.get('audio_only', False)

        if not url:
            return jsonify({'status': 'error', 'message': 'URL is required'}), 400

        result = ytdlp_handler.download_video(url, audio_only=audio_only)
        status_code = 200 if result['status'] == 'success' else 400

        return jsonify(result), status_code

    @download_bp.route('/info', methods=['POST'])
    def get_info():
        """Get video information endpoint"""
        data = request.get_json()
        url = data.get('url')

        if not url:
            return jsonify({'status': 'error', 'message': 'URL is required'}), 400

        result = ytdlp_handler.get_video_info(url)
        status_code = 200 if result['status'] == 'success' else 400

        return jsonify(result), status_code

    @download_bp.route('/downloads', methods=['GET'])
    def list_downloads():
        """List downloaded files"""
        try:
            download_folder = config.DOWNLOAD_FOLDER
            files = []

            for file in os.listdir(download_folder):
                file_path = os.path.join(download_folder, file)
                if os.path.isfile(file_path):
                    files.append({
                        'name': file,
                        'size': os.path.getsize(file_path),
                        'path': file_path
                    })

            return jsonify({'status': 'success', 'files': files}), 200

        except Exception as e:
            return jsonify({'status': 'error', 'message': str(e)}), 400

    @download_bp.route('/download-file/<filename>', methods=['GET'])
    def download_file(filename):
        """Download a file"""
        try:
            download_folder = config.DOWNLOAD_FOLDER
            file_path = os.path.join(download_folder, filename)

            # Security check: ensure file is within download folder
            if not os.path.abspath(file_path).startswith(os.path.abspath(download_folder)):
                return jsonify({'status': 'error', 'message': 'Invalid file'}), 400

            if os.path.exists(file_path):
                return send_file(file_path, as_attachment=True)
            else:
                return jsonify({'status': 'error', 'message': 'File not found'}), 404

        except Exception as e:
            return jsonify({'status': 'error', 'message': str(e)}), 400

    app.register_blueprint(download_bp)
