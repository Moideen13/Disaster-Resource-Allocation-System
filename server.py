"""
================================================================================
DISASTER RESOURCE ALLOCATION SYSTEM (DRAS)
LOCAL WEB SERVER & APPLICATION LAUNCHER
================================================================================
Spins up a lightweight HTTP server using Python's standard library
and automatically opens the rich interactive DSA Frontend in your web browser.
Features automatic port fallback (8000 -> 8001 -> 8002) and cache-control headers.
Zero external dependencies required.
================================================================================
"""

import http.server
import socketserver
import webbrowser
import os
import sys

DEFAULT_PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # Disable caching for live development
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()


def run_server():
    os.chdir(DIRECTORY)
    socketserver.TCPServer.allow_reuse_address = True

    httpd = None
    active_port = DEFAULT_PORT

    # Attempt to bind to DEFAULT_PORT or find next available port
    for port in range(DEFAULT_PORT, DEFAULT_PORT + 25):
        try:
            httpd = socketserver.TCPServer(("", port), Handler)
            active_port = port
            break
        except OSError:
            continue

    if httpd is None:
        print(f"[!] Error: Unable to bind to any port from {DEFAULT_PORT} to {DEFAULT_PORT + 25}.")
        sys.exit(1)

    url = f"http://localhost:{active_port}/index.html"
    print("=" * 75)
    print("   DISASTER RESOURCE ALLOCATION SYSTEM — FRONTEND SERVER ONLINE")
    print("=" * 75)
    print(f"   [+] Server running at: {url}")
    if active_port != DEFAULT_PORT:
        print(f"   [*] Port {DEFAULT_PORT} was in use; automatically switched to port {active_port}")
    print("   [+] Press Ctrl+C in this terminal to stop the server.")
    print("=" * 75)

    try:
        # Automatically open browser
        webbrowser.open(url)
    except Exception:
        pass

    with httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n   [!] Shutting down DRAS server. Goodbye!")
            sys.exit(0)


if __name__ == "__main__":
    run_server()
