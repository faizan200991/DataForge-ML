"""Install the exact trusted model release recorded in the checked-in manifest."""
from pathlib import Path, PurePosixPath
from io import BytesIO
import hashlib
import json
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
URL = "https://github.com/faizan200991/DataForge-ML/releases/download/v0.2.0/dataforge-models.zip"

def install(blob: bytes, model_dir: Path):
    manifest = json.loads((model_dir / "manifest.json").read_text(encoding="utf-8"))
    if hashlib.sha256(blob).hexdigest() != manifest["sha256"]:
        raise ValueError("Model archive checksum mismatch; refusing to install")
    with zipfile.ZipFile(BytesIO(blob)) as archive:
        entries = [entry for entry in archive.infolist() if not entry.is_dir()]
        if len(entries) != len(manifest["files"]) or {e.filename for e in entries} != set(manifest["files"]):
            raise ValueError("Unexpected archive members")
        if sum(e.file_size for e in entries) > 50_000_000:
            raise ValueError("Unexpected expanded archive size")
        checked = {}
        for name, digest in manifest["files"].items():
            path = PurePosixPath(name)
            if path.is_absolute() or '..' in path.parts or '\\' in name:
                raise ValueError("Unsafe archive path")
            data = archive.read(name)
            if hashlib.sha256(data).hexdigest() != digest:
                raise ValueError(f"File checksum mismatch: {name}")
            checked[name] = data
        for name, data in checked.items():
            path = model_dir / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    print(f"Verified and installed {len(checked)} release files")

if __name__ == "__main__":
    request = urllib.request.Request(URL, headers={"User-Agent": "DataForge-ML-release-installer"})
    with urllib.request.urlopen(request, timeout=60) as response:
        blob = response.read(5_000_001)
    if len(blob) > 5_000_000:
        raise ValueError("Release archive exceeds size limit")
    install(blob, MODEL_DIR)
