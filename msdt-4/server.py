import logging
from flask import Flask, request, jsonify, session
from flask_session import Session
from flask_socketio import SocketIO, emit, join_room, leave_room
import uuid

# Настройка логирования
logging.basicConfig(
    level=logging.DEBUG,  # Уровень логирования (DEBUG для максимальной детализации)
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()  # Логирование в консоль
    ]
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = 'supersecretkey'

# 1) Используем "filesystem", чтобы избежать ошибки Unrecognized value
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

socketio = SocketIO(app, manage_session=True)

users = {}

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    logger.debug(f"Register request received for username: {username}")

    if not username or not password:
        logger.warning("Username and password are required")
        return jsonify({'error': 'Username and password are required'}), 400

    if username in users:
        logger.warning(f"Attempt to register existing user: {username}")
        return jsonify({'error': 'User already exists'}), 400

    users[username] = password
    logger.info(f"User registered successfully: {username}")
    return jsonify({'message': 'User registered successfully'}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    logger.debug(f"Login request received for username: {username}")

    if not username or not password:
        logger.warning("Username and password are required")
        return jsonify({'error': 'Username and password are required'}), 400

    if username not in users or users[username] != password:
        logger.warning(f"Invalid login attempt for username: {username}")
        return jsonify({'error': 'Invalid username or password'}), 401

    session['user'] = username
    logger.info(f"User logged in successfully: {username}")
    return jsonify({'message': 'Login successful'}), 200

@app.route('/logout', methods=['POST'])
def logout():
    username = session.pop('user', None)
    logger.info(f"User logged out: {username}")
    return jsonify({'message': 'Logout successful'}), 200

@socketio.on('send_message')
def handle_send_message(data):
    if 'user' not in session:
        logger.error("Unauthorized attempt to send a message")
        emit('error', {'error': 'Unauthorized'}, to=request.sid)
        return

    username = session['user']
    message_content = data.get('message')

    if not message_content:
        logger.error("Message content is missing")
        emit('error', {'error': 'Message content is required'}, to=request.sid)
        return

    message = {
        'id': str(uuid.uuid4()),
        'user': username,
        'content': message_content
    }
    logger.info(f"Message sent by {username}: {message_content}")
    emit('receive_message', message, broadcast=True)

@socketio.on('join')
def handle_join(data):
    if 'user' not in session:
        logger.error("Unauthorized attempt to join a room")
        emit('error', {'error': 'Unauthorized'}, to=request.sid)
        return

    room = data.get('room')
    if not room:
        logger.error("Room name is missing in join request")
        emit('error', {'error': 'Room name is required'}, to=request.sid)
        return

    join_room(room)
    logger.info(f"{session['user']} joined room {room}")
    emit('status', {'message': f'{session["user"]} has joined the room {room}'}, room=room)

@socketio.on('leave')
def handle_leave(data):
    if 'user' not in session:
        logger.error("Unauthorized attempt to leave a room")
        emit('error', {'error': 'Unauthorized'}, to=request.sid)
        return

    room = data.get('room')
    if not room:
        logger.error("Room name is missing in leave request")
        emit('error', {'error': 'Room name is required'}, to=request.sid)
        return

    leave_room(room)
    logger.info(f"{session['user']} left room {room}")
    emit('status', {'message': f'{session["user"]} has left the room {room}'}, room=room)

if __name__ == '__main__':
    logger.info("Starting Flask-SocketIO server...")
    socketio.run(app, debug=True)
