import re
from http_types import HttpMethod, RouteNotFoundError, MethodNotAllowedError


class Route:
    def __init__(self, compiled, methods, handler, name, path):
        self.compiled = compiled
        self.methods = methods
        self.handler = handler
        self.name = name
        self.path = path


class RouteMatch:
    def __init__(self, route, params):
        self.route = route
        self.params = params


class Router:
    def __init__(self):
        self.routes = []


class RegexRouter(Router):
    def __init__(self):
        super().__init__()
        self.routes = []
        self.probki_regex = 0

    def add_route(self, path, method, handler, name=None):
        methods_set = {method} if isinstance(method, HttpMethod) else {HttpMethod(m) for m in method}

        segments = re.findall(r'<(\w+)>', path)
        if len(segments) != len(set(segments)):
            raise ValueError(f"Zduplikowany segment dynamiczny we wzorcu: {path}")

        pattern_regex = re.sub(r'<(\w+)>', r'(?P<\1>[^/]+)', path)
        pattern_regex = f"^{pattern_regex}$"

        try:
            compiled = re.compile(pattern_regex)
        except re.error as e:
            raise ValueError(f"Niepoprawny wzorzec wyrażenia regularnego: {e}")

        route = Route(compiled, methods_set, handler, name, path)
        self.routes.append(route)

    def match(self, method, path):
        self.probki_regex = 0

        if isinstance(method, str):
            method = HttpMethod(method)

        path_matched = False
        allowed_methods = set()

        for route in self.routes:
            self.probki_regex += 1
            match_result = route.compiled.match(path)

            if match_result:
                path_matched = True
                if route.methods:
                    allowed_methods.update(route.methods)

                if not route.methods or method in route.methods:
                    params = match_result.groupdict() if match_result else {}
                    return RouteMatch(route, params)

        if path_matched:
            raise MethodNotAllowedError(
                path=path, method=method, allowed_methods=allowed_methods
            )

        raise RouteNotFoundError(path)