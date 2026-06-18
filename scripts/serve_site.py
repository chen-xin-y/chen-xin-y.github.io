#!/usr/bin/env python3

import argparse
import os
import re
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class RangeRequestHandler(SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def send_head(self):
        path = self.translate_path(self.path)
        if os.path.isdir(path):
            return super().send_head()

        try:
            source = open(path, "rb")
        except OSError:
            self.send_error(404, "File not found")
            return None

        size = os.fstat(source.fileno()).st_size
        start = 0
        end = size - 1
        status = 200

        range_header = self.headers.get("Range")
        if range_header:
            match = re.fullmatch(r"bytes=(\d*)-(\d*)", range_header.strip())
            if not match:
                source.close()
                self.send_error(416, "Invalid range")
                return None

            first, last = match.groups()
            if first:
                start = int(first)
                end = min(int(last), end) if last else end
            elif last:
                length = min(int(last), size)
                start = size - length

            if start > end or start >= size:
                source.close()
                self.send_response(416)
                self.send_header("Content-Range", f"bytes */{size}")
                self.end_headers()
                return None

            status = 206
            source.seek(start)

        self.send_response(status)
        self.send_header("Content-Type", self.guess_type(path))
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(end - start + 1))
        if status == 206:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Last-Modified", self.date_time_string(os.path.getmtime(path)))
        self.end_headers()
        self._range_length = end - start + 1
        return source

    def copyfile(self, source, outputfile):
        try:
            remaining = getattr(self, "_range_length", None)
            if remaining is None:
                return super().copyfile(source, outputfile)

            while remaining:
                chunk = source.read(min(64 * 1024, remaining))
                if not chunk:
                    break
                outputfile.write(chunk)
                remaining -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            # Browsers routinely cancel media range requests while seeking.
            return


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--directory", default="_site")
    parser.add_argument("--port", type=int, default=4000)
    args = parser.parse_args()

    handler = lambda *handler_args, **kwargs: RangeRequestHandler(
        *handler_args, directory=args.directory, **kwargs
    )
    server = ThreadingHTTPServer(("0.0.0.0", args.port), handler)
    print(f"Serving {args.directory} on http://0.0.0.0:{args.port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
