"""Command-line interface; JSON output on success, errors on stderr."""
import argparse
import json
import sys
from pathlib import Path
from . import __version__, DataForgeClient, DataForgeError
from .client import DEFAULT_URL, MODEL_KEYS


def main(argv=None):
    p = argparse.ArgumentParser(prog="dataforge-ml", description="DataForge ML educational inference client")
    p.add_argument("--version", action="version", version=__version__)
    p.add_argument("--base-url", default=DEFAULT_URL)
    p.add_argument("--timeout", type=float, default=90)
    sub = p.add_subparsers(dest="command", required=True)
    for name in ("health", "ready", "models"):
        sub.add_parser(name)
    for name in ("schema", "metrics", "predict", "batch"):
        cmd = sub.add_parser(name)
        cmd.add_argument("model", choices=sorted(MODEL_KEYS))
        if name in {"predict", "batch"}:
            cmd.add_argument("file", type=Path, help="JSON object or array of feature dictionaries")
    sub.add_parser("url").add_argument("url")
    sub.add_parser("urls").add_argument("file", type=Path, help="JSON array of URL strings")
    args = p.parse_args(argv)
    try:
        client = DataForgeClient(args.base_url, args.timeout)
        action = args.command
        if action in {"health", "ready", "models"}:
            result = getattr(client, action)()
        elif action in {"schema", "metrics"}:
            result = getattr(client, action)(args.model)
        elif action == "url":
            result = client.predict_url(args.url)
        else:
            with args.file.open("rb") as f:
                raw = f.read(262145)
            if len(raw) > 262144:
                raise ValueError("Input file exceeds 256 KiB")
            payload = json.loads(raw)
            if action == "urls":
                result = client.predict_urls(payload)
            elif action == "batch":
                result = client.predict_batch(args.model, payload)
            else:
                result = client.predict(args.model, payload)
        print(json.dumps(result, indent=2, ensure_ascii=True))
        return 0
    except (DataForgeError, ValueError, TypeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
