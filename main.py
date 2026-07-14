# Импорт встроенной библиотеки для работы веб-сервера
from http.server import BaseHTTPRequestHandler, HTTPServer
import os  # для построения правильного пути к файлу

# Для начала определим настройки запуска
hostName = "localhost"  # Адрес для доступа по сети
serverPort = 8080  # Порт для доступа по сети


class MyServer(BaseHTTPRequestHandler):
    """
        Специальный класс, который отвечает за
        обработку входящих запросов от клиентов
    """

    def do_GET(self):
        """ Метод для обработки входящих GET-запросов """

        # 1. Задаем путь к файлу контактов относительно корня проекта
        file_path = os.path.join("src", "app", "templates", "contacts.html")

        # 2. Читаем содержимое HTML-файла, как требует Задание 2
        with open(file_path, "r", encoding="utf-8") as file:
            html_content = file.read()

        self.send_response(200)  # Отправка кода ответа

        # 3. ЗАМЕНА: По заданию меняем application/json на text/html (добавив кодировку utf-8)
        # self.send_header("Content-type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(bytes(html_content, "utf-8"))))
        self.end_headers()  # Завершение формирования заголовков ответа

        # 4. ЗАМЕНА: Вместо JSON-строки отправляем браузеру прочитанный HTML-код страницы
        self.wfile.write(bytes(html_content, "utf-8"))  # Тело ответа


if __name__ == "__main__":
    # Инициализация веб-сервера, который будет по заданным параметрам в сети
    # принимать запросы и отправлять их на обработку специальному классу, который был описан выше
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        # Cтарт веб-сервера в бесконечном цикле прослушивания входящих запросов
        webServer.serve_forever()
    except KeyboardInterrupt:
        # Корректный способ остановить сервер в консоли через сочетание клавиш Ctrl + C
        pass

    # Корректная остановка веб-сервера, чтобы он освободил адрес и порт в сети, которые занимал
    webServer.server_close()
    print("Server stopped.")