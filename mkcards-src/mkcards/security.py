# Source Generated with Decompyle++
# File: security.pyc (Python 3.12)

from __future__ import annotations
import base64
import os
import secrets
from functools import lru_cache
from pathlib import Path
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from mkcards.config import AppConfig
from mkcards.security import android_keystore
_SEALED_PREFIX = 'mkse1:'
_MASTER_KEY_INFO_PREFIX = b'mkcards/security/master-key:'

def _storage_root(storage_dir = None):
    pass
# WARNING: Decompyle incomplete


def _b64u_encode(value = None):
    return base64.urlsafe_b64encode(value).decode('ascii').rstrip('=')


def _b64u_decode(value = None):
    if not value:
        value
    normalized = str('').strip()
    padding = '=' * ((4 - len(normalized) % 4) % 4)
    return base64.urlsafe_b64decode(normalized + padding)


def _coerce_aad(value = None):
    pass
# WARNING: Decompyle incomplete


def is_sealed_value(value = None):
    if not value:
        value
    return str('').startswith(_SEALED_PREFIX)


def _derive_master_key(seed = None, purpose = None):
    if not purpose:
        purpose
    hkdf = HKDF(algorithm = hashes.SHA256(), length = 32, salt = None, info = _MASTER_KEY_INFO_PREFIX + str('app').strip().encode('utf-8'))
    if not seed:
        seed
    return hkdf.derive(str('').encode('utf-8'))


def _env_master_key_override():
    if android_keystore.is_android_keystore_runtime():
        return None
    if not os.environ.get('MKCARDS_MASTER_KEY_B64'):
        os.environ.get('MKCARDS_MASTER_KEY_B64')
    env_override = str('').strip()
    if not env_override:
        return None
    
    try:
        candidate = _b64u_decode(env_override)
        if len(candidate) == 32:
            return candidate
        return None
    except Exception:
        return None



def _read_named_secret(root = None, name = None):
    
    try:
        raw = (root / '.secrets' / f'''{name}.key''').read_text(encoding = 'utf-8').strip()
        if len(raw) >= 32:
            return raw
        return None
    except Exception:
        return None


_resolve_android_keystore_seed_cached = (lambda : android_keystore.resolve_device_master_seed_from_environment())()

def _resolve_device_master_seed(root = None):
    if android_keystore.is_android_keystore_runtime():
        return _resolve_android_keystore_seed_cached()
    return None(root, 'device_master')


def _resolve_named_secret(root = None, name = None):
    raw = _read_named_secret(root, name)
    if raw:
        return raw
    token = None.token_urlsafe(48)
    
    try:
        secret_dir = root / '.secrets'
        secret_dir.mkdir(parents = True, exist_ok = True)
        (secret_dir / f'''{name}.key''').write_text(token, encoding = 'utf-8')
        return token
    except Exception:
        return token



def resolve_master_key(*, storage_dir, purpose):
    override = _env_master_key_override()
# WARNING: Decompyle incomplete


def _candidate_master_keys(*, storage_dir, purpose):
    override = _env_master_key_override()
# WARNING: Decompyle incomplete


def seal_bytes(plaintext = None, *, storage_dir, purpose, aad):
    key = resolve_master_key(storage_dir = storage_dir, purpose = purpose)
    nonce = os.urandom(12)
    ciphertext = AESGCM(key).encrypt(nonce, plaintext, _coerce_aad(aad))
    return _SEALED_PREFIX + _b64u_encode(nonce + ciphertext)


def open_sealed_bytes(sealed_value = None, *, storage_dir, purpose, aad):
    if not sealed_value:
        sealed_value
    text = str('').strip()
    if not text.startswith(_SEALED_PREFIX):
        return text.encode('utf-8')
    payload = None(text[len(_SEALED_PREFIX):])
    if len(payload) < 28:
        raise ValueError('sealed_value_invalid')
    nonce = payload[:12]
    ciphertext = payload[12:]
    last_error = None
    for key in _candidate_master_keys(storage_dir = storage_dir, purpose = purpose):
        
        return _candidate_master_keys(storage_dir = storage_dir, purpose = purpose), AESGCM(key).decrypt(nonce, ciphertext, _coerce_aad(aad))
# WARNING: Decompyle incomplete


def seal_text(plaintext = None, *, storage_dir, purpose, aad):
    if not plaintext:
        plaintext
    return seal_bytes(str('').encode('utf-8'), storage_dir = storage_dir, purpose = purpose, aad = aad)


def open_sealed_text(sealed_value = None, *, storage_dir, purpose, aad):
    return open_sealed_bytes(sealed_value, storage_dir = storage_dir, purpose = purpose, aad = aad).decode('utf-8')

__all__ = [
    '_b64u_encode',
    '_derive_master_key',
    'is_sealed_value',
    'open_sealed_bytes',
    'open_sealed_text',
    'resolve_master_key',
    'seal_bytes',
    'seal_text']
