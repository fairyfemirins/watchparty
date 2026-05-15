# Watch Party - Reproducible Setup Guide

## Prerequisites
- Python 3.8+
- pip
- A modern web browser (Chrome, Firefox, Edge)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/fairyfemirins/watchparty.git
cd watchparty
```

### 2. Create a Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate  # Windows
```

### 3. Install Dependencies
```bash
pip install flask flask-socketio eventlet
```

### 4. Run the Server
```bash
python3 app.py
```

### 5. Access the App
Open your browser and navigate to:
```
http://localhost:5007
```

## Usage

### 1. Create a Room
- Enter a **Room ID** (e.g., `testroom`).
- Click **"Create Room"**.

### 2. Join a Room
- Enter the same **Room ID**.
- Click **"Join Room"**.

### 3. Sync a Video
- Enter a **YouTube URL** (e.g., `https://www.youtube.com/watch?v=dQw4w9WgXcQ`).
- Click **"Sync Video"**.

### 4. Chat in Real-Time
- Type a message in the chat box and press **"Send"**.

## Troubleshooting

### 1. Port Already in Use
If port `5007` is already in use, change the port in `app.py`:
```python
socketio.run(app, host='0.0.0.0', port=5008, debug=True)
```

### 2. YouTube Video Not Loading
- Ensure the URL is a **valid YouTube link** (e.g., `https://www.youtube.com/watch?v=dQw4w9WgXcQ`).
- Check the browser console for errors.

### 3. Chat Not Working
- Ensure **WebSocket connections** are not blocked by firewalls or ad blockers.
- Check the server logs for errors.

## License
MIT