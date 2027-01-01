"""Generate a SHA-256 manifest for the regular files in a release directory."""
import argparse
import hashlib
from pathlib import Path


MANIFEST_NAME = "SHA256SUMS"


def generate_manifest(directory: Path) -> Path:
    files = sorted(directory.iterdir(), key=lambda path: path.name)
    if any(path.is_symlink() for path in files):
        raise ValueError("Release directory must not contain symlinks")

    assets = [path for path in files if path.is_file() and path.name != MANIFEST_NAME]
    if not assets:
        raise ValueError("Release directory contains no files to checksum")

    lines = []
    for path in assets:
        digest = hashlib.sha256()
        with path.open("rb") as file:
            for block in iter(lambda: file.read(1024 * 1024), b""):
                digest.update(block)
        lines.append(f"{digest.hexdigest()}  {path.name}")

    manifest = directory / MANIFEST_NAME
    manifest.write_text("\n".join(lines) + "\n", encoding="ascii")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory containing release artifacts")
    args = parser.parse_args()
    generate_manifest(args.directory)


if __name__ == "__main__":
    main()
