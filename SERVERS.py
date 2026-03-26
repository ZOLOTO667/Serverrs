import socket


def start_simple_server(host='0.0.0.0', port=8888):
    """Простой сервер для обработки сообщений"""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        server.bind((host, port))
        server.listen(1)
        print(f"Сервер запущен на {host}:{port}")
        print("Ожидание подключения...")

        # Принимаем одно подключение
        client_socket, address = server.accept()
        print(f"Клиент подключился: {address}")

        while True:
            # Получаем сообщение от клиента
            data = client_socket.recv(1024)
            if not data:
                break

            message = data.decode('utf-8')
            print(f"Клиент: {message}")

            # Формируем ответ
            if message.lower() == 'exit':
                response = "До свидания!"
                client_socket.send(response.encode('utf-8'))
                break
            elif message.lower() == 'привет':
                response = "Привет! Как дела?"
            elif message.lower() == 'пока':
                response = "Пока! Хорошего дня!"
            else:
                response = f"Я получил: {message}"

            print(f"Сервер: {response}")
            client_socket.send(response.encode('utf-8'))

    except KeyboardInterrupt:
        print("\nСервер остановлен")
    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        client_socket.close()
        server.close()
        print("Сервер закрыт")
        start_simple_server()


if __name__ == "__main__":
    start_simple_server()