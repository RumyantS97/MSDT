 Клиентский код с логированием
import requests
import socketio

# Настройка логирования для клиента
client_logger = logging.getLogger('client')
client_logger.setLevel(logging.DEBUG)
client_handler = logging.StreamHandler()
client_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
client_logger.addHandler(client_handler)

# Настройки сервера
SERVER_URL = "http://127.0.0.1:5000"
USERNAME = "user1"
PASSWORD = "mypassword"

# HTTP-клиент для авторизации
session = requests.Session()

# Регистрация пользователя
response = session.post(f"{SERVER_URL}/register", json={"username": USERNAME, "password": PASSWORD})
if response.status_code == 201:
    client_logger.info("Registration successful")
else:
    client_logger.warning("Registration failed (possibly already registered): %s", response.json())

# Авторизация через HTTP
response = session.post(f"{SERVER_URL}/login", json={"username": USERNAME, "password": PASSWORD})
if response.status_code == 200:
    client_logger.info("Login successful")
else:
    client_logger.error("Login failed: %s", response.json())
    exit()

# WebSocket-клиент
sio = socketio.Client()

@sio.on('connect')
def on_connect():
    client_logger.info("Connected to the server")

@sio.on('receive_message')
def on_message(data):
    client_logger.info(f"New message from {data['user']}: {data['content']}")

@sio.on('status')
def on_status(data):
    client_logger.info(f"Status: {data['message']}")

@sio.on('error')
def on_error(data):
    client_logger.error(f"Error: {data}")

# Подключение к WebSocket с использованием куки из HTTP-сессии
try:
    sio.connect(SERVER_URL, headers={"Cookie": "; ".join([f"{key}={value}" for key, value in session.cookies.get_dict().items()])})
except Exception as e:
    client_logger.error(f"Unable to connect to the server: {e}")
    exit()

# Основное меню
try:
    while True:
        print("\nOptions:")
        print("1. Send a message")
        print("2. Join a room")
        print("3. Leave a room")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter your message: ")
            sio.emit('send_message', {'message': message})
            client_logger.debug(f"Message sent: {message}")
        elif choice == "2":
            room = input("Enter room name to join: ")
            sio.emit('join', {'room': room})
            client_logger.debug(f"Joining room: {room}")
        elif choice == "3":
            room = input("Enter room name to leave: ")
            sio.emit('leave', {'room': room})
            client_logger.debug(f"Leaving room: {room}")
        elif choice == "4":
            client_logger.info("Exiting...")
            break
        else:
            client_logger.warning("Invalid choice, please try again.")
except KeyboardInterrupt:
    client_logger.info("Disconnected from the server.")
finally:
    sio.disconnect()
