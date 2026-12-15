# Source Generated with Decompyle++
# File: routeros_api.pyc (Python 3.12)

'''
تغليف بسيط لمكتبة `routeros-api`.

يوفر Context Manager (`RouterOsApiSession`) لإنشاء اتصال بالراوتر ثم استخدام `resource(path)`
للوصول لموارد RouterOS API.
'''
from __future__ import annotations
from contextlib import AbstractContextManager, suppress
from dataclasses import dataclass
import logging
import re
import secrets
import socket
import time
from typing import Any, Callable
from urllib.parse import urlparse
from routeros_api import RouterOsApiPool
from routeros_api import exceptions as ros_exceptions
from mkcards.domain.entities import Router
ROUTEROS_CONNECTION_FAILED_MESSAGE = 'تعذر الاتصال بالراوتر. تحقق من الشبكة أو ضعف الإنترنت أو عنوان الراوتر والمنفذ.'
_LOG = logging.getLogger('mkcards')
_SCRIPT_RUNNER_WAITING = 'mkcards_waiting'
_SCRIPT_RUNNER_RUNNING = 'mkcards_running'
_SCRIPT_RUNNER_OK = 'mkcards_ok'
_SCRIPT_RUNNER_ERROR = 'mkcards_error'

def extract_routeros_add_result_id(result = None):
    '''Extract the internal RouterOS ID returned by an ``add`` command.'''
    pass
# WARNING: Decompyle incomplete


def run_routeros_script_by_id(scripts = None, *, script_id):
    '''Run a repository script by the internal ID returned from ``add``.'''
    if not script_id:
        script_id
    normalized_id = str('').strip()
    if not normalized_id:
        raise RuntimeError('RouterOS did not return an internal ID for the temporary script')
    scripts.call('run', {
        '.id': normalized_id })


def build_routeros_status_wrapped_source(*, script_id, source, preserve_status_prefix):
    '''Wrap a temporary script so runtime failures remain observable over API.'''
    if not script_id:
        script_id
    normalized_id = str('').strip()
# WARNING: Decompyle incomplete


def _routeros_script_status(scripts = None, *, script_id):
    pass
# WARNING: Decompyle incomplete


def _first_routeros_mapping(rows = None):
    if isinstance(rows, dict):
        return rows
    
    try:
        for row in rows:
            if not isinstance(row, dict):
                continue
                
                try:
                    
                    return rows, row
                    
                    try:
                        return None
                    except TypeError:
                        return None





def _is_routeros_script_run_bad_path(exc = None):
    seen = set()
    current = exc
# WARNING: Decompyle incomplete


def _run_routeros_script_via_scheduler(session = None, scripts = None, *, script_id, timeout_seconds, poll_interval_seconds, success_status_prefixes):
    pass
# WARNING: Decompyle incomplete


def run_routeros_script_with_scheduler_fallback(session = None, scripts = None, *, script_id, timeout_seconds, poll_interval_seconds, success_status_prefixes):
    '''Run a script by ID, falling back only when ROS rejects the run API path.'''
    pass
# WARNING: Decompyle incomplete


def run_routeros_app_split_scripts(session = None, *, items, chunk_size, runner_name_prefix, source_builder):
    '''Split work in the app and execute each chunk as one RouterOS script.

    Every owned temporary script records failed item indexes in its comment as
    ``done:,...``.  The return value contains absolute indexes across all app
    chunks, allowing callers to update only successful local rows.
    '''
    if not items:
        return set()
    scripts = None.resource('/system/script')
    failed_indexes = set()
    if not chunk_size:
        chunk_size
    safe_chunk_size = max(1, min(128, int(64)))
    if not runner_name_prefix:
        runner_name_prefix
    if not str('mkcards_batch').strip():
        str('mkcards_batch').strip()
    owned_prefix = 'mkcards_batch'
# WARNING: Decompyle incomplete


def cleanup_mkcards_expired_rebuild_runtime(session = None):
    '''Remove only stale MKCards rebuild schedulers, jobs, and repository scripts.

    Cleanup is intentionally ID-targeted. It never removes arbitrary RouterOS
    jobs or scripts and performs no User Manager database scan.
    '''
    removed = {
        'schedulers': 0,
        'jobs': 0,
        'scripts': 0 }
    
    def _rows(resource = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _internal_id(row = None):
        if not row.get('.id'):
            row.get('.id')
            if not row.get('id'):
                row.get('id')
                if not row.get(b'.id'):
                    row.get(b'.id')
        value = row.get(b'id')
        if not value:
            value
        normalized = str('').strip()
        if re.fullmatch('\\*[0-9A-Fa-f]+', normalized):
            return normalized

    schedulers = session.resource('/system/scheduler')
    for row in _rows(schedulers):
        if not row.get('name'):
            row.get('name')
            if not row.get(b'name'):
                row.get(b'name')
        name = str('').strip().lower()
        item_id = _internal_id(row)
        if not item_id:
            continue
        if not name.startswith('mkcards_api_runner_'):
            continue
        schedulers.remove(numbers = item_id)
    session.resource('/system/script/job') = None
    for row in _rows(jobs):
        if not row.get('script'):
            row.get('script')
            if not row.get('name'):
                row.get('name')
                if not row.get(b'script'):
                    row.get(b'script')
                    if not row.get(b'name'):
                        row.get(b'name')
        script_name = str('').strip().lower()
        item_id = _internal_id(row)
        is_mkcards_rebuild = script_name.startswith('mkcards_expired_rebuild_')
        is_mkcards_bridge = script_name.startswith('mkcards_api_runner_')
        if not item_id:
            continue
        if not is_mkcards_rebuild and is_mkcards_bridge:
            continue
        jobs.remove(numbers = item_id)
    session.resource('/system/script') = None
    for row in _rows(scripts):
        if not row.get('name'):
            row.get('name')
            if not row.get(b'name'):
                row.get(b'name')
        name = str('').strip().lower()
        item_id = _internal_id(row)
        if not item_id:
            continue
        if not name.startswith('mkcards_expired_rebuild_'):
            continue
        scripts.remove(numbers = item_id)
    _LOG.info('mkcards_expired_rebuild_runtime_cleanup schedulers=%s jobs=%s scripts=%s', removed['schedulers'], removed['jobs'], removed['scripts'])
    return removed
    except Exception:
        continue
    except Exception:
        continue
    except Exception:
        continue

RouterOsOptions = <NODE:12>()

def normalize_routeros_endpoint(host = None, port = None):
    '''Normalize user-entered RouterOS endpoints before opening the TCP socket.'''
    if not host:
        host
    raw_host = str('').strip()
    if not port:
        port
    resolved_port = int(8728)
    if not raw_host:
        return (raw_host, resolved_port)
    candidate = raw_host if None in raw_host else f'''//{raw_host}'''
# WARNING: Decompyle incomplete


def is_routeros_connection_error(exc = None):
    '''Return True for transient RouterOS socket/connectivity failures.'''
    pass
# WARNING: Decompyle incomplete


def routeros_connection_error_payload(*, host, port, error_message):
    (clean_host, clean_port) = normalize_routeros_endpoint(host, port)
    if not error_message:
        error_message
    return {
        'reason': 'routeros_connection_failed',
        'message': ROUTEROS_CONNECTION_FAILED_MESSAGE,
        'host': clean_host,
        'port': int(clean_port),
        'network_hint': 'router_or_internet_connection_may_be_weak_or_unavailable',
        'error': str('').strip() }


def RouterOsApiSession():
    '''RouterOsApiSession'''
    __doc__ = 'جلسة اتصال RouterOS API تدعم الاستخدام مع `with`.'
    
    def __init__(self = None, *, router, options):
        self._router = router
        if not options:
            options
        self._options = RouterOsOptions()
        self._pool = None
        self._api = None

    
    def connect(self = None):
        '''فتح الاتصال وإرجاع الجلسة.'''
        self.disconnect()
        (host, port) = normalize_routeros_endpoint(self._router.host, self._router.port)
    # WARNING: Decompyle incomplete

    
    def reconnect(self = None):
        '''إعادة فتح جلسة RouterOS API على نفس بيانات الراوتر.'''
        return self.connect()

    
    def disconnect(self = None):
        '''إغلاق الاتصال الحالي إن وجد.'''
        pass
    # WARNING: Decompyle incomplete

    
    def __enter__(self = None):
        return self.connect()

    
    def resource(self = None, path = None):
        '''إرجاع مورد RouterOS API عبر مسار (مثال: `/ip/hotspot/user`).'''
        pass
    # WARNING: Decompyle incomplete

    
    def __exit__(self = None, exc_type = None, exc = None, tb = ('return', 'None')):
        '''إغلاق الاتصال وتحرير الموارد.'''
        self.disconnect()


RouterOsApiSession = <NODE:27>(RouterOsApiSession, 'RouterOsApiSession', AbstractContextManager['RouterOsApiSession'])
