# Source Generated with Decompyle++
# File: remote_trust.pyc (Python 3.12)

from __future__ import annotations
import hashlib
import logging
import os
import threading
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping
from mkcards.infra.platform_security import default_platform_security_service
from mkcards.infra.storage.token_store import TokenStore
from mkcards.security_runtime import RuntimeSecurityReport
from remote_trust import TrustPermit, TrustPermitError, extract_protected_payload_secret, extract_protected_payload_server_secret, extract_trust_permit_from_mapping, hash_session_token, parse_signed_trust_permit
_TRUST_ENV_KEYS = ('MKCARDS_TRUST_PERMIT_TOKEN', 'MKCARDS_TRUST_PERMIT_ID', 'MKCARDS_TRUST_SESSION_HASH', 'MKCARDS_TRUST_INTEGRITY_LEVEL', 'MKCARDS_TRUST_BUILD_ID', 'MKCARDS_PROTECTED_PAYLOAD_RUNTIME_SECRET', 'MKCARDS_PROTECTED_PAYLOAD_SERVER_SECRET')
_PLATFORM_SECURITY = default_platform_security_service()
TrustDecision = <NODE:12>()

class TrustOrchestrator:
    
    def __init__(self = None, *, storage_dir, token_store):
        self._storage_dir = Path(storage_dir).expanduser().resolve()
        if not token_store:
            token_store
        self._token_store = TokenStore(self._storage_dir)
        self._current_permit = None
        self._server_clock = None
        self._clock_session_hash = None
        self._native_integrity_lock = threading.RLock()
        self._native_integrity_permit_fingerprint = None
        self._native_integrity_runtime_report = None

    
    def current_permit(self = None):
        return self._current_permit

    
    def clear_local_permit(self = None):
        """Retire only this orchestrator's in-memory permit state."""
        self._native_integrity_lock
        self._current_permit = None
        self._native_integrity_permit_fingerprint = None
        self._native_integrity_runtime_report = None
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def clear_permit(self = None, *, clear_store):
        self.clear_local_permit()
        for env_key in _TRUST_ENV_KEYS:
            os.environ.pop(env_key, None)
        if clear_store:
            self._token_store.clear_trust_permit()
            return None

    
    def _export_permit(self = None, permit = None):
        for env_key in _TRUST_ENV_KEYS:
            os.environ.pop(env_key, None)
    # WARNING: Decompyle incomplete

    _permit_fingerprint = (lambda permit = None: hashlib.sha256(permit.raw_value.encode('utf-8')).hexdigest())()
    
    def _cached_native_runtime_report(self = None, permit = None):
        pass
    # WARNING: Decompyle incomplete

    
    def runtime_report_after_bind(self = None, permit = None, *, session_token):
        """Hand the just-completed Windows bind scan to the login guard.

        Call immediately with the permit returned by bind_session, which forces
        a fresh runtime/native scan. Never borrow a report from an earlier bind,
        a different session, or Android's pre-authentication snapshot.
        """
        pass
    # WARNING: Decompyle incomplete

    
    def _native_payload_integrity_is_valid(self = None, permit = None, *, runtime_report, force):
        if os.name != 'nt':
            return True
        fingerprint = self._permit_fingerprint(permit)
        self._native_integrity_lock
    # WARNING: Decompyle incomplete

    
    def _validate_bound_permit(self = None, permit = None, *, session_token, account_id_hash):
        token_hash = hash_session_token(session_token)
        if permit.session_token_hash != token_hash:
            raise TrustPermitError('trust_permit_session_mismatch')
        if account_id_hash and permit.account_id_hash and permit.account_id_hash != account_id_hash:
            raise TrustPermitError('trust_permit_account_mismatch')
        if not os.environ.get('MKCARDS_TRUST_BUILD_ID'):
            os.environ.get('MKCARDS_TRUST_BUILD_ID')
        expected_build_id = str('').strip()
        if expected_build_id and permit.app_build_id and permit.app_build_id != expected_build_id:
            raise TrustPermitError('trust_permit_build_mismatch')
        clock = self._server_clock if self._clock_session_hash == token_hash else None
    # WARNING: Decompyle incomplete

    
    def _load_cached_permit(self = None, *, session_token, account_id_hash):
        cached = self._token_store.load_trust_permit()
    # WARNING: Decompyle incomplete

    
    def bind_session(self = None, session = None):
        pass
    # WARNING: Decompyle incomplete

    
    def refresh_from_response(self = None, response = None, *, session_token, account_id_hash):
        if not isinstance(response, Mapping):
            self.clear_permit(clear_store = True)
            return None
        raw_permit = extract_trust_permit_from_mapping(response)
        if not raw_permit:
            self.clear_permit(clear_store = True)
            return None
        
        try:
            permit = self._validate_bound_permit(parse_signed_trust_permit(raw_permit), session_token = session_token, account_id_hash = account_id_hash)
            self._current_permit = permit
            self._token_store.save_trust_permit(raw_permit = permit.raw_value, session_token_hash = permit.session_token_hash, account_id_hash = permit.account_id_hash, permit_id = permit.permit_id)
            self._export_permit(permit)
            if not self._native_payload_integrity_is_valid(permit, force = True):
                self.clear_permit(clear_store = True)
                return None
            return permit
        except Exception:
            exc = None
            logging.getLogger('mkcards').warning('trust permit refresh rejected: %s', exc)
            self.clear_permit(clear_store = True)
            exc = None
            del exc
            return None
            exc = None
            del exc


    
    def evaluate(self = None, *, action, session_token, account_id_hash, runtime_report, require_session, required_scopes):
        if not runtime_report:
            runtime_report
            if not self._cached_native_runtime_report(self._current_permit):
                self._cached_native_runtime_report(self._current_permit)
        report = _PLATFORM_SECURITY.collect_runtime_security_report()
        if report.blocked:
            return TrustDecision(allow = False, limited = False, reason_code = 'runtime_blocked', permit = self._current_permit, runtime_report = report)
        if not action:
            action
        normalized_action = None('').strip().lower()
        if not session_token:
            session_token
        token_text = str('').strip()
        if not token_text:
            return TrustDecision(allow = False, limited = False, reason_code = 'session_required', permit = self._current_permit, runtime_report = report)
        permit = None._current_permit
    # WARNING: Decompyle incomplete


