#!/usr/bin/env python3
"""
Simple web server wrapper to serve the index.html file.
Run this to access the frontend at http://127.0.0.1:8080
"""

import http.server
import socketserver
import os
import webbrowser
from pathlib import Path

PORT = 8080
SCRIPT_DIR = Path(__file__).parent

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/' or self.path == '':
            self.path = '/index.html'
        return super().do_GET()

os.chdir(SCRIPT_DIR)

print("=" * 70)
print("🏛️  Archaeological Image Processing - Frontend Server")
print("=" * 70)
print()
print("📍 Frontend URL: http://127.0.0.1:8080")
print("📍 Backend URL: http://127.0.0.1:8000")
print()
print("Make sure backend is running with:")
print("  python -m uvicorn main:app --host 127.0.0.1 --port 8000")
print()

with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
    print(f"✅ Frontend server started on port {PORT}")
    print("Press Ctrl+C to stop")
    print()
    
    try:
        # Try to open browser automatically
        webbrowser.open(f'http://127.0.0.1:{PORT}')
        print("Browser opening...")
    except:
        print(f"Open http://127.0.0.1:{PORT} in your browser")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\nShutting down...")
