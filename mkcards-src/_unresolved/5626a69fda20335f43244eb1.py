# Source Generated with Decompyle++
# File: 5626a69fda20335f43244eb1.pyc (Python 3.12)

from __future__ import annotations
from dataclasses import dataclass
import hashlib
import os
from pathlib import Path
import re
import sys
from typing import Any, Iterable
from mkcards import __version__ as MKCARDS_VERSION
from mkcards.runtime_bootstrap import apply_runtime_profile_to_environ
_DEFAULT_BUILD_CHANNEL = 'stable'
_DEFAULT_PLATFORM = 'desktop'
_DEFAULT_INTERNAL_NAME = 'mkcards'
_DEFAULT_VERSION_CODE = 2036
_DEFAULT_CAPABILITIES = ('client_api_v1', 'client_build_info_v1', 'access_policy_v1', 'request_hash_v1', 'tls_pin_v1', 'tls_spki_pin_v1', 'remote_render_v1')
_TOKEN_SPLIT_RE = re.compile('[\\s,;]+')
_NON_HEX_RE = re.compile('[^a-fA-F0-9]')

def _clean_text(value = None):
    if not value:
        value
    text = str('').strip()
    if not text:
        text


def _env_flag(name = None):
    if not os.environ.get(name):
        os.environ.get(name)
    return str('').strip().lower() in frozenset({'1', 'on', 'yes', 'true'})


def _env_flag_state(name = None):
    if not os.environ.get(name):
        os.environ.get(name)
    value = str('').strip().lower()
    if value in frozenset({'1', 'on', 'yes', 'true'}):
        return True
    if value in frozenset({'0', 'no', 'off', 'false'}):
        return False


def _env_flag_enabled_by_default(name = None):
    explicit = _env_flag_state(name)
# WARNING: Decompyle incomplete


def _normalize_version_code(value = None):
    text = _clean_text(value)
# WARNING: Decompyle incomplete


def _tokenize_values(values = None):
    tokens = []
# WARNING: Decompyle incomplete


def _normalize_signer_digests(values = None):
    digests = []
# WARNING: Decompyle incomplete


def _normalize_sha256(value = None):
    text = _clean_text(value)
# WARNING: Decompyle incomplete


def _sha256_file(path = None):
    pass
# WARNING: Decompyle incomplete


def _windows_process_exe_sha256():
    if not sys.platform.startswith('win') and os.name == 'nt':
        return None
    if not _clean_text(os.environ.get('MKCARDS_WINDOWS_RUNTIME_EXE_PATH')):
        _clean_text(os.environ.get('MKCARDS_WINDOWS_RUNTIME_EXE_PATH'))
    raw_path = _clean_text(getattr(sys, 'executable', ''))
# WARNING: Decompyle incomplete


def _runtime_windows_artifacts():
    
    try:
        current_windows_exe_sha256 = current_windows_exe_sha256
        current_windows_signer_sha256 = current_windows_signer_sha256
        import mkcards.security_runtime
        
        try:
            exe_sha256 = current_windows_exe_sha256()
            
            try:
                signer_sha256 = current_windows_signer_sha256()
                return (_normalize_sha256(exe_sha256), _normalize_sha256(signer_sha256))
                except Exception:
                    return (None, None)
                except Exception:
                    exe_sha256 = None
                    continue
            except Exception:
                signer_sha256 = None
                continue





def default_client_capabilities(*, extra_capabilities):
    apply_runtime_profile_to_environ()
    tokens = []
    capabilities_strict = _env_flag('MKCARDS_CLIENT_CAPABILITIES_STRICT')
    if not capabilities_strict:
        tokens.extend(_DEFAULT_CAPABILITIES)
    tokens.extend(extra_capabilities)
    tokens.append(os.environ.get('MKCARDS_CLIENT_CAPABILITIES'))
    if _clean_text(os.environ.get('MKCARDS_ANDROID_PACKAGE_NAME')):
        tokens.append('android_package_identity_v1')
    if _clean_text(os.environ.get('MKCARDS_ANDROID_SIGNER_DIGESTS')):
        tokens.append('android_signer_identity_v1')
    if _env_flag('MKCARDS_ANDROID_STARTUP_SECURITY_READY'):
        tokens.append('android_startup_security_v1')
    if _env_flag('MKCARDS_ANDROID_PLAY_INTEGRITY_REQUIRED') or _env_flag('MKCARDS_ANDROID_PLAY_INTEGRITY_VERIFIED'):
        tokens.append('play_integrity_headers_v1')
    if _env_flag('MKCARDS_PROTECTED_PAYLOAD_REQUIRED') or _clean_text(os.environ.get('MKCARDS_PROTECTED_PAYLOAD_BUILD_ID')):
        tokens.append('protected_payload_v1')
    if not capabilities_strict:
        if _normalize_sha256(os.environ.get('MKCARDS_WINDOWS_EXE_SHA256')) and _normalize_sha256(os.environ.get('MKCARDS_WINDOWS_EXPECTED_EXE_SHA256')) or _windows_process_exe_sha256():
            tokens.append('windows_exe_hash_v1')
    if _normalize_sha256(os.environ.get('MKCARDS_WINDOWS_EXPECTED_SIGNER_SHA256')):
        tokens.append('windows_signer_fingerprint_v1')
    if not _clean_text(os.environ.get('FLET_PLATFORM')):
        _clean_text(os.environ.get('FLET_PLATFORM'))
        if not _clean_text(os.environ.get('MKCARDS_PLATFORM')):
            _clean_text(os.environ.get('MKCARDS_PLATFORM'))
    platform = ''
    if str(platform).lower() == 'android' or _clean_text(os.environ.get('MKCARDS_ANDROID_PACKAGE_NAME')):
        tokens.append('android_hardware_attestation_v1')
        tokens.append('android_adb_connection_attestation_v1')
    if str(platform).lower() in frozenset({'android', 'windows'}):
        tokens.append('mikrotik_device_binding_v1')
    return _tokenize_values(tokens)


def client_build_info_enabled():
    apply_runtime_profile_to_environ()
    return _env_flag_enabled_by_default('MKCARDS_CLIENT_API_SEND_BUILD_INFO')

ClientBuildInfo = <NODE:12>()

def current_client_build_info(app_version = None, *, extra_capabilities):
    apply_runtime_profile_to_environ()
    if not _clean_text(app_version):
        _clean_text(app_version)
        if not _clean_text(os.environ.get('MKCARDS_APP_VERSION')):
            _clean_text(os.environ.get('MKCARDS_APP_VERSION'))
    version_name = MKCARDS_VERSION
    if not _clean_text(os.environ.get('MKCARDS_INTERNAL_NAME')):
        _clean_text(os.environ.get('MKCARDS_INTERNAL_NAME'))
        if not _clean_text(os.environ.get('MKCARDS_APP_INTERNAL_NAME')):
            _clean_text(os.environ.get('MKCARDS_APP_INTERNAL_NAME'))
    internal_name = _DEFAULT_INTERNAL_NAME
    if not _normalize_version_code(os.environ.get('MKCARDS_VERSION_CODE')):
        _normalize_version_code(os.environ.get('MKCARDS_VERSION_CODE'))
        if not _normalize_version_code(os.environ.get('MKCARDS_ANDROID_VERSION_CODE')):
            _normalize_version_code(os.environ.get('MKCARDS_ANDROID_VERSION_CODE'))
            if not _normalize_version_code(os.environ.get('MKCARDS_BUILD_NUMBER')):
                _normalize_version_code(os.environ.get('MKCARDS_BUILD_NUMBER'))
    version_code = _DEFAULT_VERSION_CODE
    if not _clean_text(os.environ.get('MKCARDS_BUILD_ID')):
        _clean_text(os.environ.get('MKCARDS_BUILD_ID'))
        if not _clean_text(os.environ.get('MKCARDS_TRUST_BUILD_ID')):
            _clean_text(os.environ.get('MKCARDS_TRUST_BUILD_ID'))
    build_id = _clean_text(os.environ.get('MKCARDS_PROTECTED_PAYLOAD_BUILD_ID'))
    if not _clean_text(os.environ.get('MKCARDS_BUILD_CHANNEL')):
        _clean_text(os.environ.get('MKCARDS_BUILD_CHANNEL'))
        if not _clean_text(os.environ.get('MKCARDS_RELEASE_CHANNEL')):
            _clean_text(os.environ.get('MKCARDS_RELEASE_CHANNEL'))
    build_channel = _DEFAULT_BUILD_CHANNEL
    if not _clean_text(os.environ.get('FLET_PLATFORM')):
        _clean_text(os.environ.get('FLET_PLATFORM'))
        if not _clean_text(os.environ.get('MKCARDS_PLATFORM')):
            _clean_text(os.environ.get('MKCARDS_PLATFORM'))
    platform = _DEFAULT_PLATFORM
    if not _clean_text(os.environ.get('MKCARDS_ANDROID_PACKAGE_NAME')):
        _clean_text(os.environ.get('MKCARDS_ANDROID_PACKAGE_NAME'))
        if not _clean_text(os.environ.get('MKCARDS_ANDROID_EXPECTED_PACKAGE_NAME')):
            _clean_text(os.environ.get('MKCARDS_ANDROID_EXPECTED_PACKAGE_NAME'))
    package_name = _clean_text(os.environ.get('MKCARDS_PACKAGE_NAME'))
    signer_digests = _normalize_signer_digests((os.environ.get('MKCARDS_ANDROID_SIGNER_DIGESTS'), os.environ.get('MKCARDS_ANDROID_EXPECTED_SIGNER_DIGESTS'), os.environ.get('MKCARDS_SIGNER_DIGESTS')))
    (runtime_exe_sha256, runtime_signer_sha256) = _runtime_windows_artifacts()
# WARNING: Decompyle incomplete

__all__ = [
    'ClientBuildInfo',
    'client_build_info_enabled',
    'current_client_build_info',
    'default_client_capabilities']
