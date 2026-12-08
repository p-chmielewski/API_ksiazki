from enum import Enum
import json


class HttpMethod(Enum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"


class HttpRequest:
    def __init__(self, method, path, query_params=None, headers=None, body=""):
        if isinstance(method, HttpMethod):
            self.method = method
        else:
            self.method = HttpMethod(method.upper())
        self.path = path
        self.query_params = query_params or {}
        self.headers = headers or {}
        self.body = body

    def __repr__(self):
        return f"HttpRequest(method={self.method.value}, path='{self.path}')"


class HttpResponse:
    def __init__(self, status_code=200, headers=None, body=""):
        self.status_code = status_code
        self.headers = headers or {}
        self.body = body

    @classmethod
    def json(cls, dane, status=200):
        body_str = json.dumps(dane, ensure_ascii=False)
        headers = {"Content-Type": "application/json; charset=utf-8"}
        return cls(status_code=status, headers=headers, body=body_str)

    def __repr__(self):
        return f"HttpResponse(status_code={self.status_code})"


class Route:
    def __init__(self, pattern, methods, handler, name):
        self.pattern = pattern

        if isinstance(methods, HttpMethod):
            self.methods = {methods}
        elif isinstance(methods, str):
            self.methods = {HttpMethod(methods.upper())}
        else:
            self.methods = {m if isinstance(m, HttpMethod) else HttpMethod(m.upper()) for m in methods}

        self.handler = handler
        self.name = name
        self.segments = self._validate_and_parse_pattern(pattern)

    def _validate_and_parse_pattern(self, pattern):
        if not pattern.startswith("/"):
            raise ValueError("Wzorzec ścieżki musi zaczynać się od '/'")

        raw_segments = pattern.strip("/").split("/") if pattern != "/" else []


        seen_params = set()
        parsed_segments = []

        for seg in raw_segments:
            if seg.startswith("<") and seg.endswith(">"):
                param_name = seg[1:-1].strip()
                if not param_name:
                    raise ValueError(f"Pusta nazwa parametru dynamicznego we wzorcu: {pattern}")
                if param_name in seen_params:
                    raise ValueError(f"Zduplikowana nazwa parametru '{param_name}' w trasie {pattern}")
                seen_params.add(param_name)
                parsed_segments.append((True, param_name))  # (is_dynamic, name)
            else:
                if "<" in seg or ">" in seg:
                    raise ValueError(f"Niepoprawny segment dynamiczny: {seg} w trasie {pattern}")
                parsed_segments.append((False, seg))  # (is_static, value)

        return parsed_segments

    def __repr__(self):
        methods_str = ", ".join([m.value for m in self.methods])
        handler_name = getattr(self.handler, "__name__", str(self.handler))
        return f"Trasa {methods_str} {self.pattern} -> {handler_name}"


class RouteNotFoundError(Exception):
    def __init__(self, path):
        self.path = path
        super().__init__(f"Nie znaleziono trasy dla ścieżki: {path}")


class MethodNotAllowedError(Exception):
    def __init__(self, path, method, allowed_methods):
        self.path = path
        self.method = method
        self.allowed_methods = allowed_methods
        allowed_str = ", ".join([m.value if isinstance(m, HttpMethod) else str(m) for m in allowed_methods])
        super().__init__(f"Metoda {method} niedozwolona dla ścieżki {path}. Dozwolone: {allowed_str}")