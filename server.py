from http.server import BaseHTTPRequestHandler
from http_types import HttpRequest, RouteNotFoundError, MethodNotAllowedError
import urllib.parse


def create_request_handler(router):
    class CustomHTTPRequestHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            self._handle_request("GET")

        def do_POST(self):
            self._handle_request("POST")

        def do_PUT(self):
            self._handle_request("PUT")

        def do_DELETE(self):
            self._handle_request("DELETE")

        def _handle_request(self, method_str):
            parsed_url = urllib.parse.urlparse(self.path)
            path = parsed_url.path
            query_params = urllib.parse.parse_qs(parsed_url.query)

            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8') if content_length > 0 else ""
            headers = {name: value for name, value in self.headers.items()}

            req = HttpRequest(
                method=method_str,
                path=path,
                query_params=query_params,
                headers=headers,
                body=body
            )

            try:
                match_result = router.match(method_str, path)
                # Wywołanie handlera przypisanego do trasy z przekazaniem parametrów dynamicznych
                response = match_result.route.handler(req, **match_result.params)
                self._send_response(response)
            except RouteNotFoundError:
                self._send_error_response(404, "Not Found")
            except MethodNotAllowedError as e:
                allowed_str = ", ".join([m.value for m in e.allowed_methods])
                self._send_error_response(405, "Method Not Allowed", {"Allow": allowed_str})
            except Exception as e:
                self._send_error_response(500, f"Internal Server Error: {str(e)}")

        def _send_response(self, response):
            self.send_response(response.status_code)
            for header, value in response.headers.items():
                self.send_header(header, value)
            self.end_headers()

            if isinstance(response.body, str):
                self.wfile.write(response.body.encode('utf-8'))
            elif isinstance(response.body, bytes):
                self.wfile.write(response.body)

        def _send_error_response(self, status_code, message, extra_headers=None):
            self.send_response(status_code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            if extra_headers:
                for k, v in extra_headers.items():
                    self.send_header(k, v)
            self.end_headers()
            error_body = f'{{"error": "{message}"}}'.encode('utf-8')
            self.wfile.write(error_body)

        def log_message(self, format, *args):
            # Wyciszenie domyślnych logów serwera dla czytelności konsoli
            return

    return CustomHTTPRequestHandler