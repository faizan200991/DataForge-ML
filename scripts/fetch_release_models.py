"""Install the exact trusted model release recorded in the checked-in manifest."""
from pathlib import Path, PurePosixPath
from io import BytesIO
import hashlib
import json
import os
import stat
import tempfile
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
URL = "https://github.com/faizan200991/DataForge-ML/releases/download/v0.2.0/dataforge-models.zip"
MAX_ARCHIVE_BYTES = 5_000_000
MAX_EXPANDED_BYTES = 50_000_000
_READ_CHUNK_BYTES = 65_536


def _is_unsafe_path(name: str) -> bool:
    if not name or "\x00" in name or "\\" in name or ":" in name:
        return True
    if name.startswith("./") or "/./" in name or name.endswith("/.") or name == ".":
        return True
    path = PurePosixPath(name)
    return path.is_absolute() or ".." in path.parts or "." in path.parts


def _is_symlink(entry: zipfile.ZipInfo) -> bool:
    mode = entry.external_attr >> 16
    return stat.S_ISLNK(mode)


def install(blob: bytes, model_dir: Path):
    manifest = json.loads((model_dir / "manifest.json").read_text(encoding="utf-8"))
    if hashlib.sha256(blob).hexdigest() != manifest["sha256"]:
        raise ValueError("Model archive checksum mismatch; refusing to install")
    with zipfile.ZipFile(BytesIO(blob)) as archive:
        entries = [entry for entry in archive.infolist() if not entry.is_dir()]
        seen: set[str] = set()
        for entry in entries:
            if _is_unsafe_path(entry.filename):
                raise ValueError(f"Unsafe archive path: {entry.filename}")
            if _is_symlink(entry):
                raise ValueError(f"Unsafe symlink archive entry: {entry.filename}")
            if entry.filename in seen:
                raise ValueError(f"Duplicate archive entry: {entry.filename}")
            seen.add(entry.filename)
        expected_files = manifest["files"]
        if len(entries) != len(expected_files) or seen != set(expected_files):
            raise ValueError("Unexpected archive members")
        if sum(e.file_size for e in entries) > MAX_EXPANDED_BYTES:
            raise ValueError("Unexpected expanded archive size")

        entry_by_name = {entry.filename: entry for entry in entries}
        checked: dict[str, bytes] = {}
        total_expanded = 0
        for name, digest in expected_files.items():
            if _is_unsafe_path(name):
                raise ValueError(f"Unsafe archive path: {name}")
            chunks: list[bytes] = []
            with archive.open(entry_by_name[name], "r") as stream:
                while True:
                    remaining = MAX_EXPANDED_BYTES - total_expanded
                    chunk = stream.read(min(_READ_CHUNK_BYTES, remaining + 1))
                    if not chunk:
                        break
                    total_expanded += len(chunk)
                    if total_expanded > MAX_EXPANDED_BYTES:
                        raise ValueError("Unexpected expanded archive size")
                    chunks.append(chunk)
            data = b"".join(chunks)
            if hashlib.sha256(data).hexdigest() != digest:
                raise ValueError(f"File checksum mismatch: {name}")
            checked[name] = data

    # Stage verified bytes in the same directory before replacing targets so a
    # rejected archive never modifies any existing model files.
    with tempfile.TemporaryDirectory(prefix=".release-stage-", dir=model_dir) as stage_dir:
        staged_paths: list[tuple[Path, Path]] = []
        for idx, (name, data) in enumerate(checked.items()):
            staged = Path(stage_dir) / f"item-{idx}"
            staged.write_bytes(data)
            staged_paths.append((staged, model_dir / name))
        for staged, dest in staged_paths:
            dest.parent.mkdir(parents=True, exist_ok=True)
            os.replace(staged, dest)
    print(f"Verified and installed {len(checked)} release files")


if __name__ == "__main__":
    request = urllib.request.Request(URL, headers={"User-Agent": "DataForge-ML-release-installer"})
    with urllib.request.urlopen(request, timeout=60) as response:
        blob = response.read(MAX_ARCHIVE_BYTES + 1)
    if len(blob) > MAX_ARCHIVE_BYTES:
        raise ValueError("Release archive exceeds size limit")
    install(blob, MODEL_DIR)
