"""Status Api: a tiny standard-library JSON API."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
ITEMS = ["Queued", "Active", "Complete"]
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health": payload, status = {"status":"ok"}, 200
        elif self.path == "/items": payload, status = {"items": ITEMS, "count": len(ITEMS)}, 200
        else: payload, status = {"error":"not found", "routes":["/health","/items"]}, 404
        body = json.dumps(payload, ensure_ascii=False).encode()
        self.send_response(status); self.send_header("Content-Type","application/json; charset=utf-8"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
if __name__ == "__main__":
    print("Listening on http://localhost:8000")
    HTTPServer(("127.0.0.1",8000), Handler).serve_forever()
