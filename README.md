# YouTube Downloader

A simple web application to download videos and audio from YouTube.

## Features

- Download YouTube videos in MP4 format
- Download audio as MP3
- Get video information (title, duration, thumbnail)
- Browse and manage downloaded files
- Responsive web interface

## Project Structure

```
youtube-downloader/
├── backend/              # Flask backend
│   ├── app.py           # Main application entry point
│   ├── config.py        # Configuration settings
│   ├── downloader/      # YouTube download handler
│   ├── routes/          # API routes
│   ├── utils/           # Utility functions
│   ├── downloads/       # Downloaded files storage
│   └── requirements.txt
├── frontend/            # Web interface
│   ├── index.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
└── README.md
```

## Installation

### Backend Requirements

1. Python 3.8+
2. Install dependencies:

```bash
cd backend
pip install -r requirements.txt
```

### Additional Requirements

- FFmpeg (required by yt-dlp for audio conversion)
  - **Windows**: Download from https://ffmpeg.org/download.html or use `choco install ffmpeg`
  - **macOS**: `brew install ffmpeg`
  - **Linux**: `sudo apt-get install ffmpeg`

## Usage

### Starting the Backend

```bash
cd backend
python app.py
```

The API will run on `http://localhost:5000`

### Starting the Frontend

1. Open `frontend/index.html` in a web browser, or
2. Serve using a local server:

```bash
# Using Python 3
cd frontend
python -m http.server 8000
```

Then visit `http://localhost:8000`

## API Endpoints

### Get Video Information
- **POST** `/api/info`
- Request body: `{"url": "https://youtube.com/watch?v=..."}`
- Response: Video title, duration, thumbnail, uploader

### Download Video
- **POST** `/api/download`
- Request body: `{"url": "...", "audio_only": false}`
- Response: Success message and filename

### List Downloads
- **GET** `/api/downloads`
- Response: List of downloaded files with sizes

### Download File
- **GET** `/api/download-file/<filename>`
- Downloads the specified file

## Configuration

Edit `backend/config.py` to customize:
- Debug mode
- Download folder location
- Allowed file extensions
- Retry attempts

## Troubleshooting

### FFmpeg Not Found
Make sure FFmpeg is installed and added to your system PATH.

### Port Already in Use
Change the port in `backend/app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### CORS Errors
The backend has CORS enabled by default. Frontend requests from any origin are allowed.

## License

MIT License - feel free to use and modify as needed.
