# Watch Party

A **web-based tool** for syncing videos and real-time chat during virtual watch parties.

## Features
- **Real-time chat** with friends or strangers.
- **Sync videos** from YouTube (or other platforms).
- **Host or join rooms** for watch parties.
- **Live reactions** and user join/leave notifications.

## Technical Architecture
- **Backend:** Python + Flask + Flask-SocketIO (WebSockets for real-time communication).
- **Frontend:** HTML/CSS/JS + Bootstrap (responsive UI) + YouTube IFrame API (video sync).
- **Database:** In-memory storage (for MVP; can be extended to SQLite/Redis).

## Usage
1. **Create or join a room** using a unique Room ID.
2. **Enter a YouTube URL** and click "Sync Video" to start playback.
3. **Chat in real-time** with other users in the room.

## Limitations
- **YouTube Only:** Currently supports YouTube videos (extendable to other platforms).
- **In-Memory Storage:** Rooms are lost on server restart (extendable to persistent storage).

## Future Extensions
- **Screen sharing** for group reactions.
- **Integration with Netflix/Disney+** via browser extensions.
- **Persistent rooms** with SQLite/Redis.

## License
MIT