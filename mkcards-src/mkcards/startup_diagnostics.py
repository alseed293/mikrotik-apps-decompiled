# Source Generated with Decompyle++
# File: startup_diagnostics.pyc (Python 3.12)

"""Best-effort production startup reports, independent of the UI and storage.

Keep imports here in the standard library: the controller's protected imports
and database are among the things this monitor must be able to diagnose.
"""
from __future__ import annotations
import asyncio
import json
import os
import re
import sys
import threading
import time
import traceback
import uuid
from typing import Callable
_active: 'StartupDiagnostics | None' = None
_SECRET_NAME = '(?:[\\w-]*(?:password|passwd|secret|token)|api[_-]?key|private[_-]?key|[\\w-]*master[_-]?seed)'

def _redact(value = None, limit = None):
    text = value.replace('\x00', '')
    for key, secret in tuple(os.environ.items()):
        if not re.search(_SECRET_NAME, key, re.IGNORECASE):
            continue
        if not len(secret) >= 8:
            continue
        text = text.replace(secret, '<redacted>')
    text = re.sub('(?i)\\b(?:proxy-)?authorization\\s*:\\s*[^\\r\\n]+', 'Authorization: <redacted>', text)
    text = re.sub('(?i)\\bbearer\\s+[a-z0-9._~+/=-]+', 'Bearer <redacted>', text)
    text = re.sub(f'''(?i)(\\b{_SECRET_NAME}\\b[\\"\']?\\s*[:=]\\s*)(\\"[^\\"]*\\"|\'[^\']*\'|[^\\s,;}}\\]]+)''', '\\1<redacted>', text)
    text = re.sub('(https?://)[^/\\s@]+@', '\\1<redacted>@', text, flags = re.IGNORECASE)
    return text[:limit]


def _env_first(*names):
    return (lambda .0: pass# WARNING: Decompyle incomplete
)(names(), '')


def _tls_pins(*names):
    pass
# WARNING: Decompyle incomplete


def _send_startup_report(payload = None):
    __version__ = __version__
    import mkcards
    MikroCardsClientAPI = MikroCardsClientAPI
    import mkcards.client_integration.mikrocards_client_api
    base_url = _env_first('MKCARDS_CLIENT_API_BASE_URL', 'MKCARDS_API_BASE_URL', 'MKCARDS_CLIENT_API_DEFAULT_BASE_URL', 'MKCARDS_API_DEFAULT_BASE_URL')
    if not base_url:
        return None
    if not _env_first('MKCARDS_CLIENT_API_TLS_CA_CERT_PEM', 'MKCARDS_API_TLS_CA_CERT_PEM', 'MKCARDS_CLIENT_API_DEFAULT_TLS_CA_CERT_PEM', 'MKCARDS_API_DEFAULT_TLS_CA_CERT_PEM'):
        _env_first('MKCARDS_CLIENT_API_TLS_CA_CERT_PEM', 'MKCARDS_API_TLS_CA_CERT_PEM', 'MKCARDS_CLIENT_API_DEFAULT_TLS_CA_CERT_PEM', 'MKCARDS_API_DEFAULT_TLS_CA_CERT_PEM')
    client = MikroCardsClientAPI(base_url = base_url, timeout = 3, retry_attempts = 2, tls_sha256_pins = _tls_pins('MKCARDS_CLIENT_API_TLS_PINS', 'MKCARDS_CLIENT_API_DEFAULT_TLS_PINS', 'MKCARDS_API_DEFAULT_TLS_PINS'), tls_spki_sha256_pins = _tls_pins('MKCARDS_CLIENT_API_TLS_SPKI_PINS', 'MKCARDS_CLIENT_API_DEFAULT_TLS_SPKI_PINS', 'MKCARDS_API_DEFAULT_TLS_SPKI_PINS'), tls_ca_cert_pem = None)
# WARNING: Decompyle incomplete


class StartupDiagnostics:
    '''Watch one startup without making UI progress depend on report delivery.'''
    
    def __init__(self = None, *, send, stall_after):
        if not send:
            send
        self._send = _send_startup_report
        self._stall_after = stall_after
        self._started = time.monotonic()
        self._startup_id = uuid.uuid4().hex
        self._thread_id = threading.get_ident()
        self._lock = threading.Lock()
        self._finished = threading.Event()
        self._stages = []
        self._failure = None
        self._previous = None
        self._worker = threading.Thread(target = self._watch, name = 'mkcards-startup-report', daemon = True)

    
    def __enter__(self = None):
        global _active
        self._started = time.monotonic()
        self._thread_id = threading.get_ident()
        self._previous = _active
        _active = self
        self.mark('python_main')
        
        try:
            self._worker.start()
            return self
        except Exception:
            return self


    
    def __exit__(self = None, exc_type = None, exc = None, tb = ('return', 'None')):
        pass
    # WARNING: Decompyle incomplete

    
    def mark(self = None, stage = None):
        self._lock
        self._stages.append({
            'stage': stage,
            'elapsed_seconds': round(time.monotonic() - self._started, 3) })
        self._stages = self._stages[-24:]
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def _payload(self = None, code = None, message = None, stack = None, *, failure_type):
        self._lock
        stages = list(self._stages)
        None(None, None)
    # WARNING: Decompyle incomplete

    
    def _deliver(self = None, payload = None):
        
        try:
            self._send(payload)
            return None
        except Exception:
            return None


    
    def _watch(self = None):
        pass
    # WARNING: Decompyle incomplete



def mark_startup_stage(stage = None):
    monitor = _active
# WARNING: Decompyle incomplete


def production_startup_diagnostics():
    '''Report startup failures for the mandatory production runtime policy.'''
    return StartupDiagnostics()

