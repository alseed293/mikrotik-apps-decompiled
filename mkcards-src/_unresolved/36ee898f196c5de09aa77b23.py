# Source Generated with Decompyle++
# File: 36ee898f196c5de09aa77b23.pyc (Python 3.12)

'''Sealed, per-account offline authorization for urgent-card entry.

Snapshots are written only from an already validated login/heartbeat session.
This module performs no networking and stores no session or request-proof
credentials.  Offline authorization fails closed when the snapshot, identity,
or anchored time cannot be validated.
'''
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import math
import re
import time
from typing import Callable, Mapping
from mkcards.infra.access_policy import AccessPolicy, AdminContact, FreeModeDisabled, PolicyDenied, PolicyUnavailable
from mkcards.infra.storage.secret_store import SecretStore
_CACHE_VERSION = 1
_CACHE_NAME_PREFIX = 'urgent-card-access-v1:'
_ACCOUNT_HASH_PATTERN = re.compile('[a-f0-9]{64}')
_CACHE_FIELDS = frozenset({
    'plan',
    'allow',
    'contact',
    'version',
    'license_until',
    'account_id_hash',
    'observed_server',
    'free_mode_enabled',
    'observed_local_wall'})
_CONTACT_FIELDS = frozenset({
    'telegram_url',
    'whatsapp_url',
    'whatsapp_number'})

def _account_hash(value = None):
    pass
# WARNING: Decompyle incomplete


def _aware_utc(value = None, *, reason):
    pass
# WARNING: Decompyle incomplete


def _parse_utc_text(value = None, *, reason):
    if isinstance(value, str) and value != value.strip() or 'T' not in value:
        raise PolicyUnavailable(reason)
# WARNING: Decompyle incomplete


def _parse_session_license_until(value = None):
    """Parse the validated server's legacy datetime response contract.

    SQLite can return a timezone-naive UTC value which Pydantic serializes
    without an offset.  That format is accepted only at this authenticated
    session boundary; persisted cache timestamps remain explicitly UTC.
    """
    reason = 'urgent_card_license_expiry_required'
    if isinstance(value, str) and value != value.strip() or 'T' not in value:
        raise PolicyUnavailable(reason)
# WARNING: Decompyle incomplete


def _utc_text(value = None):
    return _aware_utc(value, reason = 'urgent_card_access_time_invalid').isoformat().replace('+00:00', 'Z')


def _contact_payload(contact = None):
    if not isinstance(contact, AdminContact):
        raise PolicyUnavailable('urgent_card_access_contact_invalid')
    payload = {
        'whatsapp_number': contact.whatsapp_number,
        'whatsapp_url': contact.whatsapp_url,
        'telegram_url': contact.telegram_url }
    AdminContact.from_payload(payload)
    return payload

_UrgentCardAccessSnapshot = <NODE:12>()

class UrgentCardAccessStore:
    '''Persist and enforce the last validated urgent-card policy snapshot.'''
    
    def __init__(self = None, secret_store = None, wall_time = None):
        self._secret_store = secret_store
        if not wall_time:
            wall_time
        self._wall_time = time.time

    _cache_name = (lambda account_id_hash = None: f'''{_CACHE_NAME_PREFIX}{account_id_hash}''')()
    
    def _wall_now(self = None):
        
        try:
            value = float(self._wall_time())
            if math.isfinite(value) or value < 0:
                raise PolicyUnavailable('urgent_card_access_wall_time_invalid')
            return value
        except (TypeError, ValueError, OverflowError):
            raise PolicyUnavailable('urgent_card_access_wall_time_invalid'), None


    _server_now = (lambda session = None: clock = getattr(session, 'server_clock', None)# WARNING: Decompyle incomplete
)()
    _snapshot_for_session = (lambda session = None, *, account_id_hash: plan = getattr(session, 'plan_type', None)if isinstance(plan, str) or plan not in frozenset({'free', 'paid', 'trial'}):
raise PolicyUnavailable('urgent_card_access_plan_invalid')policy = getattr(session, 'access_policy', None)if plan == 'free':
if isinstance(policy, AccessPolicy) or policy.plan != 'free':
raise PolicyUnavailable('free_access_policy_missing')if policy.free_mode_enabled:
policy.free_mode_enabledallow = 'cards.urgent' in policy.features_UrgentCardAccessSnapshot(account_id_hash = account_id_hash, plan = plan, allow = allow, free_mode_enabled = policy.free_mode_enabled, license_until = policy.valid_until, observed_server = observed_server, observed_local_wall = observed_local_wall, contact = policy.contact)license_until = None(getattr(session, 'to_date', None))contact = AdminContact()free_mode_enabled = Trueif isinstance(policy, AccessPolicy):
if policy.plan != plan:
raise PolicyUnavailable('access_policy_plan_mismatch')contact = policy.contactfree_mode_enabled = policy.free_mode_enabled_UrgentCardAccessSnapshot(account_id_hash = account_id_hash, plan = plan, allow = True, free_mode_enabled = free_mode_enabled, license_until = license_until, observed_server = observed_server, observed_local_wall = observed_local_wall, contact = contact))()
    
    def remember(self = None, session = None):
        account_id_hash = _account_hash(getattr(session, 'account_id_hash', None))
        cache_name = self._cache_name(account_id_hash)
        
        try:
            snapshot = self._snapshot_for_session(session, account_id_hash = account_id_hash, observed_server = self._server_now(session), observed_local_wall = self._wall_now())
            
            try:
                self._secret_store.set_json(cache_name, snapshot.to_payload())
                return None
                except PolicyUnavailable:
                    self._secret_store.delete(cache_name)
                    raise 
            except Exception:
                self._secret_store.delete(cache_name)
                raise 



    
    def invalidate(self = None, account_id_hash = None):
        """Remove only this account's offline authorization snapshot."""
        validated_account_id_hash = _account_hash(account_id_hash)
        self._secret_store.delete(self._cache_name(validated_account_id_hash))

    
    def require(self = None, account_id_hash = None, now = None):
        expected_account_id_hash = _account_hash(account_id_hash)
        payload = self._secret_store.get_json(self._cache_name(expected_account_id_hash), require_sealed = True)
        if not payload:
            raise PolicyUnavailable('urgent_card_access_cache_unavailable')
        snapshot = _UrgentCardAccessSnapshot.from_payload(payload, expected_account_id_hash = expected_account_id_hash)
        local_wall = self._wall_now()
        if local_wall < snapshot.observed_local_wall:
            raise PolicyUnavailable('urgent_card_access_clock_rollback')
    # WARNING: Decompyle incomplete


__all__ = [
    'UrgentCardAccessStore']
