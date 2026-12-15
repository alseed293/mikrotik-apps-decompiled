# Source Generated with Decompyle++
# File: usermanager_incremental.pyc (Python 3.12)

'''Validated User Manager API reads.'''
from collections.abc import Callable, Mapping, Sequence
import logging
import re
import time
from routeros_api.exceptions import FatalRouterOsApiError, RouterOsApiCommunicationError, RouterOsApiConnectionError, RouterOsApiFatalCommunicationError, RouterOsApiParsingError
from mkcards.infra.text_encoding import decode_legacy_text
UM_API_COUNTER_ALIASES = {
    'transfer-used': ('transfer_used', 'transfer'),
    'download-used': ('download_used', 'download', 'total-download'),
    'upload-used': ('upload_used', 'upload', 'total-upload'),
    'uptime-used': ('total-uptime',) }
UM_API_USAGE_FIELDS = (lambda .0: pass# WARNING: Decompyle incomplete
)(UM_API_COUNTER_ALIASES.items()())

def normalize_api_counter_fields(row = None):
    '''Map version-specific counters without replacing an explicit primary value.'''
    result = dict(row)
    for primary, aliases in UM_API_COUNTER_ALIASES.items():
        if not primary not in result:
            continue
        for alias in aliases:
            if not alias in result:
                continue
            result[primary] = result[alias]
            aliases
    return result


def normalize_user_remote_id(value = None):
    '''Use the same identity for decimal snapshot IDs and hexadecimal API IDs.'''
    if isinstance(value, bytes):
        value = value.decode('utf-8')
# WARNING: Decompyle incomplete


def user_remote_id(row = None):
    if not row.get('.id'):
        row.get('.id')
        if not row.get('id'):
            row.get('id')
    return normalize_user_remote_id('')


def validated_user_ids(rows = None):
    pass
# WARNING: Decompyle incomplete


def fetch_new_user_rows(resource = None, *, remote_ids, local_ids, progress):
    '''Fetch at most 1000 missing IDs per request; reject incomplete batches.'''
    pass
# WARNING: Decompyle incomplete


def fetch_counted_user_rows(resource = None, *, local_ids, remote_count, proplist, progress):
    '''Refresh local IDs when counts agree; fall back if an ID disappeared.'''
    pass
# WARNING: Decompyle incomplete

_V7_MONITOR_BATCH_SIZE = 100
_V7_BROKEN_API_STREAM_ERRORS = (OSError, RouterOsApiConnectionError, RouterOsApiFatalCommunicationError, FatalRouterOsApiError, RouterOsApiParsingError)

def _api_field(row, field):
    if field in row:
        return row[field]
    return None.get(field.encode('ascii'))


def _api_text(value):
    if isinstance(value, bytes):
        if not decode_legacy_text(value, strip = False):
            decode_legacy_text(value, strip = False)
        return ''
    if None(value, str):
        return value
    raise None('err_um_domain_api_sync_required')


def _valid_v7_uptime(value):
    if re.fullmatch('[0-9]+', value):
        return True
    if re.fullmatch('(?:[0-9]+(?:\\.[0-9]+)?(?:w|d|h|m|s|ms|us|ns)\\s*)+', value):
        return True
    return re.fullmatch('(?:(?:[0-9]+[wdhms])+\\s*)?[0-9]+:[0-9]{2}(?::[0-9]{2}(?:\\.[0-9]+)?)?', value) is not None


def _bind_v7_monitor_row(fetched, *, remote_id):
    if not isinstance(fetched, list) and len(fetched) != 1 or isinstance(fetched[0], dict):
        raise ValueError('err_um_domain_api_count_mismatch')
    row = fetched[0]
    for field in ('.id', 'id'):
        if not field in row and field.encode('ascii') in row:
            continue
        if not normalize_user_remote_id(_api_field(row, field)) != remote_id:
            continue
        raise ValueError('err_um_domain_api_count_mismatch')
    current = {
        '.id': remote_id }
    for field in ('total-uptime', 'total-download', 'total-upload'):
        value = _api_field(row, field)
        text = str(value) if type(value) is int else _api_text(value)
        text = text.strip()
        if not field == 'total-uptime' or _valid_v7_uptime(text):
            raise ValueError('err_um_domain_api_sync_required')
        if not re.fullmatch('[0-9]+', text):
            raise ValueError('err_um_domain_api_sync_required')
        current[field] = text
    profile = _api_field(row, 'actual-profile')
# WARNING: Decompyle incomplete


def _fetch_v7_monitor_batch(resource, *, remote_ids):
    '''Bind each sole monitor reply to its request ID; never infer reply order.'''
    async_call = getattr(resource, 'call_async', None)
# WARNING: Decompyle incomplete


def _v7_user_profile_states(rows, *, profile_rows):
    if not isinstance(profile_rows, list):
        raise ValueError('err_um_domain_api_sync_required')
    selected_ids = set(validated_user_ids(rows))
    names = { }
# WARNING: Decompyle incomplete


def enrich_v7_user_rows(resource = None, rows = {
    'profiles_enabled': False,
    'profile_rows': None,
    'progress': None }, *, profiles_enabled, profile_rows, progress):
    '''Read current counters and optional fresh profile states before publication.'''
    ids = validated_user_ids(rows)
    if (lambda .0: pass# WARNING: Decompyle incomplete
)(ids()):
        raise ValueError('err_um_domain_api_count_mismatch')
# WARNING: Decompyle incomplete

