#!C:\Python314\python.exe
import sys, io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, "utf-8")
sys.stdin = io.TextIOWrapper(sys.stdin.buffer, "utf-8")

# В режимі CGI дані про запит збираються в оточенні запуска скрипта
# (environment): os.environ у форматі ключ:значення
import os

request = {k: v for k, v in os.environ.items() if k in (
    'REQUEST_METHOD', 'REQUEST_URI', 'QUERY_STRING'
) or k.startswith('HTTP_')}

env = "<br>".join(f"{k} = {v}" for k, v in request.items())

# Закладений у .htaccess: access-token=123
query_params = {k: v for k, v in (
    x.split('=', 1) if '=' in x else (x, None)
    for x in request['QUERY_STRING'].split('&'))}

if query_params.get('access-token', None) != '123':
    print('Status: 403 Forbidden\n')  # Заголовок Status змінює код відповіді
    sys.stdout.flush()               # Передаємо буфер обміну
    os._exit(0)                      # Примусово зупиняємо скрипт

qp = "<br>".join(f"{k} = {v}" for k, v in query_params.items())
path = request['REQUEST_URI'].split('?', 1)[0]
if '.' in path and not path.endswith(('/', '\\')):
    if "../" in path or "..\\" in path:
        print('Status: 400 Bad Request\n')
        quit()

    # Формуємо тип контенту + обмежуємо формати файлів
    media_types = {
    '.png': 'image/png',
    '.jpg': 'image/jpeg',
    '.jpeg': 'image/jpeg',
    '.js': 'text/javascript',
    '.css': 'text/css',
    '.html': 'text/html',
    }

    ext = path[path.rindex('.'):]

    if ext in media_types:
        # Перевірка наявності файлу - спроба його відкриття
        try:
            with open(f"./static{path}", "rb") as file:
                sys.stdout.buffer.write(f"Content-Type: {media_types[ext]}\r\n\r\n".encode())
                sys.stdout.buffer.write(file.read())
        except :
            pass
        else:
            quit()

sys.stdout.buffer.write(b"Content-Type: text/html; charset=utf-8\r\n\r\n")

with open("./views/am.html", "rb") as file:
    sys.stdout.buffer.write(file.read())
# with open("./views/am.html", "r", encoding="utf-8") as file:
#     print(file.read())

#print(env, '<br/>', qp, "<hr/>", path, ext)