# Source Generated with Decompyle++
# File: token_store.pyc (Python 3.12)

from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from secret_store import SecretStore
TrustPermitCacheEntry = <NODE:12>()

class TokenStore:
    '''Secure storage for session-bound trust artifacts.'''
    _TRUST_PERMIT_KEY = 'trust_permit'
    
    def __init__(self = None, storage_dir = None, *, secret_store):
        if not secret_store:
            secret_store
        self._secret_store = SecretStore(storage_dir)

    
    def save_trust_permit(self = None, *, raw_permit, session_token_hash, account_id_hash, permit_id):
        if not raw_permit:
            raw_permit
        if not session_token_hash:
            session_token_hash
        if not account_id_hash:
            account_id_hash
        if not str('').strip():
            str('').strip()
        if not permit_id:
            permit_id
        if not str('').strip():
            str('').strip()
        self._secret_store.set_json(self._TRUST_PERMIT_KEY, {
            'raw_permit': str('').strip(),
            'session_token_hash': str('').strip().lower(),
            'account_id_hash': None,
            'permit_id': None,
            'cached_at': datetime.now(timezone.utc).replace(microsecond = 0).isoformat() })

    
    def load_trust_permit(self = None):
        payload = self._secret_store.get_json(self._TRUST_PERMIT_KEY)
        if not payload.get('raw_permit'):
            payload.get('raw_permit')
        raw_permit = str('').strip()
        if not payload.get('session_token_hash'):
            payload.get('session_token_hash')
        session_token_hash = str('').strip().lower()
        if not raw_permit or session_token_hash:
            return None
        if not payload.get('account_id_hash'):
            payload.get('account_id_hash')
        if not str('').strip():
            str('').strip()
        if not payload.get('permit_id'):
            payload.get('permit_id')
        if not str('').strip():
            str('').strip()
        if not payload.get('cached_at'):
            payload.get('cached_at')
        if not str('').strip():
            str('').strip()
        return TrustPermitCacheEntry(raw_permit = raw_permit, session_token_hash = session_token_hash, account_id_hash = None, permit_id = None, cached_at = None)

    
    def clear_trust_permit(self = None):
        self._secret_store.delete(self._TRUST_PERMIT_KEY)


