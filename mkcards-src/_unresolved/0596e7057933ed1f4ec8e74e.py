# Source Generated with Decompyle++
# File: 0596e7057933ed1f4ec8e74e.pyc (Python 3.12)

'''Shared cryptographic helpers for local storage hardening.'''
from __future__ import annotations
from types import ModuleType
from mkcards.native.loader_bridge import ProtectedPayloadLoaderBridge, ProtectedPayloadRequest
_LOADER = ProtectedPayloadLoaderBridge()
_REQUEST = ProtectedPayloadRequest(module_id = 's01', module_name = 'mkcards._protected.s1', fallback_module_name = 'mkcards.security._crypto_core', allow_desktop_required_fallback = True, allow_startup_fallback_without_permit = True)
_EXPORTED_NAMES = ('_b64u_encode', '_derive_master_key', 'is_sealed_value', 'open_sealed_bytes', 'open_sealed_text', 'resolve_master_key', 'seal_bytes', 'seal_text')

def _impl_module():
    return _LOADER.load_module(_REQUEST)


def __getattr__(name = None):
    if name in _EXPORTED_NAMES:
        return getattr(_impl_module(), name)
    raise None(name)


def __dir__():
    return sorted(set(globals()) | set(_EXPORTED_NAMES))

__all__ = list(_EXPORTED_NAMES)
