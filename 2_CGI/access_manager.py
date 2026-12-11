#!C:\Python314\python.exe
import sys, io
import os
import html
from urllib.parse import parse_qsl

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, "utf-8")
sys.stdin = io.TextIOWrapper(sys.stdin.buffer, "utf-8")

# Отримання змінних оточення
request = {k: v for k, v in os.environ.items() if k in (
    'REQUEST_METHOD', 'REQUEST_URI', 'QUERY_STRING'
) or k.startswith('HTTP_')}

# Формування HTTP-заголовків
headers = {
    k[5:].replace('_', '-').title(): v
    for k, v in request.items()
    if k.startswith('HTTP_')
}

headers_html = "\n".join(
    f"{html.escape(k)}: {html.escape(v)}"
    for k, v in headers.items()
)

# Формування query params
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

# Перевірка access-token
if query_params.get('access-token', None) != '123':
    print('Status: 403 Forbidden\n')
    sys.stdout.flush()
    os._exit(0)

# Формування HTML для query params
qp = "\n".join(
    f"{html.escape(k)}: {html.escape(str(v))}"
    for k, v in query_params.items()
    if k != 'access-token'
)

path = request['REQUEST_URI'].split('?', 1)[0]

if '.' in path and not path.endswith(('/', '\\')):
    if "../" in path or "..\\" in path:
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

    ext = path[path.rindex('.'):]

    if ext in media_types:
        try:
            with open(f"./static{path}", "rb") as file:
                sys.stdout.buffer.write(
                    f"Content-Type: {media_types[ext]}\r\n\r\n".encode()
                )
                sys.stdout.buffer.write(file.read())

        except OSError:
            pass

        else:
            quit()

# Формування HTML-відповіді
print("Content-Type: text/html; charset=utf-8")
print()

with open("./views/am.html", "r", encoding="utf-8") as file:
    page = file.read()

page = page.replace("{{headers}}", headers_html)
page = page.replace("{{query_params}}", qp)

print(page)
