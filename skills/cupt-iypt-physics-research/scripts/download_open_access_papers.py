#!/usr/bin/env python3
"""Download confirmed open-access PDF URLs from a JSON manifest."""

import argparse
import json
import pathlib
import re
import urllib.request


def safe_name(value: str) -> str:
    value = re.sub(r"[^A-Za-z0-9._-]+", "_", value.strip())
    return value.strip("._") or "paper"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", help="JSON array with id, pdf_url, and optional filename")
    parser.add_argument("--output", default="literature/pdfs")
    parser.add_argument("--timeout", type=int, default=30)
    args = parser.parse_args()

    records = json.loads(pathlib.Path(args.manifest).read_text(encoding="utf-8"))
    output = pathlib.Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    results = []

    for item in records:
        url = item.get("pdf_url", "")
        result = {"id": item.get("id"), "pdf_url": url}
        if not url.lower().startswith(("http://", "https://")):
            result.update(status="failed", reason="missing or invalid PDF URL")
            results.append(result)
            continue
        filename = safe_name(item.get("filename") or item.get("id") or "paper") + ".pdf"
        target = output / filename
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "CUPT-IYPT-research/1.0"})
            with urllib.request.urlopen(request, timeout=args.timeout) as response:
                data = response.read()
                content_type = response.headers.get("Content-Type", "").lower()
            if not data.startswith(b"%PDF") and "application/pdf" not in content_type:
                raise ValueError("response is not a PDF")
            target.write_bytes(data)
            result.update(status="downloaded", local_file=str(target), bytes=len(data))
        except Exception as exc:  # Preserve each failure in the machine-readable log.
            result.update(status="failed", reason=str(exc))
        results.append(result)

    log_path = output.parent / "download_results.json"
    log_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(log_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
