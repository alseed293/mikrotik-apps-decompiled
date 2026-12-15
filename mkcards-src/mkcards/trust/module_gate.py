# Source Generated with Decompyle++
# File: module_gate.pyc (Python 3.12)

from __future__ import annotations
from dataclasses import dataclass
from mkcards.native.loader_bridge import ProtectedPayloadLoaderBridge, ProtectedPayloadRequest
from action_guard import ActionGuard, GuardedAction
ProtectedModuleSpec = <NODE:12>()

class ModuleGate:
    '''Lazy module loader guarded by trust checks.'''
    
    def __init__(self = None, action_guard = None, *, loader):
        self._action_guard = action_guard
        if not loader:
            loader
        self._loader = ProtectedPayloadLoaderBridge()

    
    def ensure_loaded(self = None, spec = None, *, session_token, account_id_hash):
        self._action_guard.require_action(GuardedAction(action = spec.action, required_scopes = spec.scopes, require_session = spec.require_session), session_token = session_token, account_id_hash = account_id_hash)
        return self._loader.load_module(ProtectedPayloadRequest(module_id = spec.module_id, module_name = spec.module_name, fallback_module_name = spec.fallback_module_name))


