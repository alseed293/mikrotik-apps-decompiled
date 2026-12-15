# Source Generated with Decompyle++
# File: orchestrator.pyc (Python 3.12)

from __future__ import annotations
from dataclasses import dataclass
from contextlib import contextmanager
from functools import wraps
import threading
from typing import Callable
from orchestrator import TrustDecision, TrustOrchestrator

class TrustViolation(PermissionError):
    pass
# WARNING: Decompyle incomplete

GuardedAction = <NODE:12>()
_RouterOperation = <NODE:12>()

class RouterOperationState:
    '''Keep an admitted synchronous router job valid until its outer call exits.

    Worker-local scopes let nested stages share admission without authorizing
    another worker. No scope grants authority until the existing guard passes.
    '''
    
    def __init__(self = None):
        self._local = threading.local()
        self._lock = threading.RLock()
        self._active = { }
        self._blocked_generation = None

    operation = (lambda self: pass# WARNING: Decompyle incomplete
)()
    
    def authorize(self = None, generation = None, check = contextmanager):
        self._lock
        operation = getattr(self._local, 'operation', None)
    # WARNING: Decompyle incomplete

    
    def block_new_operations(self = None, generation = None):
        self._lock
        self._blocked_generation = generation
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def is_current_operation_admitted(self = None, generation = None):
        """Inspect this worker's admission, never another worker's activity."""
        self._lock
        operation = getattr(self._local, 'operation', None)
        if operation is not None:
            operation is not None
        None(None, None)
        return 
        with None:
            if not None, operation.generation == generation:
                pass

    
    def resume_new_operations(self = None, generation = None):
        '''Reopen only this idle generation after an authenticated recovery.'''
        self._lock
        if self._blocked_generation != generation or self._active.get(generation, 0):
            None(None, None)
            return False
        self._blocked_generation = None
        None(None, None)
        return True
        with None:
            if not None:
                pass

    
    def is_idle(self = None, generation = None):
        self._lock
        None(None, None)
        return 
        with None:
            if not None, not self._active.get(generation, 0):
                pass



def router_operation_state(controller = dataclass(frozen = True)):
    state = getattr(controller, '_router_operation_state', None)
# WARNING: Decompyle incomplete


def router_operation(function):
    '''Bound admission to the full controller job, including its cleanup.'''
    pass
# WARNING: Decompyle incomplete


class ActionGuard:
    
    def __init__(self = None, orchestrator = None):
        self._orchestrator = orchestrator

    
    def require_action(self = None, guarded = None, *, session_token, account_id_hash):
        decision = self._orchestrator.evaluate(action = guarded.action, session_token = session_token, account_id_hash = account_id_hash, require_session = guarded.require_session, required_scopes = guarded.required_scopes)
        if not decision.allow:
            raise TrustViolation('security_sensitive_action_denied', reason_code = decision.reason_code, runtime_issue_codes = tuple(decision.runtime_report.issue_codes))
        return decision


