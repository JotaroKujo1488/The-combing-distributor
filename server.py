"""Termux worker on the Android phone."""
import json, socketserver, time
from config import HOST, PORT, MAX_LINE_BYTES
from zadachi import sum_squares
class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        while True:
            raw = self.rfile.readline(MAX_LINE_BYTES + 1)
            if not raw: return
            try:
                if len(raw) > MAX_LINE_BYTES or not raw.endswith(b"\n"): raise ValueError("request too large")
                req = json.loads(raw.decode())
                if not isinstance(req, dict) or req.get("command") != "sum_squares": raise ValueError("unknown command")
                began = time.perf_counter()
                answer = {"result":sum_squares(req.get("start"), req.get("end")), "worker_time":time.perf_counter()-began}
            except (UnicodeDecodeError, json.JSONDecodeError, ValueError, TypeError) as exc:
                answer = {"error":str(exc)}
            self.wfile.write((json.dumps(answer, separators=(",", ":"))+"\n").encode())
            self.wfile.flush()
class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True
def main():
    with Server((HOST, PORT), Handler) as server:
        print(f"Phone worker listening on {HOST}:{PORT}", flush=True)
        try: server.serve_forever()
        except KeyboardInterrupt: print("\nWorker stopped")
if __name__ == "__main__": main()
