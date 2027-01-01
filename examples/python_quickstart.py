"""Run synthetic examples via the published client; requires network access."""
import json
from pathlib import Path
from dataforge_ml_client import DataForgeClient, DataForgeError


def main():
    client = DataForgeClient()
    sample = json.loads(Path(__file__).with_name("maintenance.json").read_text())
    try:
        print("Readiness:", client.ready())
        print("Models:", client.models())
        print("Single:", client.predict("maintenance", sample))
        print("Batch:", client.predict_batch("maintenance", [sample, {**sample, "tool_wear": 150}]))
    except DataForgeError as exc:
        raise SystemExit(f"API error: {exc}") from None


if __name__ == "__main__":
    main()
