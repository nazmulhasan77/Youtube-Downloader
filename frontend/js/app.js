const API_BASE_URL = 'http://localhost:5000/api';

// DOM Elements
const urlInput = document.getElementById('urlInput');
const infoBtn = document.getElementById('infoBtn');
const downloadBtn = document.getElementById('downloadBtn');
const audioOnlyCheckbox = document.getElementById('audioOnly');
const videoInfo = document.getElementById('videoInfo');
const status = document.getElementById('status');
const progress = document.getElementById('progress');
const downloadsList = document.getElementById('downloadsList');
const refreshBtn = document.getElementById('refreshBtn');
const clearBtn = document.getElementById('clearBtn');

// Event Listeners
infoBtn.addEventListener('click', getVideoInfo);
downloadBtn.addEventListener('click', downloadVideo);
refreshBtn.addEventListener('click', loadDownloads);
clearBtn.addEventListener('click', clearAllDownloads);
urlInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') getVideoInfo();
});

async function getVideoInfo() {
    const url = urlInput.value.trim();

    if (!url) {
        showStatus('Please enter a URL', 'error');
        return;
    }

    showStatus('Fetching video info...', 'info');

    try {
        const response = await fetch(`${API_BASE_URL}/info`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url })
        });

        const data = await response.json();

        if (data.status === 'success') {
            displayVideoInfo(data);
            showStatus('Video info loaded', 'success');
        } else {
            showStatus(data.message || 'Failed to fetch video info', 'error');
        }
    } catch (error) {
        showStatus('Error: ' + error.message, 'error');
    }
}

function displayVideoInfo(data) {
    document.getElementById('thumbnail').src = data.thumbnail || '';
    document.getElementById('title').textContent = data.title || 'Unknown';
    document.getElementById('uploader').textContent = `By: ${data.uploader || 'Unknown'}`;
    document.getElementById('duration').textContent = `Duration: ${formatDuration(data.duration)} minutes`;

    videoInfo.classList.remove('hidden');
}

function formatDuration(seconds) {
    if (!seconds) return '0';
    const minutes = Math.floor(seconds / 60);
    return minutes.toString();
}

async function downloadVideo() {
    const url = urlInput.value.trim();
    const audioOnly = audioOnlyCheckbox.checked;

    if (!url) {
        showStatus('Please enter a URL', 'error');
        return;
    }

    showStatus('Starting download...', 'info');
    progress.classList.remove('hidden');
    downloadBtn.disabled = true;

    try {
        const response = await fetch(`${API_BASE_URL}/download`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url, audio_only: audioOnly })
        });

        const data = await response.json();

        if (data.status === 'success') {
            showStatus('Download completed!', 'success');
            await loadDownloads();
        } else {
            showStatus(data.message || 'Download failed', 'error');
        }
    } catch (error) {
        showStatus('Error: ' + error.message, 'error');
    } finally {
        progress.classList.add('hidden');
        downloadBtn.disabled = false;
    }
}

async function loadDownloads() {
    try {
        const response = await fetch(`${API_BASE_URL}/downloads`);
        const data = await response.json();

        if (data.status === 'success') {
            displayDownloads(data.files);
        }
    } catch (error) {
        console.error('Error loading downloads:', error);
    }
}

function displayDownloads(files) {
    downloadsList.innerHTML = '';

    if (files.length === 0) {
        downloadsList.innerHTML = '<p style="color: #999; text-align: center;">No downloads yet</p>';
        return;
    }

    files.forEach(file => {
        const item = document.createElement('div');
        item.className = 'download-item';
        item.innerHTML = `
            <div class="download-item-info">
                <div class="download-item-name">${escapeHtml(file.name)}</div>
                <div class="download-item-size">${formatFileSize(file.size)}</div>
            </div>
            <div class="download-item-actions">
                <button class="btn btn-primary btn-download-item" onclick="downloadFile('${escapeHtml(file.name)}')">Download</button>
                <button class="btn btn-danger btn-download-item" onclick="deleteFile('${escapeHtml(file.name)}')">Delete</button>
            </div>
        `;
        downloadsList.appendChild(item);
    });
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

async function downloadFile(filename) {
    try {
        window.location.href = `${API_BASE_URL}/download-file/${encodeURIComponent(filename)}`;
    } catch (error) {
        showStatus('Error downloading file: ' + error.message, 'error');
    }
}

async function deleteFile(filename) {
    if (confirm(`Delete ${filename}?`)) {
        try {
            // This would require a delete endpoint to be added to the backend
            showStatus('Delete functionality not yet implemented', 'info');
        } catch (error) {
            showStatus('Error deleting file: ' + error.message, 'error');
        }
    }
}

async function clearAllDownloads() {
    if (confirm('Clear all downloads? This cannot be undone.')) {
        try {
            showStatus('Clear all functionality not yet implemented', 'info');
        } catch (error) {
            showStatus('Error clearing downloads: ' + error.message, 'error');
        }
    }
}

function showStatus(message, type) {
    status.textContent = message;
    status.className = `status ${type}`;

    setTimeout(() => {
        status.className = 'status hidden';
    }, 5000);
}

// Load downloads on page load
document.addEventListener('DOMContentLoaded', loadDownloads);
