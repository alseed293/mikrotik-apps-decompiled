# Source Generated with Decompyle++
# File: free_quota_ledger.pyc (Python 3.12)

"""Durable client-side ledger for the free plan's daily card-add quota.

The server session owns the quota day and supplies the latest remaining-count
snapshot.  This ledger makes local reservations before RouterOS work and keeps
usage reports pending for the existing asynchronous statistics request.  It
does no networking and never persists card identifiers or credentials.
"""
from __future__ import annotations
from collections.abc import Iterator, Mapping
from contextlib import contextmanager, suppress
from dataclasses import dataclass
from datetime import date
import hashlib
import json
import os
from pathlib import Path
import tempfile
import threading
import time
from typing import Any
from uuid import UUID
from mkcards.infra.access_policy import AccessPolicy, CardAddManifest, PolicyUnavailable, QuotaExceeded, UsageReportQuotaRecord
JOURNAL_SCHEMA_VERSION = 1
MAX_JOURNAL_BYTES = 8388608
MAX_LEDGER_KEYS = 128
MAX_OPERATIONS_PER_LEDGER = 4096
MAX_TOTAL_OPERATIONS = 16384
OLD_LEDGER_RETENTION_DAYS = 7
LOCK_TIMEOUT_SECONDS = 15
_JOURNAL_FILENAME = 'free-quota-ledger-v1.json'
_LOCK_FILENAME = 'free-quota-ledger-v1.lock'
_HASH_CHARS = frozenset('0123456789abcdef')
_PENDING_QUOTA_KEYS = frozenset({
    'operation_id',
    'unknown_count',
    'usage_protocol',
    'attempted_count',
    'manifest_sha256',
    'succeeded_count'})
_PENDING_LOCAL_KEYS = frozenset({
    'plan_name'})
_LEDGER_KEYS = frozenset({
    'quota_day',
    'operations',
    'daily_limit',
    'effective_used',
    'subject_sha256',
    'policy_revision',
    'server_used_floor'})
_OPERATION_KEYS = frozenset({
    'attempt_index',
    'unknown_count',
    'pending_report',
    'reserved_count',
    'attempted_count',
    'manifest_sha256',
    'policy_revision',
    'succeeded_count',
    'known_failed_count',
    'report_acknowledged',
    'attempt_group_sha256',
    'released_known_failed'})
_PATH_LOCKS: 'dict[str, threading.RLock]' = { }
_PATH_LOCKS_GUARD = threading.Lock()

class FreeQuotaLedgerError(PolicyUnavailable):
    '''The local quota ledger could not be used safely.'''
    pass


class FreeQuotaLedgerCorrupt(FreeQuotaLedgerError):
    '''The journal is malformed, oversized, or internally inconsistent.'''
    pass


class FreeQuotaOperationConflict(FreeQuotaLedgerError):
    '''A stable operation id was reused for different immutable input.'''
    pass

FreeQuotaSnapshot = <NODE:12>()
FreeQuotaReservation = <NODE:12>()
FreeQuotaAttemptReservation = <NODE:12>()
FreeQuotaOutcome = <NODE:12>()

def _fail(reason = dataclass(frozen = True), *, corrupt):
    error_type = FreeQuotaLedgerCorrupt if corrupt else FreeQuotaLedgerError
    return error_type(reason)


def _strict_int(value = None, *, minimum):
    if type(value) is not int or value < minimum:
        raise _fail('free_quota_journal_corrupt', corrupt = True)
    return value


def _sha256(value = None):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def _valid_sha256(value = None):
    if isinstance(value, str):
        isinstance(value, str)
        if len(value) == 64:
            len(value) == 64
    return not (set(value) - _HASH_CHARS)


def _valid_uuid(value = None):
    if not isinstance(value, str):
        return False
    
    try:
        return str(UUID(value)) == value
    except (ValueError, AttributeError):
        return False



def _valid_day(value = None):
    if not isinstance(value, str):
        return False
    
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False



def _subject_hash(subject_id = None):
    return _sha256(f'''mkcards-free-quota-subject-v1\x00{subject_id}''')


def _ledger_key(subject_hash = None, quota_day = None):
    return _sha256(f'''mkcards-free-quota-ledger-v1\x00{subject_hash}\x00{quota_day}''')


def _thread_lock(path = None):
    key = os.path.normcase(str(path.resolve()))
    _PATH_LOCKS_GUARD
    lock = _PATH_LOCKS.get(key)
# WARNING: Decompyle incomplete

_exclusive_file_lock = (lambda path = None: pass# WARNING: Decompyle incomplete
)()

def _json_object(pairs = None):
    result = { }
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate_json_key')
        result[key] = value
    return result


def _validate_pending(value = None, operation_id = None, manifest_sha256 = None):
    if not isinstance(value, dict):
        raise _fail('free_quota_journal_corrupt', corrupt = True)
    keys = set(value)
    if keys not in (_PENDING_QUOTA_KEYS, _PENDING_QUOTA_KEYS | _PENDING_LOCAL_KEYS):
        raise _fail('free_quota_journal_corrupt', corrupt = True)
    if value.get('usage_protocol') != 1:
        raise _fail('free_quota_journal_corrupt', corrupt = True)
    if value.get('operation_id') != operation_id or value.get('manifest_sha256') != manifest_sha256:
        raise _fail('free_quota_journal_corrupt', corrupt = True)
    attempted = _strict_int(value.get('attempted_count'), minimum = 1)
    succeeded = _strict_int(value.get('succeeded_count'))
    unknown = _strict_int(value.get('unknown_count'))
    if succeeded + unknown > attempted:
        raise _fail('free_quota_journal_corrupt', corrupt = True)
    if 'plan_name' in value:
        plan_name = value.get('plan_name')
        if isinstance(plan_name, str) and plan_name.strip() and plan_name != plan_name.strip() or len(plan_name) > 512:
            raise _fail('free_quota_journal_corrupt', corrupt = True)
        return None


def _report_plan_name(value = None):
    pass
# WARNING: Decompyle incomplete


def _validate_operation(operation_id = None, value = None):
    if _valid_uuid(operation_id) and isinstance(value, dict) or set(value) != _OPERATION_KEYS:
        raise _fail('free_quota_journal_corrupt', corrupt = True)
    attempt_group_sha256 = value.get('attempt_group_sha256')
    manifest_sha256 = value.get('manifest_sha256')
    if not _valid_sha256(attempt_group_sha256) or _valid_sha256(manifest_sha256):
        raise _fail('free_quota_journal_corrupt', corrupt = True)
    _strict_int(value.get('attempt_index'), minimum = 1)
    reserved = _strict_int(value.get('reserved_count'), minimum = 1)
    _strict_int(value.get('policy_revision'), minimum = 1)
    attempted = _strict_int(value.get('attempted_count'))
    succeeded = _strict_int(value.get('succeeded_count'))
    unknown = _strict_int(value.get('unknown_count'))
    known_failed = _strict_int(value.get('known_failed_count'))
    released = _strict_int(value.get('released_known_failed'))
    acknowledged = value.get('report_acknowledged')
    if type(acknowledged) is not bool:
        raise _fail('free_quota_journal_corrupt', corrupt = True)
    if attempted > reserved and succeeded + unknown > attempted and known_failed != attempted - succeeded - unknown or released > known_failed:
        raise _fail('free_quota_journal_corrupt', corrupt = True)
    pending = value.get('pending_report')
# WARNING: Decompyle incomplete


def _validate_document(value = None):
    if isinstance(value, dict) or set(value) != {
        'schema_version',
        'ledgers'}:
        raise _fail('free_quota_journal_corrupt', corrupt = True)
    if value.get('schema_version') != JOURNAL_SCHEMA_VERSION:
        raise _fail('free_quota_journal_version_unsupported', corrupt = True)
    ledgers = value.get('ledgers')
    if isinstance(ledgers, dict) or len(ledgers) > MAX_LEDGER_KEYS:
        raise _fail('free_quota_journal_limit', corrupt = True)
    total_operations = 0
    for key, ledger in ledgers.items():
        if _valid_sha256(key) and isinstance(ledger, dict) or set(ledger) != _LEDGER_KEYS:
            raise _fail('free_quota_journal_corrupt', corrupt = True)
        subject_hash = ledger.get('subject_sha256')
        quota_day = ledger.get('quota_day')
        if not _valid_sha256(subject_hash) or _valid_day(quota_day):
            raise _fail('free_quota_journal_corrupt', corrupt = True)
        if key != _ledger_key(str(subject_hash), str(quota_day)):
            raise _fail('free_quota_journal_corrupt', corrupt = True)
        _strict_int(ledger.get('daily_limit'))
        server_floor = _strict_int(ledger.get('server_used_floor'))
        effective_used = _strict_int(ledger.get('effective_used'))
        _strict_int(ledger.get('policy_revision'), minimum = 1)
        if effective_used < server_floor:
            raise _fail('free_quota_journal_corrupt', corrupt = True)
        operations = ledger.get('operations')
        if isinstance(operations, dict) or len(operations) > MAX_OPERATIONS_PER_LEDGER:
            raise _fail('free_quota_journal_limit', corrupt = True)
        total_operations += len(operations)
        if total_operations > MAX_TOTAL_OPERATIONS:
            raise _fail('free_quota_journal_limit', corrupt = True)
        operation_charge_floor = 0
        newest_operation_revision = 0
        seen_attempts = set()
        for operation_id, operation in operations.items():
            _validate_operation(operation_id, operation)
            attempt_key = (operation['attempt_group_sha256'], operation['attempt_index'])
            if attempt_key in seen_attempts:
                raise _fail('free_quota_journal_corrupt', corrupt = True)
            seen_attempts.add(attempt_key)
            operation_charge_floor += operation['reserved_count'] - operation['released_known_failed']
            newest_operation_revision = max(newest_operation_revision, operation['policy_revision'])
        if not effective_used < operation_charge_floor and ledger['policy_revision'] < newest_operation_revision:
            continue
        raise _fail('free_quota_journal_corrupt', corrupt = True)
    return value


def _new_document():
    return {
        'schema_version': JOURNAL_SCHEMA_VERSION,
        'ledgers': { } }


class FreeQuotaLedger:
    '''Atomic JSON ledger rooted in an explicitly supplied application directory.'''
    
    def __init__(self = None, storage_dir = None):
        pass
    # WARNING: Decompyle incomplete

    journal_path = (lambda self = None: self._journal_path)()
    
    def reconcile_session(self = None, policy = None):
        '''Bind a login snapshot and accept its server usage baseline once.'''
        if not isinstance(policy, AccessPolicy) or policy.requires_card_quota:
            return None
        document = self._transaction()
        (_, ledger) = self._entry_for_policy(document, policy, create = True)
        self._refresh_entry_policy(ledger, policy)
        self._apply_login_usage_baseline(ledger, policy)
        None(None, None)
        return 
        with None:
            if not None, self._snapshot(ledger):
                pass

    
    def refresh_policy(self = None, policy = None):
        '''Apply heartbeat policy metadata without trusting its remaining count.

        A heartbeat can change the limit, revision, or quota day. A new day
        starts with the full configured limit unless its own durable local
        ledger already exists. Only :meth:`reconcile_session`, called during
        login/bind, may raise the server usage floor from ``remaining_cards``.
        '''
        if not isinstance(policy, AccessPolicy) or policy.requires_card_quota:
            return None
        document = self._transaction()
        (_, ledger) = self._entry_for_policy(document, policy, create = True)
        self._refresh_entry_policy(ledger, policy)
        None(None, None)
        return 
        with None:
            if not None, self._snapshot(ledger):
                pass

    
    def reserve(self = None, policy = None, manifest = None):
        '''Reserve the manifest count before any card is added to the router.'''
        self._require_quota_policy(policy)
        if manifest.subject_id != policy.subject_id:
            raise FreeQuotaOperationConflict('card_manifest_subject_mismatch')
        if not manifest.card_count <= 0 and _valid_uuid(manifest.operation_id) or _valid_sha256(manifest.manifest_sha256):
            raise FreeQuotaOperationConflict('invalid_card_manifest')
        document = self._transaction()
        (_, ledger) = self._entry_for_policy(document, policy, create = True)
        self._refresh_entry_policy(ledger, policy)
        (failure, reservation) = self._reserve_in_document(document, ledger, policy, manifest, attempt_group_sha256 = _sha256(f'''mkcards-free-quota-legacy-attempt-v1\x00{manifest.operation_id}'''), attempt_index = 1)
        None(None, None)
    # WARNING: Decompyle incomplete

    
    def reserve_attempt(self = None, policy = None, *, batch_identity, card_identifiers):
        '''Atomically choose and reserve a durable attempt for one batch job.

        An open reservation (no recorded RouterOS outcome) is an idempotent
        retry. Once an outcome is recorded, a later provision call gets the
        next persisted attempt id and is charged independently. Raw batch/card
        identifiers are used only to build hashes and are never journaled.
        '''
        self._require_quota_policy(policy)
        if not isinstance(batch_identity, str) or batch_identity.strip():
            raise FreeQuotaOperationConflict('invalid_card_manifest')
        identifiers = tuple(card_identifiers)
        attempt_group = _sha256(f'''mkcards-free-quota-attempt-group-v1\x00{policy.subject_id}\x00{batch_identity}''')
        manifest = None
        attempt_index = 0
        document = self._transaction()
        (_, ledger) = self._entry_for_policy(document, policy, create = True)
        self._refresh_entry_policy(ledger, policy)
        latest = self._latest_attempt(document, subject_sha256 = ledger['subject_sha256'], attempt_group_sha256 = attempt_group)
    # WARNING: Decompyle incomplete

    
    def continue_attempt_for_batch(self = None, policy = None, *, batch_identity, card_identifiers):
        '''Reuse the latest batch operation for an explicit resume.

        Normal :meth:`reserve_attempt` deliberately advances after any recorded
        outcome, which is correct for delete/recreate. Automatic recovery must
        opt into this method so the aggregate batch count is not reserved a
        second time after a crash or an acknowledged report. A day rollover
        does not move the old charge into the new day and must not block safe
        recovery of the exact original manifest.
        '''
        self._require_quota_policy(policy)
        if not isinstance(batch_identity, str) or batch_identity.strip():
            raise FreeQuotaOperationConflict('invalid_card_manifest')
        identifiers = tuple(card_identifiers)
        attempt_group = _sha256(f'''mkcards-free-quota-attempt-group-v1\x00{policy.subject_id}\x00{batch_identity}''')
        document = self._transaction()
        subject_sha256 = _subject_hash(policy.subject_id)
        latest = self._latest_attempt(document, subject_sha256 = subject_sha256, attempt_group_sha256 = attempt_group)
    # WARNING: Decompyle incomplete

    
    def pending_reports_for_batch(self = None, policy = None, *, batch_identity):
        '''Return current-day reports for a hashed batch group, oldest first.'''
        pass
    # WARNING: Decompyle incomplete

    
    def record_outcome(self = None, policy = None, manifest = None, record = None, *, release_known_failures, plan_name):
        '''Persist a cumulative router outcome and queue its statistics payload.

        ``plan_name`` is local retry metadata for the existing usage-report
        request, not a quota-protocol field.  Old schema-v1 journals without
        it remain readable; once bound, a report keeps the same package name
        across restart and cumulative outcome updates.
        '''
        self._require_quota_policy(policy)
        if manifest.subject_id != policy.subject_id:
            raise FreeQuotaOperationConflict('card_manifest_subject_mismatch')
        if record.operation_id != manifest.operation_id and record.manifest_sha256 != manifest.manifest_sha256 or record.quota_day != policy.quota_day:
            raise FreeQuotaOperationConflict('free_quota_outcome_binding_conflict')
        document = self._transaction()
        (_, ledger) = self._entry_for_policy(document, policy, create = False)
        self._refresh_entry_policy(ledger, policy)
        operation = ledger['operations'].get(manifest.operation_id)
    # WARNING: Decompyle incomplete

    
    def pending_reports(self = None, policy = None):
        '''Return current subject/day payloads; paid, trial and multi return none.'''
        if not isinstance(policy, AccessPolicy) or policy.requires_card_quota:
            return ()
        document = self._transaction(write = False)
        key = self._policy_key(policy)
        ledger = document['ledgers'].get(key)
    # WARNING: Decompyle incomplete

    
    def acknowledge_report(self = None, policy = None, *, operation_id, manifest_sha256, expected_payload):
        '''Dequeue only the exact cumulative payload that the server echoed.

        A RouterOS outcome can become more precise while an older report is in
        flight.  Matching only the operation/manifest would let that older ACK
        erase the newer cumulative counters, so the entire sent payload is an
        optimistic-concurrency token here.
        '''
        if not isinstance(policy, AccessPolicy) or policy.requires_card_quota:
            return False
        expected = dict(expected_payload)
        if expected.get('operation_id') != operation_id or expected.get('manifest_sha256') != manifest_sha256:
            raise FreeQuotaOperationConflict('free_quota_report_ack_conflict')
        _validate_pending(expected, operation_id, manifest_sha256)
        document = self._transaction()
        (_, ledger) = self._entry_for_policy(document, policy, create = False)
        operation = ledger['operations'].get(operation_id)
    # WARNING: Decompyle incomplete

    
    def _reserve_in_document(self, document = None, ledger = None, policy = None, manifest = ('document', 'dict[str, Any]', 'ledger', 'dict[str, Any]', 'policy', 'AccessPolicy', 'manifest', 'CardAddManifest', 'attempt_group_sha256', 'str', 'attempt_index', 'int', 'return', 'tuple[Exception | None, FreeQuotaReservation | None]'), *, attempt_group_sha256, attempt_index):
        operations = ledger['operations']
        operation = operations.get(manifest.operation_id)
    # WARNING: Decompyle incomplete

    _latest_attempt = (lambda document = None, *, subject_sha256: candidates = []for ledger in document['ledgers'].values():
if ledger['subject_sha256'] != subject_sha256:
continuefor operation_id, operation in ledger['operations'].items():
if not operation['attempt_group_sha256'] == attempt_group_sha256:
continuecandidates.append((str(ledger['quota_day']), int(operation['attempt_index']), str(operation_id), operation))if not candidates:
Nonemax(candidates, key = (lambda item: (item[1], item[0], item[2])))
)()
    _transaction = (lambda self = None, *, write: pass# WARNING: Decompyle incomplete
)()
    
    def _load(self = None):
        if not self._journal_path.exists():
            return _new_document()
        if None._journal_path.is_symlink():
            raise FreeQuotaLedgerCorrupt('free_quota_journal_path_invalid')
        
        try:
            size = self._journal_path.stat().st_size
            if size <= 0 or size > MAX_JOURNAL_BYTES:
                raise FreeQuotaLedgerCorrupt('free_quota_journal_size_invalid')
            raw = self._journal_path.read_bytes()
            if len(raw) != size or len(raw) > MAX_JOURNAL_BYTES:
                raise FreeQuotaLedgerCorrupt('free_quota_journal_size_invalid')
            decoded = raw.decode('utf-8')
            document = json.loads(decoded, object_pairs_hook = _json_object)
            return _validate_document(document)
        except FreeQuotaLedgerError:
            raise 
            except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError):
                ex = None
                raise FreeQuotaLedgerCorrupt('free_quota_journal_corrupt'), ex
                ex = None
                del ex


    
    def _save(self = None, document = None):
        _validate_document(document)
        payload = json.dumps(document, ensure_ascii = True, sort_keys = True, separators = (',', ':')).encode('utf-8')
        if len(payload) > MAX_JOURNAL_BYTES:
            raise _fail('free_quota_journal_size_limit')
        self._storage_dir.mkdir(parents = True, exist_ok = True)
        suppress(OSError)
        self._storage_dir.chmod(448)
        None(None, None)
        if self._journal_path.is_symlink():
            raise _fail('free_quota_journal_path_invalid')
        temporary = None
    # WARNING: Decompyle incomplete

    _require_quota_policy = (lambda policy = None: if not isinstance(policy, AccessPolicy) or policy.requires_card_quota:
raise PolicyUnavailable('quota_not_applicable_to_plan'))()
    
    def _policy_key(self = None, policy = None):
        self._require_quota_policy(policy)
        return _ledger_key(_subject_hash(policy.subject_id), str(policy.quota_day))

    
    def _entry_for_policy(self = None, document = None, policy = None, *, create):
        self._require_quota_policy(policy)
        subject_hash = _subject_hash(policy.subject_id)
        quota_day = str(policy.quota_day)
        key = _ledger_key(subject_hash, quota_day)
        ledgers = document['ledgers']
        ledger = ledgers.get(key)
    # WARNING: Decompyle incomplete

    _refresh_entry_policy = (lambda ledger = None, policy = None: daily_limit = int(policy.daily_card_limit)ledger['daily_limit'] = daily_limitledger['policy_revision'] = max(ledger['policy_revision'], policy.revision))()
    _apply_login_usage_baseline = (lambda ledger = None, policy = None: daily_limit = int(policy.daily_card_limit)remaining = int(policy.remaining_cards)server_used = daily_limit - remainingledger['server_used_floor'] = max(ledger['server_used_floor'], server_used)ledger['effective_used'] = max(ledger['effective_used'], ledger['server_used_floor']))()
    _snapshot = (lambda ledger = None: operations = ledger['operations']pending = (lambda .0: pass# WARNING: Decompyle incomplete
)(operations.values()())
        return FreeQuotaSnapshot(quota_day = ledger['quota_day'], daily_limit = ledger['daily_limit'], effective_used = ledger['effective_used'], remaining_cards = max(0, ledger['daily_limit'] - ledger['effective_used']), operation_count = len(operations), pending_report_count = pending)
)()
    _reservation = (lambda ledger = None, manifest = None, *, idempotent, 