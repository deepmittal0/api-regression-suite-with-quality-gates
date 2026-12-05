"""Exercise the quality gate with HTTP responses from a local fixture."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import sqlite3
from threading import Thread
from urllib.error import HTTPError
from urllib.request import urlopen

QUERY = Path(__file__).resolve().parents[1] / "example/report.sql"


class FixtureHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200 if self.path == "/health" else 404)
        self.end_headers()


def test_http_status_contracts():
    with HTTPServer(("127.0.0.1", 0), FixtureHandler) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            observations = []
            for route, expected in [("/health", 200), ("/missing", 404)]:
                try:
                    with urlopen(f"http://127.0.0.1:{server.server_port}{route}", timeout=2) as response:
                        observed = response.status
                except HTTPError as error:
                    observed = error.code
                    error.close()
                observations.append((route, expected, observed))
        finally:
            server.shutdown()
            worker.join()

    with sqlite3.connect(":memory:") as database:
        database.execute("CREATE TABLE observations(route, expected, observed)")
        database.executemany("INSERT INTO observations VALUES (?, ?, ?)", observations)
        assert all(row[3] for row in database.execute(QUERY.read_text()))
        database.execute("UPDATE observations SET observed=500 WHERE route='/missing'")
        failed = [row[0] for row in database.execute(QUERY.read_text()) if not row[3]]
        assert failed == ["/missing"]
