import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from src.bench import percentile, probe, summarize_latencies


class OkHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")
    def log_message(self, *args):
        return


def test_percentiles_and_loopback_probe():
    assert percentile([10, 20, 30, 40, 50], 50) == 30
    assert summarize_latencies([1.0, 2.0, 5.0])["p95_ms"] == 5.0
    srv = HTTPServer(("127.0.0.1", 0), OkHandler)
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    try:
        res = probe(f"http://127.0.0.1:{port}/", requests_count=4)
        assert res["count"] == 4 and res["errors"] == 0
    finally:
        srv.shutdown()
