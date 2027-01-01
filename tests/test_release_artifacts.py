"""Offline tests for the release installer. No untrusted model is loaded."""
import hashlib, io, json, zipfile
import pytest
import scripts.fetch_release_models as release_models
from scripts.fetch_release_models import install

def digest(b): return hashlib.sha256(b).hexdigest()
def archive(entries):
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w') as z:
        for name,data in entries: z.writestr(name,data)
    return out.getvalue()
def setup(tmp_path,blob,files):
    (tmp_path/'manifest.json').write_text(json.dumps({'sha256':digest(blob),'files':{n:digest(v) for n,v in files.items()}}))
def test_valid_archive(tmp_path):
    files={'sample/metadata.json':b'{}'}; blob=archive(files.items()); setup(tmp_path,blob,files); install(blob,tmp_path); assert (tmp_path/'sample/metadata.json').read_bytes()==b'{}'
def test_archive_checksum(tmp_path):
    files={'sample.json':b'{}'}; blob=archive(files.items()); setup(tmp_path,blob,files)
    with pytest.raises(ValueError,match='checksum'): install(blob+b'x',tmp_path)
    assert not (tmp_path/'sample.json').exists()
def test_member_checksum(tmp_path):
    files={'sample.json':b'{}'}; blob=archive([('sample.json',b'bad')]); setup(tmp_path,blob,files)
    with pytest.raises(ValueError,match='checksum'): install(blob,tmp_path)
    assert not (tmp_path/'sample.json').exists()
def test_unexpected_member(tmp_path):
    files={'sample.json':b'{}'}; blob=archive([*files.items(),('extra.json',b'{}')]); setup(tmp_path,blob,files)
    with pytest.raises(ValueError,match='members'): install(blob,tmp_path)
    assert not (tmp_path/'sample.json').exists()
def test_path_traversal(tmp_path):
    files={'../escape.json':b'{}'}; blob=archive(files.items()); setup(tmp_path,blob,files)
    with pytest.raises(ValueError,match='Unsafe'): install(blob,tmp_path)
    assert not (tmp_path.parent/'escape.json').exists()
def test_duplicate_zip_entries_rejected(tmp_path):
    files={'sample.json':b'{}'}
    blob=archive([('sample.json',b'{}'),('sample.json',b'{"tampered":true}')])
    setup(tmp_path,blob,files)
    with pytest.raises(ValueError,match='Duplicate'): install(blob,tmp_path)
    assert not (tmp_path/'sample.json').exists()
@pytest.mark.parametrize('unsafe_name', ['/abs/escape.json', 'C:/escape.json', './sample.json'])
def test_absolute_and_windows_paths_rejected(tmp_path, unsafe_name):
    files={unsafe_name:b'{}'}
    blob=archive(files.items())
    setup(tmp_path,blob,files)
    with pytest.raises(ValueError,match='Unsafe'): install(blob,tmp_path)
    assert not (tmp_path/'sample.json').exists()
def test_backslash_zip_entry_rejected(tmp_path):
    assert release_models._is_unsafe_path('dir\\escape.json')
    # On POSIX zip entries keep the raw backslash and trigger Unsafe; on Windows
    # zipfile normalizes '\' to '/' during _RealGetContents so manifest matching
    # still rejects it as Unexpected archive members.
    raw_blob=archive([('dir_escape.json',b'{}')]).replace(b'dir_escape.json',b'dir\\escape.json')
    setup(tmp_path,raw_blob,{'dir\\escape.json':b'{}'})
    with pytest.raises(ValueError,match='Unsafe|Unexpected'): install(raw_blob,tmp_path)
    assert not (tmp_path/'dir/escape.json').exists()
def test_symlink_entry_rejected(tmp_path):
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w') as z:
        info=zipfile.ZipInfo('link.json')
        info.create_system=3
        info.external_attr=(0o120777 << 16)
        z.writestr(info,b'/etc/passwd')
    blob=out.getvalue()
    setup(tmp_path,blob,{'link.json':b'/etc/passwd'})
    with pytest.raises(ValueError,match='symlink'): install(blob,tmp_path)
    assert not (tmp_path/'link.json').exists()
def test_expanded_size_limit_rejected(tmp_path, monkeypatch):
    monkeypatch.setattr(release_models,'MAX_EXPANDED_BYTES',100)
    files={'big.bin':b'a'*101}
    blob=archive(files.items())
    setup(tmp_path,blob,files)
    with pytest.raises(ValueError,match='expanded archive size'): install(blob,tmp_path)
    assert not (tmp_path/'big.bin').exists()
def test_later_invalid_member_leaves_prior_files_unchanged(tmp_path):
    existing=tmp_path/'first.json'
    existing.write_bytes(b'{"version":"old"}')
    files={'first.json':b'{"version":"new"}','second.json':b'{"expected":true}'}
    blob=archive([('first.json',b'{"version":"new"}'),('second.json',b'{"tampered":true}')])
    setup(tmp_path,blob,files)
    with pytest.raises(ValueError,match='checksum mismatch: second.json'): install(blob,tmp_path)
    assert existing.read_bytes()==b'{"version":"old"}'
    assert not (tmp_path/'second.json').exists()
    assert not any(p.name.startswith('.release-stage-') for p in tmp_path.iterdir())
def test_spoofed_zip_file_size_still_enforced(tmp_path, monkeypatch):
    monkeypatch.setattr(release_models,'MAX_EXPANDED_BYTES',100)
    payload=b'x'*150
    files={'big.bin':payload}
    blob=archive(files.items())
    # Tamper the ZIP metadata to falsely claim a smaller expanded size,
    # keeping manifest archive hash aligned so the streaming cap is exercised.
    class SpoofedInfo:
        def __init__(self, inner): self._inner=inner
        def __getattr__(self, key): return 10 if key=='file_size' else getattr(self._inner,key)
    real_zipfile=zipfile.ZipFile
    class SpoofedZip(real_zipfile):
        def infolist(self): return [SpoofedInfo(e) for e in super().infolist()]
        def open(self, name, mode='r', pwd=None, *, force_zip64=False):
            target=name._inner if isinstance(name,SpoofedInfo) else name
            return super().open(target,mode,pwd=pwd,force_zip64=force_zip64)
    setup(tmp_path,blob,files)
    monkeypatch.setattr(release_models.zipfile,'ZipFile',SpoofedZip)
    with pytest.raises(ValueError,match='expanded archive size'): install(blob,tmp_path)
    assert not (tmp_path/'big.bin').exists()
