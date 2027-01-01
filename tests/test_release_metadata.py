import hashlib

import pytest

from scripts.generate_sha256_manifest import generate_manifest


def test_generate_manifest_lists_files_in_sorted_order(tmp_path):
    (tmp_path / "zeta.whl").write_bytes(b"wheel")
    (tmp_path / "alpha.cdx.json").write_bytes(b"sbom")
    (tmp_path / "nested").mkdir()

    manifest = generate_manifest(tmp_path)

    expected = [
        f"{hashlib.sha256(b'sbom').hexdigest()}  alpha.cdx.json",
        f"{hashlib.sha256(b'wheel').hexdigest()}  zeta.whl",
    ]
    assert manifest.read_text(encoding="ascii").splitlines() == expected


def test_generate_manifest_replaces_previous_manifest(tmp_path):
    (tmp_path / "package.whl").write_bytes(b"wheel")
    (tmp_path / "SHA256SUMS").write_text("stale\n", encoding="ascii")

    generate_manifest(tmp_path)

    assert "stale" not in (tmp_path / "SHA256SUMS").read_text(encoding="ascii")


def test_generate_manifest_requires_release_files(tmp_path):
    with pytest.raises(ValueError, match="no files"):
        generate_manifest(tmp_path)


def test_generate_manifest_rejects_symlinks(tmp_path):
    target = tmp_path / "outside.txt"
    target.write_text("outside", encoding="utf-8")
    (tmp_path / "artifact.whl").symlink_to(target)

    with pytest.raises(ValueError, match="symlinks"):
        generate_manifest(tmp_path)
