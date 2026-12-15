# Source Generated with Decompyle++
# File: ac99b91222ce92403c8f5915.pyc (Python 3.12)

from __future__ import annotations
import hashlib
import hmac
import importlib
import json
import os
import sys
import threading
import types
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from mkcards.infra.platform_security import default_platform_security_service
from mkcards.runtime_bootstrap import apply_runtime_profile_to_environ
from mkcards.trust.remote_trust import extract_protected_payload_secret, extract_protected_payload_server_secret, parse_signed_trust_permit
_PLATFORM_SECURITY = default_platform_security_service()
ProtectedPayloadRequest = <NODE:12>()

class ProtectedPayloadError(RuntimeError):
    pass


class ProtectedPayloadUnavailable(ProtectedPayloadError):
    pass


def _canonical_json(payload = dataclass(frozen = True)):
    return json.dumps(payload, sort_keys = True, separators = (',', ':'), ensure_ascii = True).encode('utf-8')


def _sha256_hex(value = None):
    return hashlib.sha256(value).hexdigest()


def _clean_text(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        text


def _env_flag(name = None, default = None):
    if not os.environ.get(name):
        os.environ.get(name)
    value = str('').strip().lower()
    if not value:
        return default
    return None in frozenset({'1', 'on', 'yes', 'true'})


def _production_protected_payload_policy_active():
    if not _android_runtime():
        return False
    for env_key in ('MKCARDS_ANDROID_EXPECTED_PACKAGE_NAME', 'MKCARDS_ANDROID_EXPECTED_SIGNER_DIGESTS', 'MKCARDS_TRUST_BUILD_ID', 'MKCARDS_PROTECTED_PAYLOAD_BUILD_ID'):
        if not os.environ.get(env_key):
            os.environ.get(env_key)
        if not str('').strip():
            continue
        ('MKCARDS_ANDROID_EXPECTED_PACKAGE_NAME', 'MKCARDS_ANDROID_EXPECTED_SIGNER_DIGESTS', 'MKCARDS_TRUST_BUILD_ID', 'MKCARDS_PROTECTED_PAYLOAD_BUILD_ID')
        return True
    return False


def _android_runtime():
    if callable(getattr(sys, 'getandroidapilevel', None)):
        return True
    if not (sys.platform.startswith('win') or os.name == 'nt') and os.environ.get('MKCARDS_ANDROID_FILES_DIR'):
        return False
    if not os.environ.get('MKCARDS_ANDROID_FILES_DIR'):
        os.environ.get('MKCARDS_ANDROID_FILES_DIR')
    return bool(os.environ.get('ANDROID_ARGUMENT'))


def _desktop_required_fallback_allowed(request = None):
    if request.allow_desktop_required_fallback:
        request.allow_desktop_required_fallback
    return bool(not _android_runtime())


def _startup_fallback_allowed(request = None, exc = None):
    if not request.allow_startup_fallback_without_permit:
        return False
    reason = str(exc).strip()
    return reason in frozenset({'protected_payload_build_secret_missing', 'protected_payload_trust_permit_required'})


def _startup_runtime_block_fallback_allowed(request = None, exc = None):
    if not request.allow_startup_fallback_without_permit:
        return False
    reason = str(exc).strip()
    prefix = 'protected_payload_runtime_blocked:'
    if not reason.startswith(prefix):
        return False
# WARNING: Decompyle incomplete


def _protected_payload_required():
    if not _env_flag('MKCARDS_PROTECTED_PAYLOAD_REQUIRED', False):
        _env_flag('MKCARDS_PROTECTED_PAYLOAD_REQUIRED', False)
    return _production_protected_payload_policy_active()


def _protected_payload_server_unlock_required():
    if not os.environ.get('MKCARDS_PROTECTED_PAYLOAD_REQUIRE_SERVER_UNLOCK'):
        os.environ.get('MKCARDS_PROTECTED_PAYLOAD_REQUIRE_SERVER_UNLOCK')
    raw_value = str('').strip().lower()
    if _protected_payload_required():
        _protected_payload_required()
    production_required = _android_runtime()
    if raw_value in frozenset({'1', 'on', 'yes', 'true'}):
        return True
    if not raw_value in frozenset({'0', 'no', 'off', 'false'}) and production_required:
        return False
    return production_required


def _combine_protected_payload_secret(*, local_secret, server_secret):
    if not local_secret:
        local_secret
    local = str('').strip()
    if not server_secret:
        server_secret
    remote = str('').strip()
    if not remote:
        return local
    return None.new(remote.encode('utf-8'), local.encode('utf-8'), hashlib.sha256).hexdigest()


def _module_aad(*, build_id, module_id, runtime_module, source_sha256):
    return _canonical_json({
        'build_id': str(build_id).strip(),
        'module_id': str(module_id).strip(),
        'runtime_module': str(runtime_module).strip(),
        'source_sha256': str(source_sha256).strip().lower() })


class ProtectedPayloadLoaderBridge:
    '''Load encrypted protected Python modules from payload.bin into memory only.'''
    _PAYLOAD_INFO_PREFIX = b'mkcards/protected-payload/module:'
    _PAYLOAD_EMBEDDED_META_MAGIC = b'MKCARDS-PROTECTED-PAYLOAD-V2\x00'
    _startup_fallback_lock = threading.RLock()
    _startup_fallbacks: 'dict[ProtectedPayloadRequest, tuple[str, types.ModuleType]]' = { }
    clear_caches = (lambda cls = None: cls._startup_fallback_lockcls._startup_fallbacks.clear()cls._payload_root.cache_clear()cls._load_payload_meta.cache_clear()cls._payload_bytes.cache_clear()None(None, None)Nonewith None:
if not None:
pass)()
    
    def load_module_bytes(self = None, request = None):
        
        try:
            return self._load_module_source_bytes(request)
        except ProtectedPayloadUnavailable:
            return None


    
    def verify_native_artifacts(self = None, *, runtime_report):
        '''Verify Cython fallback modules against hashes sealed in payload metadata.'''
        pass
    # WARNING: Decompyle incomplete

    
    def load_module(self = None, request = None):
        cached = sys.modules.get(request.module_name)
    # WARNING: Decompyle incomplete

    
    def _load_module(self = None, request = None, *, startup_context):
        cached = sys.modules.get(request.module_name)
    # WARNING: Decompyle incomplete

    
    def _load_module_source_bytes(self = None, request = None):
        self._enforce_runtime_requirements()
        meta = self._load_payload_meta()
        build_id = self._resolve_build_id(meta)
        build_secret = self._resolve_build_secret()
        record = self._resolve_module_record(meta, request)
        payload_blob = self._read_payload_blob(record)
        if not record.get('ciphertext_sha256'):
            record.get('ciphertext_sha256')
        if _sha256_hex(payload_blob) != str('').strip().lower():
            raise ProtectedPayloadError('protected_payload_ciphertext_mismatch')
        if len(payload_blob) < 28:
            raise ProtectedPayloadError('protected_payload_ciphertext_invalid')
        if not record.get('module_id'):
            record.get('module_id')
        key = self._derive_module_key(build_secret = build_secret, build_id = build_id, module_id = str(''))
        nonce = payload_blob[:12]
        ciphertext = payload_blob[12:]
        if not record.get('module_id'):
            record.get('module_id')
        if not record.get('runtime_module'):
            record.get('runtime_module')
        if not record.get('source_sha256'):
            record.get('source_sha256')
        plaintext = AESGCM(key).decrypt(nonce, ciphertext, _module_aad(build_id = build_id, module_id = str(''), runtime_module = str(request.module_name), source_sha256 = str('')))
        if not record.get('compression'):
            record.get('compression')
        if str('').strip().lower() == 'zlib':
            import zlib
            source_bytes = zlib.decompress(plaintext)
        else:
            source_bytes = plaintext
        if not record.get('source_sha256'):
            record.get('source_sha256')
        if _sha256_hex(source_bytes) != str('').strip().lower():
            raise ProtectedPayloadError('protected_payload_plaintext_mismatch')
        return source_bytes

    
    def _enforce_runtime_requirements(self = None, *, runtime_report):
        apply_runtime_profile_to_environ()
        if not runtime_report:
            runtime_report
        report = _PLATFORM_SECURITY.collect_runtime_security_report()
        if report.blocked:
            details = (lambda .0: pass# WARNING: Decompyle incomplete
)(report.issue_codes())
            suffix = f''':{details}''' if details else ''
            raise ProtectedPayloadError(f'''protected_payload_runtime_blocked{suffix}''')
    # WARNING: Decompyle incomplete

    
    def _resolve_build_secret(self = None):
        apply_runtime_profile_to_environ()
        raw_permit = _clean_text(os.environ.get('MKCARDS_TRUST_PERMIT_TOKEN'))
        permit_payload = None
        permit_invalid = False
    # WARNING: Decompyle incomplete

    _resolve_bundled_payload_local_share = (lambda : try:
resolve_protected_payload_local_share = resolve_protected_payload_local_shareimport mkcards.security_bridge.protected_payload_local_sharetry:
_clean_text(resolve_protected_payload_local_share())except Exception:
Noneexcept Exception:
None)()
    
    def _resolve_build_id(self = None, meta = None):
        apply_runtime_profile_to_environ()
        meta_build_id = _clean_text(meta.get('build_id'))
        if not os.environ.get('MKCARDS_PROTECTED_PAYLOAD_BUILD_ID'):
            os.environ.get('MKCARDS_PROTECTED_PAYLOAD_BUILD_ID')
        expected_build_id = _clean_text(os.environ.get('MKCARDS_TRUST_BUILD_ID'))
    # WARNING: Decompyle incomplete

    
    def _resolve_module_record(self = None, meta = None, request = None):
        modules = meta.get('modules')
        if not isinstance(modules, list):
            raise ProtectedPayloadError('protected_payload_meta_invalid')
        for item in modules:
            if not isinstance(item, dict):
                continue
            if not item.get('module_id'):
                item.get('module_id')
            if not str('').strip() == str(request.module_id).strip():
                continue
            
            return modules, item
        raise ProtectedPayloadUnavailable('protected_payload_module_missing')

    _derive_module_key = (lambda cls = None, *, build_secret: hkdf = HKDF(algorithm = hashes.SHA256(), length = 32, salt = str(build_id).strip().encode('utf-8'), info = cls._PAYLOAD_INFO_PREFIX + str(module_id).strip().encode('utf-8'))hkdf.derive(str(build_secret).encode('utf-8')))()
    _embedded_meta_aad = (lambda *: _canonical_json({
'build_id': str(build_id).strip(),
'kind': 'payload_meta' }))()
    _payload_root = (lambda : apply_runtime_profile_to_environ()explicit = _clean_text(os.environ.get('MKCARDS_PROTECTED_PAYLOAD_ROOT'))# WARNING: Decompyle incomplete
)()()
    _load_payload_meta = (lambda cls = None: root = cls._payload_root()embedded = cls._read_embedded_payload_meta(root / 'payload.bin')# WARNING: Decompyle incomplete
)()()
    _verify_payload_meta_signature = (lambda cls = None, payload = None: meta_signature = _clean_text(payload.get('meta_hmac_sha256'))# WARNING: Decompyle incomplete
)()
    _read_embedded_payload_meta = (lambda cls = None, payload_path = None: if not payload_path.is_file():
Nonetry:
header = payload_path.read_bytes()[:len(cls._PAYLOAD_EMBEDDED_META_MAGIC) + 2]if not header.startswith(cls._PAYLOAD_EMBEDDED_META_MAGIC):
Noneraw = payload_path.read_bytes()cursor = len(cls._PAYLOAD_EMBEDDED_META_MAGIC)if len(raw) < cursor + 2:
raise ProtectedPayloadError('protected_payload_meta_invalid')build_id_len = int.from_bytes(raw[cursor:cursor + 2], 'big')cursor += 2if build_id_len <= 0 or len(raw) < cursor + build_id_len + 4:
raise ProtectedPayloadError('protected_payload_meta_invalid')build_id = raw[cursor:cursor + build_id_len].decode('utf-8')cursor += build_id_lenencrypted_meta_len = int.from_bytes(raw[cursor:cursor + 4], 'big')cursor += 4if encrypted_meta_len <= 28 or len(raw) < cursor + encrypted_meta_len:
raise ProtectedPayloadError('protected_payload_meta_invalid')encrypted_meta = raw[cursor:cursor + encrypted_meta_len]build_secret = cls()._resolve_build_secret()key = cls._derive_module_key(build_secret = build_secret, build_id = build_id, module_id = 'payload_meta')try:
meta_bytes = AESGCM(key).decrypt(encrypted_meta[:12], encrypted_meta[12:], cls._embedded_meta_aad(build_id = build_id))payload = json.loads(meta_bytes.decode('utf-8'))if not isinstance(payload, dict):
raise ProtectedPayloadError('protected_payload_meta_invalid')cls._verify_payload_meta_signature(payload)payloadexcept Exception:
exc = Noneraise ProtectedPayloadError('protected_payload_bin_invalid'), excexc = Nonedel excexcept Exception:
exc = Noneraise ProtectedPayloadError('protected_payload_meta_invalid'), excexc = Nonedel exc)()
    _payload_bytes = (lambda cls = None: root = cls._payload_root()payload_path = root / 'payload.bin'if not payload_path.is_file():
raise ProtectedPayloadUnavailable('protected_payload_bin_missing')payload_bytes = payload_path.read_bytes()if payload_bytes.startswith(cls._PAYLOAD_EMBEDDED_META_MAGIC):
cursor = len(cls._PAYLOAD_EMBEDDED_META_MAGIC)if len(payload_bytes) < cursor + 2:
raise ProtectedPayloadError('protected_payload_bin_invalid')build_id_len = int.from_bytes(payload_bytes[cursor:cursor + 2], 'big')cursor += 2 + build_id_lenif len(payload_bytes) < cursor + 4:
raise ProtectedPayloadError('protected_payload_bin_invalid')encrypted_meta_len = int.from_bytes(payload_bytes[cursor:cursor + 4], 'big')cursor += 4 + encrypted_meta_lenif cursor >= len(payload_bytes):
raise ProtectedPayloadError('protected_payload_bin_invalid')payload_bytes = payload_bytes[cursor:]meta = cls._load_payload_meta()expected = _clean_text(meta.get('payload_sha256'))# WARNING: Decompyle incomplete
)()()
    _read_payload_blob = (lambda cls = None, record = None: payload_bytes = cls._payload_bytes()try:
offset = int(record.get('offset'))length = int(record.get('length'))if offset < 0 and length <= 0 or offset + length > len(payload_bytes):
raise ProtectedPayloadError('protected_payload_record_invalid')payload_bytes[offset:offset + length]except Exception:
exc = Noneraise ProtectedPayloadError('protected_payload_record_invalid'), excexc = Nonedel exc)()

