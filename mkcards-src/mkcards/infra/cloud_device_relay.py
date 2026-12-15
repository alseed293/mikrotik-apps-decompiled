# Source Generated with Decompyle++
# File: cloud_device_relay.pyc (Python 3.12)

'''Short-lived loopback browser proxy; Cloud credentials stay in app memory.'''
from __future__ import annotations
import atexit
from contextlib import suppress
import hashlib
import hmac
from html import escape
from html.parser import HTMLParser
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import ipaddress
import json
import re
import secrets
import socket
from socketserver import TCPServer
import threading
import time
from typing import Any, Callable
from urllib.parse import urljoin, urlsplit
import weakref
MAX_REQUEST_BYTES = 1048576
MAX_RESPONSE_BYTES = 16777216
MAX_LIFETIME_SECONDS = 600
MAX_CONNECTIONS = 6
_GLOBAL_CONNECTIONS = threading.BoundedSemaphore(12)
_SERVERS: 'weakref.WeakSet' = weakref.WeakSet()
_HOSTS: 'set[str]' = set()
_HOSTS_LOCK = threading.Lock()
_COOKIE_NAME = 'mkcards_local_device'
_RESERVED = '/_mkcb/'
_TOKEN = re.compile('[A-Za-z0-9_-]{43}\\Z')
_HEADER_NAME = re.compile("[!#$%&'*+.^_`|~0-9A-Za-z-]+\\Z")
_HOP = {
    'keep-alive',
    'transfer-encoding',
    'proxy-authenticate',
    'proxy-authorization',
    'te',
    'trailer',
    'upgrade',
    'connection'}
_CONTROL = {
    'alt-svc',
    'content-length',
    'accept-encoding',
    'clear-site-data',
    'service-worker-allowed',
    'via',
    'host',
    'refresh',
    'forwarded'}
_RESPONSE_SECURITY = {
    'cache-control',
    'referrer-policy',
    'x-frame-options',
    'permissions-policy',
    'x-content-type-options',
    'content-security-policy',
    'strict-transport-security',
    'content-security-policy-report-only',
    'pragma'}
_SECURITY = {
    'Cache-Control': 'no-store, max-age=0',
    'Pragma': 'no-cache',
    'Referrer-Policy': 'no-referrer',
    'X-Content-Type-Options': 'nosniff',
    'X-Frame-Options': 'DENY',
    'Permissions-Policy': 'camera=(), microphone=(), geolocation=(), payment=(), usb=()' }
_CSP = "default-src 'self' data: blob:; script-src 'self' 'unsafe-inline' 'unsafe-eval'; style-src 'self' 'unsafe-inline'; connect-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self'"

class CloudDeviceRelayError(ValueError):
    pass
# WARNING: Decompyle incomplete


def _hash(token = None):
    return hashlib.sha256(token.encode('ascii')).hexdigest()


def _headers(values = None):
    if isinstance(values, (list, tuple)) or len(values) > 100:
        raise CloudDeviceRelayError('cloud_device_relay_headers_invalid', 400)
    result = []
    total = 0
    for pair in values:
        if isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise CloudDeviceRelayError('cloud_device_relay_headers_invalid', 400)
        (name, value) = pair
        if not isinstance(name, str) and isinstance(value, str) or _HEADER_NAME.fullmatch(name):
            raise CloudDeviceRelayError('cloud_device_relay_headers_invalid', 400)
        if (lambda .0: pass# WARNING: Decompyle incomplete
)(value()):
            raise CloudDeviceRelayError('cloud_device_relay_headers_invalid', 400)
        if (lambda .0: pass# WARNING: Decompyle incomplete
)(value()):
            raise CloudDeviceRelayError('cloud_device_relay_headers_invalid', 400)
        total += len(name) + len(value)
        if total > 65536:
            raise CloudDeviceRelayError('cloud_device_relay_headers_too_large', 431)
        result.append((name, value))
    return result


def _connection_tokens(headers = None):
    pass
# WARNING: Decompyle incomplete


def _request_headers(headers = None, *, origin, upstream_origin):
    blocked = _HOP | _CONTROL | _connection_tokens(headers)
    result = []
    for key, value in headers:
        name = key.lower()
        if name in blocked or name.startswith(('x-forwarded-', 'sec-fetch-', 'sec-websocket-', 'x-mkcards-')):
            continue
        if name == 'cookie':
            value = (lambda .0: pass# WARNING: Decompyle incomplete
)(value.split(';')())
            if not value:
                continue
        if name in frozenset({'origin', 'referer'}):
            if value == origin or value.startswith(origin + '/'):
                value = upstream_origin + value[len(origin):]
            
        result.append((key, value))
    result.append(('Accept-Encoding', 'identity'))
    return result


def _device_cookie(value = None):
    pass
# WARNING: Decompyle incomplete


def _local_url(value = None, *, origin, upstream_origin, path, redirect):
    '''Translate the selected device only; never select a target from its HTML.'''
    pass
# WARNING: Decompyle incomplete


def _asset_url(value = None, *, origin, upstream_origin, path):
    value = value.strip()
    if value.lower().startswith(('data:', 'blob:', 'javascript:')) or value.startswith('#'):
        return value
    parsed = None(value)
    if not parsed.scheme and parsed.netloc:
        if not urljoin(path, value).startswith(_RESERVED):
            return value
        return None + 'blocked'
    return None(value, origin = origin, upstream_origin = upstream_origin, path = path)


def _rewrite_body(body = None, *, content_type, encoding, origin, upstream_origin, path):
    pass
# WARNING: Decompyle incomplete


class _BoundedServer(ThreadingHTTPServer):
    pass
# WARNING: Decompyle incomplete


class LocalCloudDeviceRelay:
    '''A single selected device with independent local origin and expiry.'''
    
    def __init__(self = None, *, gate, session_token, session_id, relay_token, expires_in, address, port, is_current, on_close, create_session):
        pass
    # WARNING: Decompyle incomplete

    active = (lambda self = None: if not self._closed.is_set():
not self._closed.is_set()bool(self._server))()
    
    def _live(self = None):
        if self._closed.is_set() or time.monotonic() >= self._deadline:
            return False
        
        try:
            return bool(self._current())
        except Exception:
            return False


    
    def _session_credentials(self = None):
        '''Allocate once after local authorization, without delaying browser launch.

        The allocating request owns any late result. Closing the listener never
        waits for its network call, and cannot transfer cleanup to another login.
        '''
        self._session_condition
        if self._session_state == 'creating' and self._live():
            self._session_condition.wait(timeout = 0.1)
            if self._session_state == 'creating' and self._live():
                continue
        if not self._live():
            raise CloudDeviceRelayError('cloud_device_relay_context_expired', 410)
        if self._session_state == 'ready':
            None(None, None)
            return 
        if None._session_state == 'failed':
            raise CloudDeviceRelayError('cloud_device_relay_session_failed')
        None = self._create_session
        self._session_state = 'creating'
        owner_token = self._session_token
        gate = self._gate
        None(None, None)
        session_id = ''
        relay_token = ''
        failed = False
    # WARNING: Decompyle incomplete

    
    def start(self = None):
        self._lifecycle_lock
        None(None, None)
        return 
        with None:
            if not None, self._start():
                pass

    
    def _start(self = None):
        pass
    # WARNING: Decompyle incomplete

    
    def _bootstrap_page(self = None):
        return '<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="referrer" content="no-referrer"><title>MKCards</title><p id="status">جارٍ فتح الجهاز…</p><script>\nconst token=new URLSearchParams(location.hash.slice(1)).get("token");history.replaceState(null,"",location.pathname);\nif(token){fetch("/_mkcb/bootstrap",{method:"POST",credentials:"same-origin",headers:{"Content-Type":"application/json"},body:JSON.stringify({token})}).then(r=>{if(!r.ok)throw new Error();location.replace("/");}).catch(()=>document.getElementById("status").textContent="انتهت الجلسة. افتح الجهاز من MKCards مجددًا.");}\nelse{document.getElementById("status").textContent="انتهت الجلسة. افتح الجهاز من MKCards مجددًا.";}\n</script></html>'.encode('utf-8')

    
    def close(self = None):
        self._lifecycle_lock
        self._close()
        None(None, None)
        return None
        with None:
            if not None:
                pass

    
    def _close(self = None):
        self._session_condition
        if self._closed.is_set():
            None(None, None)
            return None
        self._closed.set()
        self._bootstrap = ''
        self._bootstrap_hash = ''
        self._cookie_hash = ''
        relay_token = self._relay_token
        session_id = self._session_id
        token = self._session_token
        self._session_token = ''
        self._relay_token = ''
        self._create_session = None
        self._session_state = 'closed'
        self._session_condition.notify_all()
        None(None, None)
    # WARNING: Decompyle incomplete



def _close_all():
    for server in list(_SERVERS):
        server.close()

atexit.register(_close_all)
__all__ = [
    'LocalCloudDeviceRelay',
    'CloudDeviceRelayError']
