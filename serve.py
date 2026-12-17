"""Local preview server. Run: python3 serve.py, then open http://localhost:8000

Serves this folder and rewrites the deployed site address in HTML files to the
local one, so links written for GitHub Pages work without deploying.

The server stops on its own after TIMEOUT_MINUTES, so it is never left running.
"""
import http.server
import io
import os
import threading

DEPLOYED_URL = "https://giulia248.github.io/Uni_notes/"
PORT = 8000
TIMEOUT_MINUTES = 60


class Handler(http.server.SimpleHTTPRequestHandler):
    def send_head(self):
        path = self.translate_path(self.path)
        if os.path.isdir(path):
            path = os.path.join(path, "index.html")
        if not path.endswith(".html") or not os.path.isfile(path):
            return super().send_head()

        with open(path, encoding="utf-8") as file:
            body = file.read().replace(DEPLOYED_URL, "/").encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        return io.BytesIO(body)


if __name__ == "__main__":
    server = http.server.ThreadingHTTPServer(("", PORT), Handler)

    def stop():
        print(f"\n{TIMEOUT_MINUTES} minutes are over, stopping the server.")
        server.shutdown()

    timer = threading.Timer(TIMEOUT_MINUTES * 60, stop)
    timer.daemon = True
    timer.start()

    print(f"Preview at http://localhost:{PORT}")
    print(f"Stops on its own in {TIMEOUT_MINUTES} minutes, or press Ctrl+C.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping the server.")
    finally:
        timer.cancel()
        server.server_close()
