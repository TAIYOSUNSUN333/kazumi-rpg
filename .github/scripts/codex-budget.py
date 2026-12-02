"""Local upstream for the official Codex Action's Responses proxy."""
import http.client
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MODEL = "gpt-5.4-mini"
MAX_CALLS = 8
MAX_REQUEST_BYTES = 64_000
MAX_OUTPUT_TOKENS = 4096
PATH = "/v1/responses"


class Budget:
    def __init__(self):
        self.remaining = MAX_CALLS
        self.lock = threading.Lock()

    def request(self, raw):
        if len(raw) > MAX_REQUEST_BYTES:
            raise ValueError("input payload limit exceeded")
        body = json.loads(raw)
        if not isinstance(body, dict) or body.get("model") != MODEL:
            raise ValueError("unexpected model")
        if any(body.get(key) for key in ("previous_response_id", "conversation")):
            raise ValueError("server-side conversation state is disabled")
        if any(tool.get("type") not in ("function", "custom") for tool in body.get("tools", [])):
            raise ValueError("hosted tools are disabled")
        with self.lock:
            if self.remaining == 0:
                raise RuntimeError("API request limit exceeded")
            self.remaining -= 1
        body["store"] = False
        body["background"] = False
        body["service_tier"] = "default"
        body["max_output_tokens"] = min(MAX_OUTPUT_TOKENS, body.get("max_output_tokens") or MAX_OUTPUT_TOKENS)
        return json.dumps(body).encode()


class Gateway(BaseHTTPRequestHandler):
    budget = Budget()

    def log_message(self, *_args):
        pass

    def do_GET(self):
        if self.path == "/health":
            self.send_response(204)
            self.end_headers()
        else:
            self.send_error(404)

    def do_POST(self):
        auth = self.headers.get("Authorization", "")
        if self.path != PATH or not auth.startswith("Bearer "):
            self.send_error(403, "Responses endpoint only")
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= MAX_REQUEST_BYTES:
                self.send_error(413, "Input payload limit exceeded")
                return
            body = self.budget.request(self.rfile.read(size))
        except (ValueError, TypeError, AttributeError):
            self.send_error(400, "Request is outside the configured budget or model")
            return
        except RuntimeError:
            self.send_error(429, "This run reached its API request limit")
            return
        upstream = http.client.HTTPSConnection("api.openai.com", timeout=90)
        sent = False
        try:
            upstream.request("POST", PATH, body=body, headers={
                "Authorization": auth, "Content-Type": "application/json",
                "Accept": self.headers.get("Accept", "text/event-stream"),
            })
            with upstream.getresponse() as response:
                self.send_response(response.status)
                self.send_header("Content-Type", response.getheader("Content-Type", "application/json"))
                self.end_headers()
                sent = True
                while chunk := response.read1(8192):
                    self.wfile.write(chunk)
        except OSError:
            if not sent:
                self.send_error(502, "Responses API connection failed")
        finally:
            upstream.close()


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8765), Gateway).serve_forever()
