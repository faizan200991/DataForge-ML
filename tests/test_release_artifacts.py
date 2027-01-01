"""Offline tests for the release installer. No untrusted model is loaded."""
import hashlib, io, json, zipfile
import pytest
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
