# Source Generated with Decompyle++
# File: config.pyc (Python 3.12)

from __future__ import annotations
import contextlib
import hashlib
import hmac
import http.client as http
import json
import math
import os
import re
import ssl
import sys
import threading
import time
import uuid
from contextlib import contextmanager
from collections import deque
from datetime import datetime, timezone
from email.utils import format_datetime, parsedate_to_datetime
from pathlib import Path
from typing import Any, Callable, Iterator
from urllib import error, parse, request
from cryptography import x509
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
from runtime_bootstrap import apply_runtime_profile_to_environ
from android_security_bridge import android_security_bridge_root as _resolved_android_security_bridge_root, load_startup_security_into_environ, request_close_android_application
from client_api_actions import ClientActionsMixin
from client_build_info import client_build_info_enabled, current_client_build_info
from client_file_transport import API_CONNECTION_FAILED_MESSAGE, API_CONNECTION_FAILED_REASON, ClientFileTransportMixin, MikroCardsApiError, MikroCardsClientAPIError, _canonical_request_payload_bytes, _client_api_connection_error_payload, _is_retryable_client_api_error, client_api_certificate_date_error, client_api_transport_security_error
from cloud_client_api import CloudClientAPIMixin, _CLOUD_BROWSER_RELAY_PATHS, _CLOUD_BROWSER_RELAY_REQUESTS_PATH, _read_cloud_relay_json_response
from config import ClientApiConfig, DEFAULT_API_BASE_URL
DEVICE_TYPE_MIKROTIK = 'mikrotik'
DEVICE_TYPE_LAPTOP = 'laptop'
DEVICE_TYPE_RADIUS = 'radius'
ANDROID_PLAY_INTEGRITY_BRIDGE_TIMEOUT_SECONDS = 12
ANDROID_PLAY_INTEGRITY_BRIDGE_POLL_SECONDS = 0.2
ANDROID_PLAY_INTEGRITY_REFRESH_BRIDGE_TIMEOUT_SECONDS = 60
ANDROID_HARDWARE_ATTESTATION_BRIDGE_TIMEOUT_SECONDS = 15
ANDROID_HARDWARE_ATTESTATION_PROOF_ATTEMPTS = 2
ANDROID_HARDWARE_ATTESTATION_CHALLENGE_PATH = '/api/client/android-key-attestation/challenge'
_ANDROID_HARDWARE_ATTESTATION_BOOTSTRAP_PATHS = frozenset({
    '/api/client/check-account',
    '/api/client/register-trial',
    '/api/client/v2/customer-auth/login',
    '/api/client/v2/customer-auth/challenge',
    '/api/client/v2/customer-accounts/register',
    '/api/client/v2/customer-auth/admin-enroll-device'})
_ANDROID_HARDWARE_ATTESTATION_ROUTER_SESSION_PATHS = frozenset({
    '/api/client/check-account',
    '/api/client/register-trial'})
_ANDROID_HARDWARE_ATTESTATION_CUSTOMER_SESSION_PATHS = frozenset({
    '/api/client/v2/customer-auth/login'})
_ANDROID_HARDWARE_ATTESTATION_NON_SESSION_PATHS = frozenset({
    '/api/client/v2/customer-auth/challenge',
    '/api/client/v2/customer-accounts/register',
    '/api/client/v2/customer-auth/admin-enroll-device'})
_CUSTOMER_AUTH_PRE_SESSION_PATHS = frozenset({
    '/api/client/v2/customer-auth/login',
    '/api/client/v2/customer-auth/challenge',
    '/api/client/v2/customer-accounts/register',
    '/api/client/v2/customer-auth/admin-enroll-device'})
_ANDROID_HARDWARE_ATTESTATION_BOOTSTRAP_LOCK = threading.Lock()
_ANDROID_HARDWARE_ATTESTATION_TRANSIENT_BRIDGE_ERRORS = frozenset({
    'hardware_bridge_timeout',
    'hardware_bridge_invalid_response',
    'hardware_signing_bridge_unavailable',
    'hardware_attestation_bridge_unavailable'})
_ANDROID_HARDWARE_ATTESTATION_FAILURE_STAGES = frozenset({
    'hardware_challenge',
    'hardware_bridge_sign',
    'hardware_bridge_create',
    'hardware_signature_validate',
    'hardware_attestation_validate'})
_ACTIVE_REQUEST_PROOF: 'dict[str, str]' = { }
_WINDOWS_DEFERRED_ERRORS: 'deque[tuple[tuple[Any, ...], dict[str, Any]]]' = deque(maxlen = 32)
_WINDOWS_DEFERRED_ERRORS_LOCK = threading.Lock()
_ANDROID_DEFERRED_ERROR_TTL_SECONDS = 1800
_ANDROID_DEFERRED_ERROR_MAX_DELIVERY_ATTEMPTS = 3
_ANDROID_DEFERRED_ERROR_MAX_BYTES = 65536
_ANDROID_DEFERRED_ERRORS: 'deque[dict[str, Any]]' = deque(maxlen = 32)
_ANDROID_DEFERRED_ERRORS_LOCK = threading.Lock()
_CUSTOMER_ACCOUNT_PATHS = ('/api/client/v2/customer-accounts', '/api/client/v2/customer-auth', '/api/client/v2/customer-routers', '/api/client/v2/customer-router-transfers')
_REQUEST_PROOF_V1_ALIASES = frozenset({
    'hmac-sha256-v1',
    '1',
    'v1',
    'request_hash_v1'})
_REQUEST_PROOF_V2_ALIASES = frozenset({
    'hmac-sha256-v2',
    '2',
    'v2',
    'request_proof_v2'})

def _server_clock_elapsed():
    boot_clock = getattr(time, 'CLOCK_BOOTTIME', None)
# WARNING: Decompyle incomplete


class AuthenticatedServerClock:
    '''Process-local server time learned only by the verified HTTPS transport.'''
    MAX_OBSERVATION_RTT_SECONDS = 30
    
    def __init__(self = None, *, wall_time, elapsed_time, trust_scope):
        if not wall_time:
            wall_time
        
        self._wall_time = lambda : time.time()
        if not elapsed_time:
            elapsed_time
        self._elapsed_time = _server_clock_elapsed
        self._lock = threading.RLock()
        self._server_epoch = None
        self._anchor_elapsed = 0
        self._last_request_started = -(math.inf)
        self._trust_scope = trust_scope

    has_trusted_time = (lambda self = None: self._lockNone(None, None)with None:
if not None, self._server_epoch is not None:
pass)()
    
    def elapsed(self = None):
        return float(self._elapsed_time())

    
    def time(self = None):
        self._lock
    # WARNING: Decompyle incomplete

    
    def now_utc(self = None):
        return datetime.fromtimestamp(self.time(), tz = timezone.utc)

    
    def _observe_date(self = None, value = None, *, request_started, received):
        pass
    # WARNING: Decompyle incomplete



def _is_raw_gateway_response(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        return False
    return bool(re.search('(?is)(?:<!doctype\\s+html\\b|<html\\b|<head\\b|<body\\b|</(?:html|head|body)>|<h[1-6]\\b|\\b(?:502\\s+bad\\s+gateway|503\\s+service\\s+unavailable|504\\s+gateway\\s+time(?:d)?\\s*out)\\b|\\bnginx\\b)', text))


def _is_customer_account_request(path = None):
    pass
# WARNING: Decompyle incomplete


def _normalize_tls_ca_cert_pem(value = None):
    if not value:
        value
    text = str('').replace('\r\n', '\n').strip()
    if not text:
        text


def _clean_text(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        text


def configure_active_request_proof(*, secret, key_id, session_token, account_id_hash, mikrotik_device_id_hash, version):
    normalized_secret = _clean_text(secret)
    normalized_key_id = _clean_text(key_id)
    normalized_session_token = _clean_text(session_token)
    normalized_account = _clean_text(account_id_hash)
    normalized_mikrotik = _clean_text(mikrotik_device_id_hash)
    normalized_version = _normalize_request_proof_version(version)
    _ACTIVE_REQUEST_PROOF.clear()
# WARNING: Decompyle incomplete


def clear_active_request_proof():
    _ACTIVE_REQUEST_PROOF.clear()


def _normalize_request_proof_version(value = None):
    text = _clean_text(value)
# WARNING: Decompyle incomplete


def _is_android_client_runtime():
    if not os.environ.get('FLET_PLATFORM'):
        os.environ.get('FLET_PLATFORM')
    if not str('').strip().lower() == 'android':
        str('').strip().lower() == 'android'
        if not os.environ.get('MKCARDS_ANDROID_FILES_DIR'):
            os.environ.get('MKCARDS_ANDROID_FILES_DIR')
    return bool(os.environ.get('ANDROID_ARGUMENT'))


def _is_windows_client_runtime():
    if not sys.platform == 'win32':
        sys.platform == 'win32'
    return os.name == 'nt'


def _android_hardware_attestation_enabled():
    apply_runtime_profile_to_environ()
    if not os.environ.get('MKCARDS_BUILD_PROFILE'):
        os.environ.get('MKCARDS_BUILD_PROFILE')
        if not os.environ.get('BUILD_PROFILE'):
            os.environ.get('BUILD_PROFILE')
    profile = str('').strip().lower()
    if _is_android_client_runtime():
        _is_android_client_runtime()
    return bool(profile == 'production')


def _request_proof_secret():
    value = _clean_text(_ACTIVE_REQUEST_PROOF.get('secret'))
# WARNING: Decompyle incomplete


def _request_proof_key_id():
    return _clean_text(_ACTIVE_REQUEST_PROOF.get('key_id'))


def _request_proof_version():
    return _normalize_request_proof_version(_ACTIVE_REQUEST_PROOF.get('version'))


def _active_request_proof_account_id_hash():
    return _clean_text(_ACTIVE_REQUEST_PROOF.get('account_id_hash'))


def _active_request_proof_session_token():
    return _clean_text(_ACTIVE_REQUEST_PROOF.get('session_token'))


def _active_request_proof_mikrotik_device_id_hash():
    return _clean_text(_ACTIVE_REQUEST_PROOF.get('mikrotik_device_id_hash'))


def build_client_request_hash(method = None, path = None, body = None, *, secret, use_active_router_proof, proof_version, timestamp, nonce, session_token, permit_id):
    if not method:
        method
    if not str('').strip().upper():
        str('').strip().upper()
    normalized_method = 'GET'
    if not path:
        path
    if not str('').strip():
        str('').strip()
    normalized_path = '/'
    if isinstance(body, str):
        body_bytes = body.encode('utf-8')
    elif isinstance(body, bytearray):
        body_bytes = bytes(body)
    elif not body:
        body
    body_bytes = b''
    normalized_version = _normalize_request_proof_version(proof_version)
# WARNING: Decompyle incomplete


def _build_request_proof_headers(*, method, path, body, secret, key_id, version, session_token, permit_id, use_active_router_proof, now_seconds):
    if not _normalize_request_proof_version(version):
        _normalize_request_proof_version(version)
    normalized_version = '1'
    timestamp = None
    nonce = None
# WARNING: Decompyle incomplete


def _android_security_bridge_root():
    return _resolved_android_security_bridge_root()


def _ensure_android_security_env_for_headers():
    apply_runtime_profile_to_environ()
    if not _is_android_client_runtime():
        return None
    contextlib.suppress(Exception)
    load_startup_security_into_environ()
    None(None, None)
    return None
    with None:
        if not None:
            pass


def _write_json_atomic(target = None, payload = None):
    target.parent.mkdir(parents = True, exist_ok = True)
    temp_path = target.with_suffix(target.suffix + '.tmp')
    temp_path.write_text(json.dumps(payload, ensure_ascii = False, separators = (',', ':'), sort_keys = True), encoding = 'utf-8')
    temp_path.replace(target)


def _read_json_file(path = None):
    raw = path.read_text(encoding = 'utf-8').strip()
    if not raw:
        return { }
    data = None.loads(raw)
    if isinstance(data, dict):
        return data
    return {
        None: data }


class _NoRedirectHandler(request.HTTPRedirectHandler):
    
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise error.HTTPError(req.full_url, code, msg, headers, fp)



def _certificate_matches_tls_pins(certificate_der = None, *, leaf_sha256_pins, spki_sha256_pins):
    leaf_digest = hashlib.sha256(certificate_der).hexdigest().lower()
    if leaf_digest in leaf_sha256_pins:
        return True
    if not spki_sha256_pins:
        return False
    certificate = x509.load_der_x509_certificate(certificate_der)
    spki_der = certificate.public_key().public_bytes(Encoding.DER, PublicFormat.SubjectPublicKeyInfo)
    return hashlib.sha256(spki_der).hexdigest().lower() in spki_sha256_pins


class _PinnedHTTPSConnection(http.client.HTTPSConnection):
    pass
# WARNING: Decompyle incomplete


class _PinnedHTTPSHandler(request.HTTPSHandler):
    pass
# WARNING: Decompyle incomplete


class MikroCardsClientAPI(ClientFileTransportMixin, CloudClientAPIMixin, ClientActionsMixin):
    
    def __init__(self = None, base_url = None, *, timeout, retry_attempts, retry_delay_sec, reuse_http_connections, tls_sha256_pins, tls_spki_sha256_pins, tls_ca_cert_pem):
        self.base_url = base_url.rstrip('/')
        if not timeout:
            timeout
        self.timeout = float(12)
        if not retry_attempts:
            retry_attempts
        self.retry_attempts = max(1, int(1))
        if not retry_delay_sec:
            retry_delay_sec
        self.retry_delay_sec = max(0, float(0))
        self.reuse_http_connections = bool(reuse_http_connections)
        self.tls_sha256_pins = (lambda .0: pass# WARNING: Decompyle incomplete
)(tls_sha256_pins())
        self.tls_spki_sha256_pins = (lambda .0: pass# WARNING: Decompyle incomplete
)(tls_spki_sha256_pins())
        self.tls_ca_cert_pem = _normalize_tls_ca_cert_pem(tls_ca_cert_pem)
        self._server_clock = AuthenticatedServerClock(trust_scope = self._server_clock_scope())
        self._persistent_connection = None
        self._persistent_connection_lock = threading.RLock()
        self._customer_request_proof = { }
        self._security_event_request_proof = None
        self._detached_request_proof = None
        self._server_time_probe_lock = threading.RLock()
        self._server_time_probe_retry_at = 0

    
    def _server_clock_scope(self = None):
        pass
    # WARNING: Decompyle incomplete

    server_clock = (lambda self = None: scope = self._server_clock_scope()if self._server_clock._trust_scope != scope:
self._server_time_probe_lockif self._server_clock._trust_scope != scope:
self._server_clock = AuthenticatedServerClock(trust_scope = scope)self._server_time_probe_retry_at = 0None(None, None)self._server_clockNone._server_clockwith None:
if not None:
passself._server_clock)()
    
    def adopt_server_clock(self = None, clock = None):
        scope = self._server_clock_scope()
    # WARNING: Decompyle incomplete

    
    def _request_proof_time(self = None, version = None):
        if _normalize_request_proof_version(version) == '2':
            self._ensure_server_time()
        return self.server_clock.time()

    
    def _ensure_server_time(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def detached_session_snapshot(self = None, *, session_token, secret, key_id, version, account_id_hash):
        '''Keep cleanup/recovery bound to its supplied, not global, session.'''
        if not _normalize_request_proof_version(version):
            _normalize_request_proof_version(version)
        proof_version = '1'
        if not proof_version != '2' and _is_android_client_runtime():
            return self
        if not (None(session_token) or proof_version == '2') and _clean_text(secret):
            raise MikroCardsClientAPIError('request_proof_v2_context_required')
        detached = MikroCardsClientAPI(self.base_url, timeout = self.timeout, retry_attempts = self.retry_attempts, retry_delay_sec = self.retry_delay_sec, tls_sha256_pins = self.tls_sha256_pins, tls_spki_sha256_pins = self.tls_spki_sha256_pins, tls_ca_cert_pem = self.tls_ca_cert_pem)
        detached.adopt_server_clock(self.server_clock)
        detached._detached_request_proof = {
            'session_token': _clean_text(session_token),
            'secret': _clean_text(secret),
            'key_id': _clean_text(key_id),
            'version': proof_version,
            'account_id_hash': _clean_text(account_id_hash),
            'mikrotik_device_id_hash': _clean_text(account_id_hash) }
        return detached

    
    def security_event_reporter_snapshot(self = None):
        """Keep one session's report/Windows trace credentials through local logout."""
        reporter = MikroCardsClientAPI(self.base_url, timeout = self.timeout, retry_attempts = self.retry_attempts, retry_delay_sec = self.retry_delay_sec, tls_sha256_pins = self.tls_sha256_pins, tls_spki_sha256_pins = self.tls_spki_sha256_pins, tls_ca_cert_pem = self.tls_ca_cert_pem)
        reporter.adopt_server_clock(self.server_clock)
        reporter._security_event_request_proof = dict(_ACTIVE_REQUEST_PROOF)
        return reporter

    
    def _windows_diagnostic_scope(self = None):
        return (self.base_url, tuple(sorted(self.tls_sha256_pins)), tuple(sorted(self.tls_spki_sha256_pins)), self.tls_ca_cert_pem)

    
    def _diagnostic_request_proof(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _defer_windows_error_payload(self = None, payload = None):
        payload = dict(payload, session_token = None)
        marker = '[captured_before_session] '
        if not payload.get('message'):
            payload.get('message')
        if not str('').startswith(marker):
            if not payload.get('message'):
                payload.get('message')
            payload['message'] = marker + str('')[:2000]
        encoded = json.dumps(payload, ensure_ascii = False)
        if len(encoded.encode('utf-8')) > 65536:
            return {
                'success': False,
                'deferred': False }
        entry = (None._windows_diagnostic_scope(), json.loads(encoded))
        _WINDOWS_DEFERRED_ERRORS_LOCK
        if entry not in _WINDOWS_DEFERRED_ERRORS:
            _WINDOWS_DEFERRED_ERRORS.append(entry)
        None(None, None)
        return {
            'success': False,
            'deferred': True }
        with None:
            if not None:
                pass
        continue

    _android_deferred_error_expired = (lambda entry = None, *, now: pass# WARNING: Decompyle incomplete
)()
    _purge_expired_android_errors_locked = (lambda cls = None, *, now: pass# WARNING: Decompyle incomplete
)()
    _android_diagnostic_delivery_retryable = (lambda exc = None: if isinstance(exc, MikroCardsClientAPIError):
status_code = exc.status_codeif isinstance(status_code, int):
if  <= 500, status_code:
 <= 500, status_code500, status_code <= 599 <= 500, status_code500, status_codeif not None(exc.payload.get('reason')):
None(exc.payload.get('reason'))if not reason == API_CONNECTION_FAILED_REASON:
reason == API_CONNECTION_FAILED_REASONif reason:
reasonbool(reason.startswith('connection_error'))None(exc))()
    
    def _defer_android_error_payload(self = None, payload = None, *, delivery_attempts, captured_at, event_id):
        pass
    # WARNING: Decompyle incomplete

    
    def _retain_failed_android_error(self = None, entry = None):
        if not entry.get('delivery_attempts'):
            entry.get('delivery_attempts')
        next_attempt = int(0) + 1
        if not entry.get('payload'):
            entry.get('payload')
        if not entry.get('captured_at'):
            entry.get('captured_at')
        result = self._defer_android_error_payload(dict({ }), delivery_attempts = next_attempt, captured_at = float(0), event_id = _clean_text(entry.get('event_id')))
        return result.get('deferred') is True

    
    def _send_client_error_payload(self = None, payload = None):
        pass
    # WARNING: Decompyle incomplete

    
    def flush_deferred_windows_errors(self = None, *, session_token, secret, key_id, version, account_id_hash):
        '''Worker-only drain after login, scoped to its server and account.'''
        if not _is_windows_client_runtime() and session_token and secret or key_id:
            return 0
        scope = self._windows_diagnostic_scope()
        _WINDOWS_DEFERRED_ERRORS_LOCK
    # WARNING: Decompyle incomplete

    
    def flush_deferred_android_errors(self = None, *, session_token, secret, key_id, version, account_id_hash):
        '''Drain pre-login Android telemetry only through a complete session proof.'''
        account_id_hash = _clean_text(account_id_hash)
        if not _is_android_client_runtime() and session_token and secret and key_id or account_id_hash:
            return 0
        scope = self._windows_diagnostic_scope()
        _ANDROID_DEFERRED_ERRORS_LOCK
        self._purge_expired_android_errors_locked()
    # WARNING: Decompyle incomplete

    
    def configure_customer_request_proof(self = None, *, session_token, secret, key_id, version):
        if session_token:
            self._customer_request_proof = {
                'session_token': session_token,
                'secret': secret,
                'key_id': key_id,
                'version': _normalize_request_proof_version(version) }
            return None
        self._customer_request_proof = { }

    build_account_id_hash = (lambda raw_identifier = None: hashlib.sha256(raw_identifier.encode('utf-8')).hexdigest())()
    resolve_account_id_hash = (lambda *: if account_id_hash:
account_id_hashif None:
MikroCardsClientAPI.build_account_id_hash(raw_identifier)raise None('raw_identifier or account_id_hash is required'))()
    _render_payload_capabilities = (lambda render_payload = None: if not isinstance(render_payload, dict):
()payload_version = render_payload.get('payload_version')try:
normalized = int(payload_version)if normalized <= 0:
()(f'''render_payload_v{normalized}''',)except Exception:
())()
    _attach_client_build_payload = (lambda payload = None, *, app_version: request_payload = dict(payload)if not client_build_info_enabled():
request_payloadrequest_payload['client_build'] = None(app_version, extra_capabilities = extra_capabilities).as_payload()request_payload)()
    
    def _attach_session_binding_payload(self = None, payload = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _request_proof_session_token_for_actions(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _build_ssl_context(self = None):
        ssl_context = ssl.create_default_context()
        if self.tls_ca_cert_pem:
            ssl_context.load_verify_locations(cadata = self.tls_ca_cert_pem)
        minimum_tls = getattr(getattr(ssl, 'TLSVersion', None), 'TLSv1_2', None)
    # WARNING: Decompyle incomplete

    
    def _persistent_request_target(self = None, path = None):
        parsed = parse.urlsplit(self.base_url)
        if not parsed.path:
            parsed.path
        prefix = str('').rstrip('/')
        if not path:
            path
        suffix = str('').strip()
        if not suffix.startswith('/'):
            suffix = f'''/{suffix}'''
        if not f'''{prefix}{suffix}''':
            f'''{prefix}{suffix}'''
        return '/'

    
    def _close_persistent_connection_locked(self = None):
        connection = self._persistent_connection
        self._persistent_connection = None
    # WARNING: Decompyle incomplete

    
    def close(self = None):
        '''Close the optional keep-alive connection used by Cloud file jobs.'''
        self._persistent_connection_lock
        self._close_persistent_connection_locked()
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def _get_persistent_connection_locked(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _http_response_error(self = None, *, status_code, reason, response_body, response_url):
        '''Preserve a server rejection and honor its explicit Android close code.

        Call only after reading an actual HTTP error response. TLS verification
        and configured certificate pins are enforced by the response transport.
        A local exception, generic denial, or free-form message is not a close
        instruction.
        '''
        payload = self._parse_response_body(response_body)
        if _is_raw_gateway_response(response_body):
            payload['status_code'] = int(status_code)
        nested_detail = payload.get('detail')
    # WARNING: Decompyle incomplete

    
    def _observe_server_clock(self = None, response = None, *, request_url, response_url, request_started):
        pass
    # WARNING: Decompyle incomplete

    _open_response = (lambda self = None, req = None, *, method, path: pass# WARNING: Decompyle incomplete
)()
    _android_hardware_candidate_response_action = (lambda *: raw_session_token = response.get('session_token')session_token = _clean_text(raw_session_token) if isinstance(raw_session_token, str) else Noneif session_token is not None:
session_token is not Noneif path in _ANDROID_HARDWARE_ATTESTATION_ROUTER_SESSION_PATHS:
if isinstance(response.get('found'), bool):
isinstance(response.get('found'), bool)if not path != '/api/client/register-trial':
path != '/api/client/register-trial'bool(isinstance(response.get('created'), bool)) = None(None if  <= 16, len(session_token) else bool, 16, len(session_token) <= 128)if response.get('allowed') is True and valid_session_token and complete_shape:
'activate'if response.get('allowed') is False:
'discard'Noneif path in _ANDROID_HARDWARE_ATTESTATION_CUSTOMER_SESSION_PATHS:
customer_id = response.get('customer_id')if isinstance(customer_id, int):
isinstance(customer_id, int)if not isinstance(customer_id, bool):
not isinstance(customer_id, bool)valid_customer_id = bool(customer_id > 0)if valid_session_token and valid_customer_id:
'activate'Noneif None not in _ANDROID_HARDWARE_ATTESTATION_NON_SESSION_PATHS:
Noneif path == '/api/client/v2/customer-accounts/register':
if isinstance(response.get('created'), bool):
isinstance(response.get('created'), bool)if _clean_text(response.get('request_code')) is not None:
_clean_text(response.get('request_code')) is not Noneif response.get('status') in frozenset({'approved', 'rejected', 'pending_review'}):
response.get('status') in frozenset({'approved', 'rejected', 'pending_review'})complete = bool(_clean_text(response.get('device_identifier')) is not None)if complete:
'discard'Noneif None == '/api/client/v2/customer-auth/admin-enroll-device':
customer_id = response.get('customer_id')device_id = response.get('device_id')if not request_payload:
request_payloadexpected_identifier = _clean_text({ }.get('device_identifier'))enrolled_identifier = _clean_text(response.get('device_identifier'))if isinstance(response.get('created'), bool):
isinstance(response.get('created'), bool)if response.get('status') == 'claimed':
response.get('status') == 'claimed'if isinstance(customer_id, int):
isinstance(customer_id, int)if not isinstance(customer_id, bool):
not isinstance(customer_id, bool)if customer_id > 0:
customer_id > 0if isinstance(device_id, int):
isinstance(device_id, int)if not isinstance(device_id, bool):
not isinstance(device_id, bool)if device_id > 0:
device_id > 0if expected_identifier is not None:
expected_identifier is not Noneif enrolled_identifier is not None:
enrolled_identifier is not Nonecomplete = bool(enrolled_identifier.upper() == expected_identifier.upper())if complete:
'discard'Noneif None == '/api/client/v2/customer-auth/challenge':
if _clean_text(response.get('challenge_id')) is not None:
_clean_text(response.get('challenge_id')) is not Noneif _clean_text(response.get('challenge')) is not None:
_clean_text(response.get('challenge')) is not Noneif response.get('algorithm') == 'ECDSA_P256_SHA256':
response.get('algorithm') == 'ECDSA_P256_SHA256'complete = bool(_clean_text(response.get('expires_at')) is not None)if complete:
'discard'None)()
    _android_hardware_response_claims_incomplete_session = (lambda *: pass# WARNING: Decompyle incomplete
)()
    
    def _apply_android_hardware_candidate_action(self = None, *, action, key_id):
        request_type = 'activate_hardware_session_candidate' if action == 'activate' else 'discard_hardware_attestation_candidate'
        attempts = 2 if action == 'activate' else 1
        for _attempt in range(attempts):
            result = self._request_android_security_bridge_payload({
                'request_type': request_type,
                'key_id': key_id })
            if not result.get('ok') is True:
                continue
            if not _clean_text(result.get('key_id')) == key_id:
                continue
            range(attempts)
            return True
        return False

    _android_integrity_rejection_reason = (lambda exc = None: payload = exc.payload if isinstance(exc.payload, dict) else { }candidates = [
payload.get('reason'),
payload.get('detail'),
payload.get('message'),
str(exc)]for candidate in candidates:
if isinstance(candidate, dict):
for key in ('reason', 'detail', 'message'):
nested = candidate.get(key)if not isinstance(nested, str):
continueif not nested.strip():
continuecandidates, ('reason', 'detail', 'message'), nested.strip()continueif not isinstance(candidate, str):
continueif not candidate.strip():
continueNone, candidate.strip())()
    
    def _refresh_android_play_integrity_provider(self = None):
        if not _android_hardware_attestation_enabled():
            return False
        
        try:
            result = self._request_android_security_bridge_payload({
                'request_type': 'refresh_play_integrity_provider' }, timeout_seconds = ANDROID_PLAY_INTEGRITY_REFRESH_BRIDGE_TIMEOUT_SECONDS)
            if result.get('ok') is True:
                result.get('ok') is True
            return bool(result.get('refreshed') is True)
        except Exception:
            return False


    
    def _send_json_with_android_integrity_recovery(self = None, method = None, path = None, payload = None, *, request_deadline):
        pass
    # WARNING: Decompyle incomplete

    
    def _send_json(self = None, method = None, path = None, payload = None, *, request_deadline):
        locks = contextlib.ExitStack()
        if _is_android_client_runtime() and path in _ANDROID_HARDWARE_ATTESTATION_BOOTSTRAP_PATHS:
            locks.enter_context(_ANDROID_HARDWARE_ATTESTATION_BOOTSTRAP_LOCK)
        if self.reuse_http_connections and path != _CLOUD_BROWSER_RELAY_REQUESTS_PATH:
            locks.enter_context(self._persistent_connection_lock)
    # WARNING: Decompyle incomplete

    
    def _send_json_with_hardware_candidate(self = None, method = None, path = None, payload = None, *, request_deadline):
        body = None
        headers = { }
        security_error = client_api_transport_security_error(self.base_url, tls_sha256_pins = self.tls_sha256_pins, tls_spki_sha256_pins = self.tls_spki_sha256_pins)
        if security_error:
            raise MikroCardsClientAPIError(security_error, payload = {
                'reason': security_error,
                'message': security_error,
                'base_url': self.base_url,
                'path': path })
    # WARNING: Decompyle incomplete

    
    def _send_bytes(self = None, method = None, path = None, payload = None, *, raw_body, content_type, accept, max_response_bytes):
        pass
    # WARNING: Decompyle incomplete

    
    def _build_opener(self = None):
        handlers = [
            request.ProxyHandler({ }),
            _NoRedirectHandler()]
        parsed = parse.urlparse(self.base_url)
        if parsed.scheme.lower() == 'https':
            ssl_context = self._build_ssl_context()
            handlers.append(_PinnedHTTPSHandler(context = ssl_context, tls_sha256_pins = self.tls_sha256_pins, tls_spki_sha256_pins = self.tls_spki_sha256_pins))
    # WARNING: Decompyle incomplete

    
    def _build_security_headers(self = None, *, method, path, body):
        _ensure_android_security_env_for_headers()
        headers = self._build_base_security_headers()
        detached = self._detached_request_proof
    # WARNING: Decompyle incomplete

    
    def _attach_android_request_attestation_headers(self = None, *, headers, request_hash, path):
        if not _is_android_client_runtime():
            return headers
        env_to_header = {
            'play_integrity_verified': None,
            'play_integrity_status': 'X-MKCards-Play-Integrity-Status',
            'play_integrity_request_hash': 'X-MKCards-Play-Integrity-Request-Hash',
            'play_integrity_token': 'X-MKCards-Play-Integrity-Token' }
        for header_name in env_to_header.values():
            headers.pop(header_name, None)
        headers['X-MKCards-Play-Integrity-Request-Hash'] = request_hash
        headers.update(self._build_android_hardware_attestation_headers(request_hash = request_hash, path = path))
        integrity_payload = self._request_android_play_integrity_for_hash(request_hash)
    # WARNING: Decompyle incomplete

    _build_base_security_headers = (lambda : apply_runtime_profile_to_environ()# WARNING: Decompyle incomplete
)()
    
    def _request_android_play_integrity_for_hash(self = None, request_hash = None):
        bridge_root = _android_security_bridge_root()
    # WARNING: Decompyle incomplete

    
    def _request_android_security_bridge_payload(self = None, payload = None, *, timeout_seconds):
        bridge_root = _android_security_bridge_root()
    # WARNING: Decompyle incomplete

    
    def _request_android_hardware_attestation_challenge(self = None, request_hash = None):
        build = current_client_build_info().as_payload()
        if not request_hash:
            request_hash
        payload = {
            'request_hash': str('').strip().lower(),
            'client_build': build }
        body = _canonical_request_payload_bytes(payload)
    # WARNING: Decompyle incomplete

    _android_hardware_challenge_retryable = (lambda exc = None: if isinstance(exc, (ssl.SSLError, ssl.CertificateError)):
Falseif isinstance(exc, error.HTTPError):
if  <= 500, int(exc.code):
 <= 500, int(exc.code)500, int(exc.code) < 600 <= 500, int(exc.code)500, int(exc.code)if None(exc, error.URLError):
not isinstance(exc.reason, (ssl.SSLError, ssl.CertificateError))if None(exc, MikroCardsClientAPIError):
if isinstance(status_code, int):
isinstance(status_code, int)if  <= 500, status_code:
 <= 500, status_code500, status_code < 600 <= 500, status_code500, status_codeNone(exc, (ConnectionError, TimeoutError)))()
    _android_hardware_bridge_retryable = (lambda payload = None, *, unavailable_code: if not payload:
Falsecode = _clean_text(payload.get('error'))# WARNING: Decompyle incomplete
)()
    _android_hardware_attestation_failure = (lambda *: safe_stage = stage if stage in _ANDROID_HARDWARE_ATTESTATION_FAILURE_STAGES else 'hardware_attestation_validate'safe_attempts = min(ANDROID_HARDWARE_ATTESTATION_PROOF_ATTEMPTS, max(1, int(attempts)))reason = 'hardware_attestation_unavailable'MikroCardsClientAPIError(reason, payload = {
'reason': reason,
'stage': safe_stage,
'attempts': safe_attempts }))()
    _hardware_attestation_headers = (lambda payload = None: if payload.get('ok') is not True:
{ }key_id = None(payload.get('key_id'))signature = _clean_text(payload.get('signature'))adb_connection_active = payload.get('adb_connection_active')# WARNING: Decompyle incomplete
)()
    
    def _build_android_hardware_attestation_headers(self = None, *, request_hash, path):
        pass
    # WARNING: Decompyle incomplete

    _parse_response_body = (lambda raw_body = None: if not raw_body:
raw_bodybody = str('').strip()if not body:
{ }if None(body):
{
'detail': 'client_api_control_server_unreachable',
'reason': 'client_api_control_server_unreachable' }try:
data = json.loads(body)if isinstance(data, dict):
data{
None: str(data) }except json.JSONDecodeError:
)()


def build_account_id_hash(raw_identifier = None):
    return MikroCardsClientAPI.build_account_id_hash(raw_identifier)


def resolve_account_identifier(device_type = None, *, serial_number, device_uuid, installation_uuid, server_uuid):
    if not device_type:
        device_type
    normalized_type = str('').strip().lower()
    if normalized_type == DEVICE_TYPE_MIKROTIK and serial_number:
        return str(serial_number).strip()
    if None == DEVICE_TYPE_LAPTOP and device_uuid:
        return str(device_uuid).strip()
    if None == DEVICE_TYPE_RADIUS:
        if installation_uuid:
            return str(installation_uuid).strip()
        if None:
            return str(server_uuid).strip()
        raise None('missing_primary_identifier')


def build_account_id_hash_for_device(device_type = None, *, serial_number, device_uuid, installation_uuid, server_uuid):
    return build_account_id_hash(resolve_account_identifier(device_type, serial_number = serial_number, device_uuid = device_uuid, installation_uuid = installation_uuid, server_uuid = server_uuid))


class MikroCardsApiClient(MikroCardsClientAPI):
    pass
# WARNING: Decompyle incomplete

