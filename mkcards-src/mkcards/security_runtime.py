# Source Generated with Decompyle++
# File: security_runtime.pyc (Python 3.12)

'''
طبقة حمايات وقت التشغيل.

- توليد سر محلي ثابت للتشغيل بدل القيم الثابتة داخل التطبيق.
- فحوصات أساسية ضد العبث على أندرويد: Root / Frida / Emulator / Debugger.

هذه الحمايات ترفع كلفة العبث لكنها لا تعني حماية مطلقة، خصوصاً مع تطبيقات
تعتمد على بايثون داخل APK.
'''
from __future__ import annotations
import hashlib
import importlib.util as importlib
import logging
import os
import secrets
import socket
import subprocess
import sys
import threading
from dataclasses import dataclass
from pathlib import Path
from mkcards.runtime_bootstrap import apply_runtime_profile_to_environ
_ROOT_MARKERS: 'tuple[str, ...]' = ('/system/app/Superuser.apk', '/sbin/su', '/system/bin/su', '/system/xbin/su', '/data/local/xbin/su', '/data/local/bin/su', '/system/sd/xbin/su', '/system/bin/failsafe/su', '/data/adb/magisk', '/dev/com.koushikdutta.superuser.daemon')
_FRIDA_MARKERS: 'tuple[str, ...]' = ('/data/local/tmp/frida-server', '/data/local/tmp/re.frida.server')
_HOOKING_MAP_MARKERS: 'tuple[str, ...]' = ('frida', 'gum-js-loop', 'xposed', 'substrate')
_INSTRUMENTATION_ENV_KEYS: 'tuple[str, ...]' = ('LD_PRELOAD', 'DYLD_INSERT_LIBRARIES')
_ANDROID_VOLATILE_STARTUP_ENV_KEYS: 'tuple[str, ...]' = ('MKCARDS_ANDROID_DEVELOPER_OPTIONS_ENABLED', 'MKCARDS_ANDROID_WIRELESS_DEBUGGING_ENABLED', 'MKCARDS_ANDROID_MOCK_LOCATION_ENABLED', 'MKCARDS_ANDROID_OEM_UNLOCKING_ENABLED', 'MKCARDS_ANDROID_BUG_REPORT_SHORTCUT_ENABLED', 'MKCARDS_ANDROID_VERBOSE_VENDOR_LOGGING_ENABLED', 'MKCARDS_ANDROID_USB_DEBUGGING_ENABLED', 'MKCARDS_ANDROID_DEBUGGER_ATTACHED', 'MKCARDS_ANDROID_EMULATOR_DETECTED')
_ANDROID_DEVELOPER_TOOL_ENV_KEYS: 'tuple[str, ...]' = ('MKCARDS_ANDROID_DEVELOPER_OPTIONS_ENABLED', 'MKCARDS_ANDROID_WIRELESS_DEBUGGING_ENABLED', 'MKCARDS_ANDROID_MOCK_LOCATION_ENABLED', 'MKCARDS_ANDROID_OEM_UNLOCKING_ENABLED', 'MKCARDS_ANDROID_BUG_REPORT_SHORTCUT_ENABLED', 'MKCARDS_ANDROID_VERBOSE_VENDOR_LOGGING_ENABLED', 'MKCARDS_ANDROID_USB_DEBUGGING_ENABLED', 'MKCARDS_ANDROID_DEBUGGER_ATTACHED')
_ANDROID_DEVELOPER_OPTION_ISSUES: 'frozenset[str]' = frozenset({
    'mock_location_enabled',
    'oem_unlocking_enabled',
    'bug_report_shortcut_enabled',
    'verbose_vendor_logging_enabled'})
_PREFERRED_DEVELOPER_TOOL_ISSUES: 'tuple[str, ...]' = ('wireless_debugging_enabled',)
_ANDROID_TRUE_VALUES: 'frozenset[str]' = frozenset({
    '1',
    'on',
    'yes',
    'true',
    'enabled'})
_WINDOWS_SIGNER_SHA256_CACHE: 'dict[str, tuple[tuple[int, ...], str]]' = { }
_WINDOWS_SIGNER_LOCK = threading.Lock()

def _safe_path_exists(path = None):
    
    try:
        return Path(path).exists()
    except (OSError, PermissionError):
        return False


RuntimeSecurityReport = <NODE:12>()

def is_android_runtime():
    if callable(getattr(sys, 'getandroidapilevel', None)):
        return True
    if not is_windows_runtime() and os.environ.get('MKCARDS_ANDROID_FILES_DIR'):
        return False
    if not os.environ.get('MKCARDS_ANDROID_FILES_DIR'):
        os.environ.get('MKCARDS_ANDROID_FILES_DIR')
    return bool(os.environ.get('ANDROID_ARGUMENT'))


def is_windows_runtime():
    if not sys.platform.startswith('win'):
        sys.platform.startswith('win')
    return os.name == 'nt'


def _expected_windows_exe_sha256s():
    apply_runtime_profile_to_environ()
    return _normalize_sha256_values(os.environ.get('MKCARDS_WINDOWS_EXPECTED_EXE_SHA256'), os.environ.get('MKCARDS_WINDOWS_EXPECTED_EXE_SHA256S'), os.environ.get('MKCARDS_WINDOWS_TRUSTED_EXE_SHA256S'))


def _expected_windows_signer_sha256s():
    apply_runtime_profile_to_environ()
    return _normalize_sha256_values(os.environ.get('MKCARDS_WINDOWS_EXPECTED_SIGNER_SHA256'), os.environ.get('MKCARDS_WINDOWS_EXPECTED_CERT_SHA256'), os.environ.get('MKCARDS_WINDOWS_TRUSTED_SIGNER_SHA256S'))


def _windows_hidden_subprocess_kwargs():
    if os.name != 'nt':
        return { }
    kwargs = {
        None: getattr(subprocess, 'CREATE_NO_WINDOW', 0) }
    startupinfo_cls = getattr(subprocess, 'STARTUPINFO', None)
# WARNING: Decompyle incomplete


def _current_windows_account():
    if not os.environ.get('USERNAME'):
        os.environ.get('USERNAME')
    username = str('').strip()
    if not username:
        return None
    if not os.environ.get('USERDOMAIN'):
        os.environ.get('USERDOMAIN')
    domain = str('').strip()
    if domain:
        return f'''{domain}\\{username}'''


def _harden_secret_path_permissions(secret_dir = None, secret_path = None):
    pass
# WARNING: Decompyle incomplete


def resolve_persistent_secret(storage_dir = None, *, name):
    '''إرجاع سر محلي ثابت من ملف داخلي، أو توليد واحد جديد عند أول تشغيل.'''
    if not name:
        raise ValueError('name is required')
    if not os.environ.get('FLET_SECRET_KEY'):
        os.environ.get('FLET_SECRET_KEY')
    env_key = str('').strip()
    if env_key:
        return env_key
    base_dir = Path(storage_dir).expanduser().resolve() if None else None
# WARNING: Decompyle incomplete


def collect_runtime_security_report():
    apply_runtime_profile_to_environ()
    if _env_flag_state('MKCARDS_RUNTIME_PROFILE_SIGNATURE_INVALID') is True:
        return RuntimeSecurityReport(blocked = True, issue_codes = ('runtime_profile_signature_invalid',))
    if None():
        return _collect_android_runtime_security_report()
    if None():
        return _collect_windows_runtime_security_report()
    return None(blocked = False, issue_codes = ())


def _collect_android_runtime_security_report():
    _ensure_startup_security_loaded()
    issues = []
    startup_security_state = _env_flag_state('MKCARDS_ANDROID_STARTUP_SECURITY_READY')
    package_verified = _env_flag_state('MKCARDS_ANDROID_PACKAGE_NAME_VERIFIED')
    signature_verified = _env_flag_state('MKCARDS_ANDROID_SIGNATURE_VERIFIED')
    play_integrity_required = _env_flag_state('MKCARDS_ANDROID_PLAY_INTEGRITY_REQUIRED')
    play_integrity_verified = _env_flag_state('MKCARDS_ANDROID_PLAY_INTEGRITY_VERIFIED')
    startup_security_ready = startup_security_state is True
    if not startup_security_ready:
        issues.append('startup_security_unavailable')
    if startup_security_ready:
        if package_verified is not True:
            issues.append('package_name_mismatch')
        if signature_verified is not True:
            issues.append('apk_signature_mismatch')
        elif package_verified is False:
            issues.append('package_name_mismatch')
    if signature_verified is False:
        issues.append('apk_signature_mismatch')
    if play_integrity_required is True and play_integrity_verified is not True:
        issues.append('play_integrity_unavailable')
    if _env_flag_state('MKCARDS_ANDROID_DEVELOPER_OPTIONS_ENABLED') is True:
        issues.append('developer_options_enabled')
    if _env_flag_state('MKCARDS_ANDROID_WIRELESS_DEBUGGING_ENABLED') is True:
        issues.append('wireless_debugging_enabled')
    if _env_flag_state('MKCARDS_ANDROID_MOCK_LOCATION_ENABLED') is True:
        issues.append('mock_location_enabled')
    if _env_flag_state('MKCARDS_ANDROID_OEM_UNLOCKING_ENABLED') is True:
        issues.append('oem_unlocking_enabled')
    if _env_flag_state('MKCARDS_ANDROID_BUG_REPORT_SHORTCUT_ENABLED') is True:
        issues.append('bug_report_shortcut_enabled')
    if _env_flag_state('MKCARDS_ANDROID_VERBOSE_VENDOR_LOGGING_ENABLED') is True:
        issues.append('verbose_vendor_logging_enabled')
    if _env_flag_state('MKCARDS_ANDROID_USB_DEBUGGING_ENABLED') is True:
        issues.append('usb_debugging_enabled')
    if _env_flag_state('MKCARDS_ANDROID_DEBUGGER_ATTACHED') is True:
        issues.append('debugger_detected')
    if _env_flag_state('MKCARDS_ANDROID_EMULATOR_DETECTED') is True:
        issues.append('emulator_detected')
    if _env_flag_state('MKCARDS_ANDROID_ROOT_DETECTED') is True:
        issues.append('root_detected')
    if _env_flag_state('MKCARDS_ANDROID_FRIDA_DETECTED') is True:
        issues.append('frida_detected')
    if _env_flag_state('MKCARDS_ANDROID_HOOKING_DETECTED') is True:
        issues.append('hooking_detected')
    if _has_debugger():
        issues.append('debugger_detected')
    if _has_root_artifacts():
        issues.append('root_detected')
    if _has_frida_artifacts():
        issues.append('frida_detected')
    if _has_hooking_artifacts():
        issues.append('hooking_detected')
    if _has_instrumentation_environment():
        issues.append('instrumentation_detected')
    if _is_emulator():
        issues.append('emulator_detected')
# WARNING: Decompyle incomplete


def _collect_windows_runtime_security_report():
    pass
# WARNING: Decompyle incomplete


def _windows_debugger_present():
    if not is_windows_runtime():
        return False
    
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        is_present = getattr(kernel32, 'IsDebuggerPresent', None)
        if callable(is_present) and bool(is_present()):
            return True
            
            try:
                check_remote = getattr(kernel32, 'CheckRemoteDebuggerPresent', None)
                get_current_process = getattr(kernel32, 'GetCurrentProcess', None)
                if callable(check_remote) and callable(get_current_process):
                    attached = ctypes.c_int(0)
                    ok = bool(check_remote(get_current_process(), ctypes.byref(attached)))
                    if ok and bool(attached.value):
                        return True
                return False
            except Exception:
                return False




def describe_issue(code = None):
    pass
# WARNING: Decompyle incomplete


def _normalize_runtime_issue_codes(issue_codes = None):
    pass
# WARNING: Decompyle incomplete


def _env_flag(key = None, default = None):
    state = _env_flag_state(key)
# WARNING: Decompyle incomplete


def _env_flag_is_true(key = None):
    return _env_flag_state(key) is True


def _env_flag_is_false(key = None):
    return _env_flag_state(key) is False


def _env_flag_state(key = None):
    if not os.environ.get(key):
        os.environ.get(key)
    value = str('').strip().lower()
    if value in frozenset({'1', 'on', 'yes', 'true'}):
        return True
    if value in frozenset({'0', 'no', 'off', 'false'}):
        return False


def _startup_security_source():
    if not os.environ.get('MKCARDS_ANDROID_STARTUP_SECURITY_SOURCE'):
        os.environ.get('MKCARDS_ANDROID_STARTUP_SECURITY_SOURCE')
    return str('').strip().lower()


def _run_android_subprocess(command = None, *, timeout):
    
    try:
        completed = subprocess.run(command, capture_output = True, check = False, text = True, timeout = timeout)
        if not getattr(completed, 'stdout', ''):
            getattr(completed, 'stdout', '')
        return str('').strip().lower()
    except Exception:
        return ''



def _read_android_settings(namespace = None, key = None):
    for command in (('/system/bin/settings', 'get', namespace, key), ('settings', 'get', namespace, key)):
        value = _run_android_subprocess(command)
        if not value:
            continue
        
        return (('/system/bin/settings', 'get', namespace, key), ('settings', 'get', namespace, key)), value
    return ''


def _read_android_settings_flag(namespace = None, key = None):
    value = _read_android_settings(namespace, key)
    if value in frozenset({'1', 'on', 'yes', 'true'}):
        return True
    if value in frozenset({'0', 'no', 'off', 'none', 'null', 'false'}):
        return False


def _read_android_system_property_subprocess(name = None):
    for command in (('/system/bin/getprop', name), ('getprop', name)):
        value = _run_android_subprocess(command)
        if not value:
            continue
        
        return (('/system/bin/getprop', name), ('getprop', name)), value
    return ''


def _android_flag_value_is_true(value = None):
    if not value:
        value
    return str('').strip().lower() in _ANDROID_TRUE_VALUES


def _has_complete_trusted_startup_snapshot():
    if _env_flag_state('MKCARDS_ANDROID_STARTUP_SECURITY_READY') is not True:
        return False
    if _env_flag_state('MKCARDS_ANDROID_PACKAGE_NAME_VERIFIED') is not True:
        return False
    if _env_flag_state('MKCARDS_ANDROID_SIGNATURE_VERIFIED') is not True:
        return False
    if _startup_security_source() in frozenset({'', 'fallback'}):
        return False
    return (lambda .0: pass# WARNING: Decompyle incomplete
)(_ANDROID_VOLATILE_STARTUP_ENV_KEYS())


def _has_active_android_developer_tool_flags():
    return (lambda .0: pass# WARNING: Decompyle incomplete
)(_ANDROID_DEVELOPER_TOOL_ENV_KEYS())


def _ensure_startup_security_loaded():
    apply_runtime_profile_to_environ()
    
    try:
        load_startup_security_into_environ = load_startup_security_into_environ
        import mkcards.android_security_bridge
        load_startup_security_into_environ()
        if not _has_complete_trusted_startup_snapshot() and _has_active_android_developer_tool_flags():
            return None
        
        try:
            _load_startup_security_direct_from_android()
            return None
            except Exception:
                continue
        except Exception:
            return None




def _expected_android_package_names():
    apply_runtime_profile_to_environ()
    values = []
    for raw in (os.environ.get('MKCARDS_ANDROID_EXPECTED_PACKAGE_NAME'), os.environ.get('MKCARDS_ANDROID_EXPECTED_PACKAGE_NAMES'), os.environ.get('MKCARDS_TRUSTED_PACKAGE_NAMES')):
        if not raw:
            raw
        for raw_item in str('').replace('\n', ',').split(','):
            if not raw_item:
                raw_item
            value = str('').strip()
            if value or value in values:
                continue
            values.append(value)
    return tuple(values)


def _normalize_sha256_values(*raw_values):
    values = []
    for raw in raw_values:
        if not raw:
            raw
        for raw_item in str('').replace('\n', ',').split(','):
            normalized = (lambda .0: pass# WARNING: Decompyle incomplete
)(raw_item.lower()())
            if len(normalized) != 64 or normalized in values:
                continue
            values.append(normalized)
    return tuple(values)


def _current_windows_executable_path():
    if not os.environ.get('MKCARDS_WINDOWS_RUNTIME_EXE_PATH'):
        os.environ.get('MKCARDS_WINDOWS_RUNTIME_EXE_PATH')
    override = str('').strip()
    if override:
        
        try:
            return Path(override).expanduser().resolve()
            if not getattr(sys, 'frozen', False):
                return None
            if not getattr(sys, 'executable', ''):
                getattr(sys, 'executable', '')
            executable = str('').strip()
            if not executable:
                return None
            
            try:
                path = Path(executable).expanduser().resolve()
                if path.suffix.lower() != '.exe':
                    return None
                return path
                except Exception:
                    return None
            except Exception:
                return None




def _windows_hidden_subprocess_kwargs():
    if os.name != 'nt':
        return { }
    kwargs = {
        None: getattr(subprocess, 'CREATE_NO_WINDOW', 0) }
    startupinfo_cls = getattr(subprocess, 'STARTUPINFO', None)
# WARNING: Decompyle incomplete


def _sha256_file(path = None):
    pass
# WARNING: Decompyle incomplete


def current_windows_exe_sha256():
    executable_path = _current_windows_executable_path()
# WARNING: Decompyle incomplete


def _read_windows_signer_sha256_native(path = None):
    """Read the embedded primary signer's certificate, without shell/chain IO.

    This measures publisher identity only. Executable/bundle integrity and the
    expected publisher are enforced by the existing runtime/server checks.
    Select by the signer's issuer and serial, never the first certificate in
    the PKCS#7 store (which can belong to a timestamp authority or a CA).
    """
    pass
# WARNING: Decompyle incomplete


def _windows_signer_file_identity(path = None):
    stat = path.stat()
    return (stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns)


def current_windows_signer_sha256(path = None):
    override_values = _normalize_sha256_values(os.environ.get('MKCARDS_WINDOWS_SIGNER_SHA256'), os.environ.get('MKCARDS_WINDOWS_CERT_SHA256'), os.environ.get('MKCARDS_WINDOWS_RUNTIME_SIGNER_SHA256'))
    if override_values:
        return override_values[0]
    if not None():
        return None
    if not path:
        path
    executable_path = _current_windows_executable_path()
# WARNING: Decompyle incomplete


def _expected_android_signer_digests():
    apply_runtime_profile_to_environ()
    values = _normalize_sha256_values(os.environ.get('MKCARDS_ANDROID_EXPECTED_SIGNER_DIGESTS'), os.environ.get('MKCARDS_ANDROID_EXPECTED_SIGNER_SHA256'), os.environ.get('MKCARDS_ANDROID_EXPECTED_SIGNER_SHA256S'), os.environ.get('MKCARDS_TRUSTED_SIGNER_DIGESTS'))
    return values


def _java_byte_array_to_bytes(value = None):
    
    try:
        return (lambda .0: pass# WARNING: Decompyle incomplete
)(value())
    except Exception:
        return 
        except Exception:
            return b''



def _current_android_signer_digests(activity = None):
    pass
# WARNING: Decompyle incomplete


def _load_startup_security_direct_from_android():
    pass
# WARNING: Decompyle incomplete


def _has_debugger():
    if _env_flag_state('MKCARDS_ANDROID_DEBUGGER_ATTACHED') is True:
        return True
    if is_windows_runtime() and _windows_debugger_present():
        return True
# WARNING: Decompyle incomplete


def _has_root_artifacts():
    return (lambda .0: pass# WARNING: Decompyle incomplete
)(_ROOT_MARKERS())


def _has_frida_artifacts():
    if (lambda .0: pass# WARNING: Decompyle incomplete
)(_FRIDA_MARKERS()):
        return True
    for port in (27042, 27043):
        socket.create_connection(('127.0.0.1', port), timeout = 0.18)
        None(None, None)
        (27042, 27043)
        return True
    return False
    with None:
        if not None:
            pass
    continue


def _has_hooking_artifacts():
    pass
# WARNING: Decompyle incomplete


def _has_instrumentation_environment():
    return (lambda .0: pass# WARNING: Decompyle incomplete
)(_INSTRUMENTATION_ENV_KEYS())


def _is_emulator():
    pass
# WARNING: Decompyle incomplete

