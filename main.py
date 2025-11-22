import os
from http.server import BaseHTTPRequestHandler, HTTPServer
import time

hostName = "localhost"
serverPort = 8080


class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        # Получаем путь из запроса
        requested_path = self.path

        # Если запрашивается корень, отдаём contacts.html
        if requested_path == "/":
            requested_path = "/contacts.html"

        # Определяем базовые директории для разных типов контента
        base_dir = os.getcwd()

        # Маппинг путей к соответствующим директориям
        if requested_path.startswith("/css/"):
            content_dir = os.path.join(base_dir, "src", "css")
            requested_path = requested_path[5:]  # Убираем "/css/"
        elif requested_path.startswith("/img/"):
            content_dir = os.path.join(base_dir, "src", "img")
            requested_path = requested_path[5:]  # Убираем "/img/"
        elif requested_path.startswith("/js/"):
            content_dir = os.path.join(base_dir, "src", "js")
            requested_path = requested_path[4:]  # Убираем "/js/"
        else:
            # HTML файлы и всё остальное ищем в content
            content_dir = os.path.join(base_dir, "src", "content")

        # Формируем полный путь к файлу
        full_path = os.path.join(content_dir, requested_path.lstrip("/"))

        try:
            # Определяем тип содержимого по расширению файла
            if requested_path.endswith(".html"):
                content_type = "text/html"
            elif requested_path.endswith(".css"):
                content_type = "text/css"
            elif requested_path.endswith(".js"):
                content_type = "application/javascript"
            elif requested_path.endswith(".jpg") or requested_path.endswith(".jpeg"):
                content_type = "image/jpeg"
            elif requested_path.endswith(".png"):
                content_type = "image/png"
            else:
                content_type = "application/octet-stream"

            # Открываем и читаем файл
            with open(full_path, "rb") as file:
                self.send_response(200)
                self.send_header("Content-type", content_type)
                self.end_headers()
                self.wfile.write(file.read())
        except FileNotFoundError:
            self.send_error(404, "File Not Found: %s" % requested_path)
        except Exception as e:
            self.send_error(500, "Server error: %s" % str(e))


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Server stopped.")