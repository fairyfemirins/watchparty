#!/usr/bin/env python3
"""
Watch Party - A web-based tool for syncing videos and real-time chat.
"""

from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit, join_room, leave_room
import eventlet
import os

# Patch for eventlet
if os.environ.get('FLASK_ENV') == 'development':
    eventlet.monkey_patch()

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*")

# Store active rooms and their video states
rooms = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/create_room', methods=['POST'])
def create_room():
    room_id = request.json.get('room_id')
    if room_id not in rooms:
        rooms[room_id] = {
            'video_url': '',
            'video_time': 0,
            'paused': True,
            'users': set()
        }
        return jsonify({'status': 'success', 'room_id': room_id})
    return jsonify({'status': 'error', 'message': 'Room already exists'})

@socketio.on('join')
def on_join(data):
    room = data['room']
    username = data['username']
    join_room(room)
    rooms[room]['users'].add(username)
    emit('user_joined', {'username': username}, room=room)

@socketio.on('leave')
def on_leave(data):
    room = data['room']
    username = data['username']
    leave_room(room)
    rooms[room]['users'].discard(username)
    emit('user_left', {'username': username}, room=room)

@socketio.on('video_state')
def handle_video_state(data):
    room = data['room']
    if room in rooms:
        rooms[room]['video_url'] = data.get('video_url', rooms[room]['video_url'])
        rooms[room]['video_time'] = data.get('video_time', rooms[room]['video_time'])
        rooms[room]['paused'] = data.get('paused', rooms[room]['paused'])
        emit('sync_video', {
            'video_url': rooms[room]['video_url'],
            'video_time': rooms[room]['video_time'],
            'paused': rooms[room]['paused']
        }, room=room, include_self=False)

@socketio.on('message')
def handle_message(data):
    room = data['room']
    emit('message', {
        'username': data['username'],
        'message': data['message']
    }, room=room)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5007, debug=True)