# Source Generated with Decompyle++
# File: windows_opaque_imports.pyc (Python 3.12)

from __future__ import annotations
import hashlib
import hmac
import importlib.abc as importlib
import importlib.machinery as importlib
import json
import sys
import zlib
from dataclasses import dataclass
from functools import lru_cache
from types import ModuleType
from typing import Any
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
_MAGIC = bytes.fromhex('d74b91a36ec052f819b47d2ac8065eef')
_META_AAD = b'mkcards/windows-opaque/meta/v1'

def _canonical_json(payload = None):
    return json.dumps(payload, sort_keys = True, separators = (',', ':'), ensure_ascii = True).encode('utf-8')


def _derive_module_key(root_key = None, module_id = None):
    return hmac.new(root_key, b'module:' + module_id.encode('ascii'), hashlib.sha256).digest()


def _module_aad(*, module_id, module_name, source_sha256, is_package):
    return _canonical_json({
        'id': module_id,
        'name': module_name,
        'package': bool(is_package),
        'sha256': source_sha256 })

_OpaqueRecord = <NODE:12>()

class _WindowsOpaqueLoader(importlib.abc.Loader):
    
    def __init__(self = None, finder = None, record = None):
        self._finder = finder
        self._record = record

    
    def create_module(self, spec):
        pass

    
    def exec_module(self = None, module = None):
        source_bytes = self._finder.load_source(self._record)
        virtual_file = f'''<wm:{self._record.module_id}>'''
        module.__file__ = virtual_file
        module.__loader__ = self
        if self._record.is_package:
            module.__package__ = self._record.module_name
            module.__path__ = []
        else:
            module.__package__ = self._record.module_name.rpartition('.')[0]
        code = compile(source_bytes, virtual_file, 'exec', dont_inherit = True)
        del source_bytes
        
        try:
            exec(code, module.__dict__)
            del code
            return None
        except:
            del code




class _WindowsOpaqueFinder(importlib.abc.MetaPathFinder):
    
    def __init__(self = None, *, root_key, payload_body, records):
        self._root_key = root_key
        self._payload_body = payload_body
        self._opaque_records = records

    
    def find_spec(self = None, fullname = None, path = None, target = (None, None)):
        record = self._opaque_records.get(fullname)
    # WARNING: Decompyle incomplete

    
    def load_source(self = None, record = None):
        end = record.offset + record.length
        if record.offset < 0 and record.length <= 28 or end > len(self._payload_body):
            raise ImportError('windows_opaque_record_invalid')
        encrypted = self._payload_body[record.offset:end]
        if not hmac.compare_digest(hashlib.sha256(encrypted).hexdigest(), record.ciphertext_sha256):
            raise ImportError('windows_opaque_ciphertext_mismatch')
        key = _derive_module_key(self._root_key, record.module_id)
        
        try:
            compressed = AESGCM(key).decrypt(encrypted[:12], encrypted[12:], _module_aad(module_id = record.module_id, module_name = record.module_name, source_sha256 = record.source_sha256, is_package = record.is_package))
            source = zlib.decompress(compressed)
            if not hmac.compare_digest(hashlib.sha256(source).hexdigest(), record.source_sha256):
                raise ImportError('windows_opaque_plaintext_mismatch')
            return source
        except Exception:
            exc = None
            raise ImportError('windows_opaque_decryption_failed'), exc
            exc = None
            del exc




def _payload_bytes(resource_name = dataclass(frozen = True)):
    resources = resources
    import importlib
    resource = resources.files('mkcards.protected_assets').joinpath(resource_name)
    if not resource.is_file():
        raise FileNotFoundError(resource_name)
    return resource.read_bytes()

_load_finder = (lambda : try:
WINDOWS_OPAQUE_PAYLOAD_RESOURCE = WINDOWS_OPAQUE_PAYLOAD_RESOURCEresolve_windows_opaque_payload_key = resolve_windows_opaque_payload_keyimport mkcards.security_bridge.windows_opaque_keyroot_key = resolve_windows_opaque_payload_key()if isinstance(root_key, bytes) or len(root_key) != 32:
raise ImportError('windows_opaque_key_invalid')raw = _payload_bytes(str(WINDOWS_OPAQUE_PAYLOAD_RESOURCE))if not raw.startswith(_MAGIC):
raise ImportError('windows_opaque_payload_invalid')cursor = len(_MAGIC)if len(raw) < cursor + 12 + 4:
raise ImportError('windows_opaque_payload_invalid')nonce = raw[cursor:cursor + 12]cursor += 12meta_length = int.from_bytes(raw[cursor:cursor + 4], 'big')cursor += 4if meta_length <= 16 or len(raw) < cursor + meta_length:
raise ImportError('windows_opaque_metadata_invalid')encrypted_meta = raw[cursor:cursor + meta_length]payload_body = raw[cursor + meta_length:]try:
meta = json.loads(AESGCM(root_key).decrypt(nonce, encrypted_meta, _META_AAD).decode('utf-8'))if not isinstance(meta, dict):
raise ImportError('windows_opaque_metadata_invalid')if not meta.get('body_sha256'):
meta.get('body_sha256')expected_body_hash = str('').strip().lower()if not hmac.compare_digest(hashlib.sha256(payload_body).hexdigest(), expected_body_hash):
raise ImportError('windows_opaque_body_mismatch')records = { }raw_records = meta.get('modules')if not isinstance(raw_records, list):
raise ImportError('windows_opaque_metadata_invalid')for item in raw_records:
if not isinstance(item, dict):
raise ImportError('windows_opaque_metadata_invalid')record = _OpaqueRecord(module_id = str(item['id']), module_name = str(item['name']), offset = int(item['offset']), length = int(item['length']), source_sha256 = str(item['source_sha256']), ciphertext_sha256 = str(item['ciphertext_sha256']), is_package = bool(item.get('package')))if record.module_name.startswith('mkcards.') or record.module_name in records:
raise ImportError('windows_opaque_module_invalid')records[record.module_name] = record_WindowsOpaqueFinder(root_key = root_key, payload_body = payload_body, records = records)except (ImportError, ModuleNotFoundError):
Noneexcept Exception:
exc = Noneraise ImportError('windows_opaque_metadata_invalid'), excexc = Nonedel excexcept Exception:
exc = Noneraise ImportError('windows_opaque_metadata_invalid'), excexc = Nonedel exc)()

def install_windows_opaque_imports():
    for finder in sys.meta_path:
        if not isinstance(finder, _WindowsOpaqueFinder):
            continue
        
        return sys.meta_path, len(finder._opaque_records)
# WARNING: Decompyle incomplete

__all__ = [
    'install_windows_opaque_imports']
