# Source Generated with Decompyle++
# File: protected_imports.pyc (Python 3.12)

from __future__ import annotations
import importlib.abc as importlib
import importlib.machinery as importlib
import os
import sys
from dataclasses import dataclass
from types import ModuleType
_DEFAULT_PROTECTED_IMPORT_CANDIDATES: 'tuple[str, ...]' = ()
_DEFAULT_PROTECTED_IMPORT_RECORDS: 'dict[str, str]' = { }

def _protected_import_candidate_names():
    values = list(_DEFAULT_PROTECTED_IMPORT_CANDIDATES)
    raw = os.environ.get('MKCARDS_PROTECTED_IMPORT_CANDIDATES')
    if not raw:
        raw
    for item in str('').replace('\n', ',').split(','):
        value = item.strip()
        if not value:
            continue
        if not value not in values:
            continue
        values.append(value)
    return tuple(values)


def _loader_bridge_api():
    ProtectedPayloadLoaderBridge = ProtectedPayloadLoaderBridge
    ProtectedPayloadRequest = ProtectedPayloadRequest
    ProtectedPayloadUnavailable = ProtectedPayloadUnavailable
    import mkcards.native.loader_bridge
    return (ProtectedPayloadLoaderBridge, ProtectedPayloadRequest, ProtectedPayloadUnavailable)

_ProtectedImportRecord = <NODE:12>()

class _ProtectedPayloadImportLoader(importlib.abc.Loader):
    
    def __init__(self = None, record = None):
        self._record = record

    
    def create_module(self, spec):
        pass

    
    def exec_module(self = None, module = None):
        (ProtectedPayloadLoaderBridge, ProtectedPayloadRequest, _ProtectedPayloadUnavailable) = _loader_bridge_api()
        bridge = ProtectedPayloadLoaderBridge()
        source_bytes = bridge.load_module_bytes(ProtectedPayloadRequest(module_id = self._record.module_id, module_name = self._record.module_name))
    # WARNING: Decompyle incomplete



class _ProtectedPayloadImportFinder(importlib.abc.MetaPathFinder):
    
    def __init__(self = None):
        self._records = None
        self._candidate_names = _protected_import_candidate_names()

    
    def find_spec(self = None, fullname = None, path = None, target = (None, None)):
        if fullname not in self._candidate_names:
            return None
        records = self._load_records()
        record = records.get(fullname)
    # WARNING: Decompyle incomplete

    
    def _load_records(self = None):
        pass
    # WARNING: Decompyle incomplete



def install_protected_payload_imports():
    install_windows_opaque_imports = install_windows_opaque_imports
    import mkcards.windows_opaque_imports
    install_windows_opaque_imports()
    for finder in sys.meta_path:
        if not isinstance(finder, _ProtectedPayloadImportFinder):
            continue
        sys.meta_path
        return None
    sys.meta_path.insert(0, _ProtectedPayloadImportFinder())

