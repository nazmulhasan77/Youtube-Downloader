from flask import Flask
from flask_cors import CORS
from config import Config
from downloader.ytdlp_handler import YTDLPHandler
from routes.download_routes import init_download_routes


def create_app():
    """Application factory"""
    app = Flask(__name__)
    app.config.from_object(Config)

    # Enable CORS
    CORS(app)

    # Initialize handlers
    ytdlp_handler = YTDLPHandler(app.config['DOWNLOAD_FOLDER'])

    # Initialize routes
    init_download_routes(app, ytdlp_handler, app.config)

    @app.route('/')
    def health():
        return {'status': 'ok', 'message': 'YouTube Downloader API is running'}

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
