
class CgiRequest:
    def __init__(self, method, path, headers, query_params):
        self.method = method
        self.path = path
        self.headers = headers
        self.query_params = query_params
