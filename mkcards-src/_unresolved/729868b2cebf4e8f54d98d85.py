# Source Generated with Decompyle++
# File: 729868b2cebf4e8f54d98d85.pyc (Python 3.12)

from __future__ import annotations
import base64
import hashlib
import json
import os
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Mapping
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

class TrustPermitError(ValueError):
    pass


class TrustPermitSignatureError(TrustPermitError):
    pass


def hash_session_token(session_token = None):
    if not session_token:
        session_token
    return hashlib.sha256(str('').strip().encode('utf-8')).hexdigest().lower()


def _b64u_decode(value = None):
    if not value:
        value
    normalized = str('').strip()
    padding = '=' * ((4 - len(normalized) % 4) % 4)
    return base64.urlsafe_b64decode(normalized + padding)


def _parse_datetime(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        return None
    if text.endswith('Z'):
        text = f'''{text[:-1]}+00:00'''
# WARNING: Decompyle incomplete


def resolve_trust_public_key():
    for env_key in ('MKCARDS_TRUST_PERMIT_PUBLIC_KEY', 'MKCARDS_TRUST_PUBLIC_KEY'):
        if not os.environ.get(env_key):
            os.environ.get(env_key)
        value = str('').strip()
        if not value:
            continue
        
        return ('MKCARDS_TRUST_PERMIT_PUBLIC_KEY', 'MKCARDS_TRUST_PUBLIC_KEY'), value


def _load_public_key(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        raise TrustPermitError('trust_public_key_missing')
    if text.startswith('-----BEGIN'):
        
        try:
            key = serialization.load_pem_public_key(text.encode('utf-8'))
            if not isinstance(key, Ed25519PublicKey):
                raise TrustPermitError('trust_public_key_invalid')
            return key
            
            try:
                raw = _b64u_decode(text)
                if len(raw) != 32:
                    raise TrustPermitError('trust_public_key_invalid')
                return Ed25519PublicKey.from_public_bytes(raw)
                except Exception:
                    exc = None
                    raise TrustPermitError('trust_public_key_invalid'), exc
                    exc = None
                    del exc
            except Exception:
                exc = None
                raise TrustPermitError('trust_public_key_invalid'), exc
                exc = None
                del exc




def extract_trust_permit_from_mapping(payload = None):
    if not isinstance(payload, Mapping):
        return None
    for key in ('trust_permit', 'permit'):
        value = payload.get(key)
        if not value:
            value
        text = str('').strip()
        if not text:
            continue
        
        return ('trust_permit', 'permit'), text
    if isinstance(trust_payload, Mapping):
        for None in ('permit', 'trust_permit'):
            value = trust_payload.get(key)
            if not value:
                value
            text = str('').strip()
            if not text:
                continue
            
            return payload.get('trust'), text


def extract_protected_payload_secret(payload = None):
    if not isinstance(payload, Mapping):
        return None
    
    def _mapping_secret(mapping = None, *keys):
        if not isinstance(mapping, Mapping):
            return None
        for key in keys:
            value = mapping.get(key)
            if not value:
                value
            text = str('').strip()
            if not text:
                continue
            
            return keys, text

    for mapping in (payload, payload.get('policy_flags') if isinstance(payload.get('policy_flags'), Mapping) else None, payload.get('protected_payload') if isinstance(payload.get('protected_payload'), Mapping) else None):
        value = _mapping_secret(mapping, 'protected_payload_secret', 'protected_payload_runtime_secret', 'protected_payload_build_secret', 'payload_secret', 'runtime_secret', 'build_secret', 'secret')
        if not value:
            continue
        
        return (payload, payload.get('policy_flags') if isinstance(payload.get('policy_flags'), Mapping) else None, payload.get('protected_payload') if isinstance(payload.get('protected_payload'), Mapping) else None), value


def extract_protected_payload_server_secret(payload = None):
    '''Return the server-side protected-payload key share from a verified trust permit.'''
    if not isinstance(payload, Mapping):
        return None
    
    def _mapping_secret(mapping = None, *keys):
        if not isinstance(mapping, Mapping):
            return None
        for key in keys:
            value = mapping.get(key)
            if not value:
                value
            text = str('').strip()
            if not text:
                continue
            
            return keys, text

    for mapping in (payload, payload.get('policy_flags') if isinstance(payload.get('policy_flags'), Mapping) else None, payload.get('protected_payload') if isinstance(payload.get('protected_payload'), Mapping) else None):
        value = _mapping_secret(mapping, 'protected_payload_server_secret', 'protected_payload_remote_secret', 'server_secret', 'remote_secret')
        if not value:
            continue
        
        return (payload, payload.get('policy_flags') if isinstance(payload.get('policy_flags'), Mapping) else None, payload.get('protected_payload') if isinstance(payload.get('protected_payload'), Mapping) else None), value

TrustPermit = <NODE:12>()

def parse_signed_trust_permit(raw_permit = None, *, public_key):
    if not raw_permit:
        raw_permit
    compact = str('').strip()
    if not compact:
        raise TrustPermitError('trust_permit_missing')
    parts = compact.split('.', 1)
    if len(parts) != 2:
        raise TrustPermitError('trust_permit_invalid')
    (payload_b64, signature_b64) = parts
# WARNING: Decompyle incomplete

