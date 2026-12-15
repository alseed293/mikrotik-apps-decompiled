# Source Generated with Decompyle++
# File: client_file_transport.pyc (Python 3.12)

from __future__ import annotations
import concurrent.futures as concurrent
import contextlib
import hashlib
import http.client as http
import ipaddress
import json
import re
import ssl
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable
from urllib import error, parse, request
from runtime_bootstrap import apply_runtime_profile_to_environ
from cloud_client_api import CLOUD_FILE_DOWNLOAD_CHUNK_SIZE
API_CONNECTION_FAILED_REASON = 'api_connection_failed'
API_CONNECTION_FAILED_MESSAGE = 'تعذر الاتصال بسرفر التحكم. قد يكون السبب ضعف أو انقطاع الإنترنت.'
LOCAL_CLIENT_API_HOSTS = {
    '::1',
    '10.0.2.2',
    '127.0.0.1',
    'localhost'}
_CLOUD_FILE_PARALLEL_MIN_BYTES = 2097152
_CLOUD_FILE_PARALLEL_PART_BYTES = 2097152
_CLOUD_FILE_PARALLEL_WORKERS = 4
_CLOUD_FILE_RANGE_READ_BYTES = 262144
_CLOUD_FILE_PARALLEL_DOWNLOAD_ENABLED = False

class MikroCardsClientAPIError(Exception):
    pass
# WARNING: Decompyle incomplete


class MikroCardsApiError(MikroCardsClientAPIError):
    pass


def client_api_certificate_date_error(exc = None):
    '''Identify a certificate validity error without guessing the device clock.'''
    cause = exc.reason if isinstance(exc, error.URLError) else exc
    verify_code = getattr(cause, 'verify_code', None)
    if isinstance(cause, ssl.SSLCertVerificationError) or verify_code not in frozenset({9, 10}):
        return None
    reason = 'client_api_certificate_date_invalid'
    details = {
        'reason': reason,
        'certificate_verify_code': verify_code,
        'detection_stage': 'tls_handshake',
        'time_diagnosis': 'undetermined',
        'timestamp_source': 'device_system_clock_unverified' }
    
    try:
        observed = datetime.now(timezone.utc)
        details['device_time_utc'] = observed.isoformat(timespec = 'seconds')
        details['device_time_local'] = observed.astimezone().isoformat(timespec = 'seconds')
        return MikroCardsClientAPIError(reason, payload = details)
    except (OSError, OverflowError, ValueError):
        continue



class _CloudFileRangeUnsupported(RuntimeError):
    '''Signal that the artifact endpoint must use the legacy stream path.'''
    pass


def _parse_cloud_file_content_range(value = None):
    if not value:
        value
    match = re.fullmatch('bytes\\s+(\\d+)-(\\d+)/(\\d+)', str('').strip().casefold())
# WARNING: Decompyle incomplete


def _canonical_request_payload_bytes(payload = None):
    pass
# WARNING: Decompyle incomplete


def _client_api_connection_error_payload(*, base_url, path, error_message, attempts):
    if not error_message:
        error_message
    payload = {
        'reason': API_CONNECTION_FAILED_REASON,
        'message': API_CONNECTION_FAILED_MESSAGE,
        'base_url': base_url,
        'path': path,
        'network_hint': 'internet_connection_may_be_weak_or_unavailable',
        'error': str('').strip() }
# WARNING: Decompyle incomplete


def _is_retryable_client_api_error(exc = None):
    if isinstance(exc, ssl.SSLError):
        return False
    if isinstance(exc, error.HTTPError):
        return False
    if isinstance(exc, error.URLError):
        return True
    if isinstance(exc, http.client.HTTPException):
        return True
    if isinstance(exc, (TimeoutError, OSError)):
        return True
    return False


def is_local_client_api_base_url(base_url = None):
    apply_runtime_profile_to_environ()
    if not base_url:
        base_url
    parsed = parse.urlparse(str('').strip())
    if not parsed.hostname:
        parsed.hostname
    host = str('').strip().lower()
    if not host:
        return False
    if host in LOCAL_CLIENT_API_HOSTS:
        return True
    
    try:
        ip = ipaddress.ip_address(host)
        return bool(ip.is_loopback)
    except ValueError:
        return False



def client_api_transport_security_error(base_url = None, *, tls_sha256_pins, tls_spki_sha256_pins):
    if not base_url:
        base_url
    normalized_base_url = str('').strip()
    if not normalized_base_url:
        return None
    parsed = parse.urlparse(normalized_base_url)
    if not parsed.scheme:
        parsed.scheme
    scheme = str('').strip().lower()
    if not parsed.hostname:
        parsed.hostname
    host = str('').strip().lower()
    if not scheme or host:
        return 'client_api_base_url_invalid'
    if scheme not in frozenset({'http', 'https'}):
        return 'client_api_base_url_invalid'
    if scheme != 'https':
        return 'client_api_https_required'
    normalized_leaf_pins = (lambda .0: pass# WARNING: Decompyle incomplete
)(tls_sha256_pins())
    normalized_spki_pins = (lambda .0: pass# WARNING: Decompyle incomplete
)(tls_spki_sha256_pins())
    if not normalized_leaf_pins and normalized_spki_pins:
        return 'client_api_tls_pins_required'


class ClientFileTransportMixin:
    
    def _read_cloud_file_range(self = None, *, method, path, body, headers, start, end, expected_total):
        '''Read one authenticated byte range over its own TCP connection.'''
        expected_length = (int(end) - int(start)) + 1
        last_network_exc = None
    # WARNING: Decompyle incomplete

    
    def _send_file_parallel_ranges(self = None, *, method, path, body, headers, destination, expected_size, max_response_bytes, progress):
        '''Download a large Cloud artifact over bounded parallel byte ranges.'''
        pass
    # WARNING: Decompyle incomplete

    
    def _send_file(self = None, method = None, path = None, payload = None, *, destination, accept, max_response_bytes, expected_size, progress, chunk_size):
        '''Stream an authenticated response into a caller-owned temporary file.'''
        security_error = client_api_transport_security_error(self.base_url, tls_sha256_pins = self.tls_sha256_pins, tls_spki_sha256_pins = self.tls_spki_sha256_pins)
        if security_error:
            raise MikroCardsClientAPIError(security_error, payload = {
                'reason': security_error,
                'message': security_error,
                'base_url': self.base_url,
                'path': path })
        request_payload = self._attach_session_binding_payload(payload)
    # WARNING: Decompyle incomplete


