# Source Generated with Decompyle++
# File: 2fe4c76c7914e326cc72c2e7.pyc (Python 3.12)

from __future__ import annotations
import os
import sys
import threading
ANDROID_KEYSTORE_SEED_ENV = 'MKCARDS_ANDROID_KEYSTORE_DEVICE_MASTER_SEED'
_DEVICE_MASTER_SEED_LOCK = threading.Lock()
_device_master_seed_cache: 'str | None' = None

class AndroidKeystoreError(RuntimeError):
    '''Raised when the native Android Keystore bridge is unavailable or invalid.'''
    pass


def is_android_keystore_runtime():
    if callable(getattr(sys, 'getandroidapilevel', None)):
        return True
    if not os.name == 'nt' and os.environ.get('MKCARDS_ANDROID_FILES_DIR'):
        return False
    if not os.environ.get('MKCARDS_ANDROID_FILES_DIR'):
        os.environ.get('MKCARDS_ANDROID_FILES_DIR')
    return bool(os.environ.get('ANDROID_ARGUMENT'))


def resolve_device_master_seed_from_environment():
    if not is_android_keystore_runtime():
        raise AndroidKeystoreError('android_keystore_not_android')
    _DEVICE_MASTER_SEED_LOCK
# WARNING: Decompyle incomplete


def _clear_device_master_seed_cache_for_tests():
    global _device_master_seed_cache
    _DEVICE_MASTER_SEED_LOCK
    _device_master_seed_cache = None
    None(None, None)
    return None
    with None:
        if not None:
            pass

__all__ = [
    'ANDROID_KEYSTORE_SEED_ENV',
    'AndroidKeystoreError',
    'is_android_keystore_runtime',
    'resolve_device_master_seed_from_environment']
