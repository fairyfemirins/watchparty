# Watch Party - Design Decisions & Rationale

## Problem Statement
Users want to **watch videos together** in real-time while chatting, but existing tools (Teleparty, Kast) are either **paid, closed-source, or lack privacy**. This project provides a **free, open-source alternative** that can be self-hosted.

## Design Decisions

### 1. Backend: Flask + Flask-SocketIO
- **Why Flask?** Lightweight, easy to set up, and ideal for small-scale web apps.
- **Why Flask-SocketIO?** Enables real-time communication with WebSockets, which is **essential for chat and video sync**.
- **Why Eventlet?** Provides asynchronous I/O for WebSockets, improving scalability.

### 2. Frontend: HTML/CSS/JS + Bootstrap
- **Why Bootstrap?** Ensures a **responsive, mobile-friendly UI** with minimal effort.
- **Why YouTube IFrame API?** Simplifies video embedding and syncing across users.

### 3. Real-Time Sync Logic
- **Video State:** The server stores the current video URL, playback time, and pause state for each room.
- **WebSocket Events:** Clients emit `video_state` events when the video is played, paused, or seeked. The server broadcasts these events to all other clients in the room.

### 4. In-Memory Storage
- **Why In-Memory?** Simplifies the MVP by avoiding database setup.
- **Trade-off:** Rooms are lost on server restart. This can be addressed later with **SQLite or Redis**.

## Challenges & Solutions

### 1. Video Sync Latency
- **Challenge:** Network latency can cause sync delays.
- **Solution:** Clients **seek to the exact time** when receiving a `sync_video` event, ensuring all users stay in sync.

### 2. YouTube API Limitations
- **Challenge:** YouTube IFrame API does not support **direct video URL syncing** for all platforms.
- **Solution:** Extract the YouTube video ID from the URL and use `loadVideoById` for playback.

### 3. Scalability
- **Challenge:** In-memory storage does not scale for large numbers of rooms.
- **Solution:** Future work includes **Redis for room persistence** and **horizontal scaling** with multiple servers.

## Future Work
- **Support for More Platforms:** Add integrations for Netflix, Disney+, and Twitch.
- **Persistent Rooms:** Store rooms in SQLite or Redis for long-term use.
- **User Authentication:** Add login via Google/GitHub for personalized profiles.
- **Screen Sharing:** Enable live reactions with screen sharing.

## License
MIT