#!C:\Python314\python.exe

import sys, io
import os
import html
from urllib.parse import parse_qsl
from cgi_request import CgiRequest

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, "utf-8")
sys.stdin = io.TextIOWrapper(sys.stdin.buffer, "utf-8")


def quit():
    sys.stdout.flush()
    os._exit(0)


# Отримання необхідних змінних оточення
request = {
    k: v for k, v in os.environ.items()
    if k in (
        'REQUEST_METHOD',
        'REQUEST_URI',
        'QUERY_STRING'
    ) or k.startswith('HTTP_')
}


# Формування HTTP-заголовків
headers = {
    k[5:].replace('_', '-').title(): v
    for k, v in request.items()
    if k.startswith('HTTP_')
}


# Формування параметрів запиту
# При дублюванні ключа створюється список
query_params = {}

for key, value in parse_qsl(
    request.get('QUERY_STRING', ''),
    keep_blank_values=True
):
    if key not in query_params:
        query_params[key] = value

    elif isinstance(query_params[key], list):
        query_params[key].append(value)

    else:
        query_params[key] = [query_params[key], value]


# Перевірка токена диспетчера доступу
if query_params.get('access-token') != '123':
    print('Status: 403 Forbidden\n')
    quit()


# Видалення службового токена
query_params.pop('access-token', None)


# Отримання шляху без рядка запиту
path = request['REQUEST_URI'].split('?', 1)[0]


# Створення об'єкта CgiRequest
# QUERY_STRING та access-token не передаються
cgi_request = CgiRequest(
    method=request['REQUEST_METHOD'],
    path=path,
    headers=headers,
    query_params=query_params
)


# Видалення початкового словника змінних оточення
del request


# Обробка статичних ресурсів
if '.' in cgi_request.path and not cgi_request.path.endswith(('/', '\\')):

    if "../" in cgi_request.path or "..\\" in cgi_request.path:
        print('Status: 400 Bad Request\n')
        quit()

    media_types = {
        '.png': 'image/png',
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.js': 'text/javascript',
        '.css': 'text/css',
        '.html': 'text/html',
    }

    ext = cgi_request.path[cgi_request.path.rindex('.'):]

    if ext in media_types:
        try:
            with open(f"./static{cgi_request.path}", "rb") as file:
                sys.stdout.buffer.write(
                    f"Content-Type: {media_types[ext]}\r\n\r\n".encode()
                )
                sys.stdout.buffer.write(file.read())

        except OSError:
            pass

        else:
            quit()

# -- кінець роботи зі статичними файлами


# Формування HTML для заголовків
headers_html = "\n".join(
    f"{html.escape(k)}: {html.escape(v)}"
    for k, v in cgi_request.headers.items()
)


# Формування HTML для параметрів запиту
qp = "\n".join(
    f"{html.escape(k)}: {html.escape(str(v))}"
    for k, v in cgi_request.query_params.items()
)


# Внутрішня маршрутизація
# /ctrl/action/{id}, /lang/ctrl/slug, /ctrl?params


# Формування HTML-відповіді
print("Content-Type: text/html; charset=utf-8")
print()

with open("./views/am.html", "r", encoding="utf-8") as file:
    page = file.read()


page = page.replace("{{headers}}", headers_html)
page = page.replace("{{query_params}}", qp)

request_info = "\n".join(
    f"{k}: {v}"
    for k, v in vars(cgi_request).items()
)

page = page.replace(
    "{{request_info}}",
    html.escape(request_info)
)

print(page)

quit()
