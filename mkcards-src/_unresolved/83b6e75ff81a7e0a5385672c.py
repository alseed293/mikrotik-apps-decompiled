# Source Generated with Decompyle++
# File: 83b6e75ff81a7e0a5385672c.pyc (Python 3.12)

from __future__ import annotations
import json
import os
import re
import secrets
import time
from dataclasses import dataclass
from typing import Callable
from mkcards.android_security_bridge import android_security_bridge_root
from mkcards.infra.storage.secret_store import SecretStore
_BIOMETRIC_MARKER_KEY = 'customer_auth_android_biometric_v1'
_BIOMETRIC_KEY_ID_RE = re.compile('^MKB-[0-9A-F]{32}$')
_DEFAULT_ANDROID_PACKAGE = 'com.alqursan.mkcards'
_NATIVE_CAPABILITIES = frozenset({
    'available',
    'not_enrolled',
    'hardware_unavailable',
    'unsupported_android_version'})

def _is_android_file_bridge_runtime():
    if not os.environ.get('MKCARDS_PLATFORM'):
        os.environ.get('MKCARDS_PLATFORM')
        if not os.environ.get('FLET_PLATFORM'):
            os.environ.get('FLET_PLATFORM')
    return str('').strip().lower() == 'android'


def _request_android_biometric_bridge(payload = None, *, wait_timeout_s):
    if not _is_android_file_bridge_runtime():
        return None
    bridge_root = android_security_bridge_root()
# WARNING: Decompyle incomplete

AndroidBiometricCredential = <NODE:12>()

class AndroidCustomerBiometricAdapter:
    '''Small JNI adapter for the non-exportable customer biometric key.'''
    
    def __init__(self = None, secret_store = None, *, is_android_platform):
        self._secret_store = secret_store
        self._is_android_platform = is_android_platform

    _candidate_package_names = (lambda : values = []for raw in (os.environ.get('MKCARDS_ANDROID_PACKAGE_NAME'), os.environ.get('MKCARDS_ANDROID_EXPECTED_PACKAGE_NAME'), os.environ.get('ANDROID_PACKAGE_NAME'), _DEFAULT_ANDROID_PACKAGE):
if not raw:
rawvalue = str('').strip()if not value:
continueif not value not in values:
continuevalues.append(value)tuple(values))()
    
    def _main_activity(self):
        if not self._is_android_platform():
            raise ValueError('biometric_unsupported_platform')
        
        try:
            autoclass = autoclass
            import jnius
            last_error = None
            for package_name in self._candidate_package_names():
                
                return self._candidate_package_names(), autoclass(f'''{package_name}.MainActivity''')
            raise ValueError('biometric_bridge_unavailable'), last_error
        except Exception:
            raise ValueError('biometric_bridge_unavailable'), error
            None = None
            del error
            except Exception:
                error = None
                last_error = error
                error = None
                del error
                continue
                error = None
                del error


    _json_response = (lambda raw = None: if isinstance(raw, dict):
payload = rawelse:
try:
if not raw:
rawpayload = json.loads(str(''))if not isinstance(payload, dict):
raise ValueError('biometric_bridge_response_invalid')if payload.get('ok') is not True:
if not payload.get('error'):
payload.get('error')raise ValueError(str('biometric_unavailable'))payloadexcept Exception:
error = Noneraise ValueError('biometric_bridge_response_invalid'), errorerror = Nonedel error)()
    
    def capability(self = None):
        if not self._is_android_platform():
            return 'unsupported_platform'
        if not os.environ.get('MKCARDS_ANDROID_CUSTOMER_BIOMETRIC_CAPABILITY'):
            os.environ.get('MKCARDS_ANDROID_CUSTOMER_BIOMETRIC_CAPABILITY')
        native_capability = str('').strip().lower()
        if native_capability in _NATIVE_CAPABILITIES:
            return native_capability
        
        try:
            activity = self._main_activity()
            if not activity.biometricCapabilityFromPython():
                activity.biometricCapabilityFromPython()
            return str('unavailable').strip().lower()
        except Exception:
            return 'unavailable'


    
    def is_available(self = None):
        return self.capability() == 'available'

    
    def create_or_load_key(self = None):
        raw_payload = _request_android_biometric_bridge({
            'request_type': 'create_customer_biometric_key' }, wait_timeout_s = 8)
    # WARNING: Decompyle incomplete

    
    def mark_enrolled(self = None, credential = None, *, login_identifier):
        if not login_identifier:
            login_identifier
        normalized_login = str('').strip()
        marker = {
            'biometric_key_id': credential.key_id }
        if normalized_login and len(normalized_login) <= 255:
            marker['login_identifier'] = normalized_login
        self._secret_store.set_json(_BIOMETRIC_MARKER_KEY, marker)

    
    def enrolled_key_id(self = None):
        if not self._secret_store.get_json(_BIOMETRIC_MARKER_KEY).get('biometric_key_id'):
            self._secret_store.get_json(_BIOMETRIC_MARKER_KEY).get('biometric_key_id')
        key_id = str('').strip().upper()
        if _BIOMETRIC_KEY_ID_RE.fullmatch(key_id):
            return key_id

    
    def enrolled_login_identifier(self = None):
        if not self._secret_store.get_json(_BIOMETRIC_MARKER_KEY).get('login_identifier'):
            self._secret_store.get_json(_BIOMETRIC_MARKER_KEY).get('login_identifier')
        value = str('').strip()
        if value and len(value) > 255 or (lambda .0: pass# WARNING: Decompyle incomplete
)(value()):
            return None
        return value

    
    def clear_enrollment_marker(self = None):
        self._secret_store.delete(_BIOMETRIC_MARKER_KEY)

    
    def can_login(self = None):
        if self.enrolled_key_id() is not None:
            self.enrolled_key_id() is not None
        return self.is_available()

    
    def sign_challenge(self = None, challenge = None):
        if not self.enrolled_key_id():
            raise ValueError('biometric_not_enrolled')
        if not challenge:
            challenge
        normalized_challenge = str('').strip()
        raw_payload = _request_android_biometric_bridge({
            'request_type': 'sign_customer_biometric_challenge',
            'challenge': normalized_challenge }, wait_timeout_s = 95)
    # WARNING: Decompyle incomplete


__all__ = [
    'AndroidBiometricCredential',
    'AndroidCustomerBiometricAdapter']
