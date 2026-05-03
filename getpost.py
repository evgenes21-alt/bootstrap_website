from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse

hostName = "localhost" # Адрес для доступа по сети интернет
serverPort = 8080 # Порт для доступа по сети интернет

class ContactHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            if self.path == '/':
                # Читаем содержимое HTML‑файла через контекстный менеджер
                with open('contacts.html', 'r', encoding='utf-8') as file:
                    html_content = file.read()
                self.send_response(200)
            else:
                # Для любых других путей возвращаем 404
                with open('404.html', 'r', encoding='utf-8') as file:
                    html_content = file.read()
                self.send_response(404)

            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html_content.encode('utf-8'))

        except FileNotFoundError:
            # Если какой‑то из HTML‑файлов отсутствует
            with open('500.html', 'r', encoding='utf-8') as file:
                html_content = file.read()
            self.send_response(500)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html_content.encode('utf-8'))
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")
            with open('500.html', 'r', encoding='utf-8') as file:
                html_content = file.read()
            self.send_response(500)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html_content.encode('utf-8'))

    def do_POST(self):
        # Получаем длину данных из заголовка
        content_length = int(self.headers.get('Content-Length', 0))
        # Читаем данные из запроса
        post_data = self.rfile.read(content_length)

        # Декодируем и парсим данные (для form-data)
        try:
            decoded_data = urllib.parse.parse_qs(post_data.decode('utf-8'))
            print("Получены POST‑данные:")
            for key, value in decoded_data.items():
                print(f"{key}: {value[0] if value else ''}")
        except UnicodeDecodeError:
            print("Получены бинарные POST‑данные (не удалось декодировать как текст):")
            print(post_data)

        # Отправляем ответ клиенту
        self.send_response(200)
        self.send_header('Content-type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write(b'Data received and printed to console')


def run_server(port=8080):
    server_address = ('', port)
    httpd = HTTPServer(server_address, ContactHandler)
    print(f'Сервер запущен на порту {port}...')
    print('Доступен по адресу: http://localhost:8080')
    httpd.serve_forever()

if __name__ == '__main__':
    run_server()
