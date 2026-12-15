# Source Generated with Decompyle++
# File: security_guard.pyc (Python 3.12)

from __future__ import annotations
import gc
import importlib
import json
import linecache
import os
import platform
import socket
import subprocess
import sys
import time
import uuid
from dataclasses import dataclass, field, replace
from contextlib import suppress
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Iterable
from mkcards import __version__ as MKCARDS_VERSION
from mkcards.runtime_bootstrap import apply_runtime_profile_to_environ
from mkcards.security.guard_risk import aggregate_risk, indicator_policy
from mkcards.security.guard_runtime import GuardCodeBaseline, bounded_text, cached_probe, executable_library_names, probe_snapshot, thread_names, windows_module_names
HIGH_RISK_THRESHOLD = 70
MEDIUM_RISK_THRESHOLD = 35
CRITICAL_RISK_THRESHOLD = 90
TERMINAL_CLOSE_INDICATOR_CODES = frozenset({
    'debugger_hint',
    'debugger_attached',
    'native_hooking_hint',
    'emulator_environment',
    'runtime_guard_tamper',
    'android_root_or_magisk',
    'frida_library_detected',
    'runtime_hooking_module',
    'runtime_hooking_thread',
    'runtime_profile_tamper',
    'android_frida_indicator',
    'android_package_identity',
    'android_hooking_indicator',
    'android_payload_integrity',
    'dex_dump_library_detected',
    'frida_or_gadget_indicator',
    'runtime_hooking_indicator',
    'windows_executable_tamper',
    'android_signature_identity',
    'instrumentation_environment',
    'android_adb_connection_active',
    'memory_dump_or_injection_artifact'})
CLIENT_SECURITY_LOCK_MESSAGE = 'تحذير أمني شديد\nتم رصد نشاط غير آمن يخالف سياسة استخدام التطبيق.\nسيتم إيقاف التطبيق لحماية حسابك وبياناتك.\nاستخدم النسخة الرسمية فقط، وتوقف عن أي محاولة غير مصرح بها.\nقد يؤدي تكرار المخالفة إلى حظر الحساب أو الجهاز.\nإذا كنت تعتقد أن التحذير ظهر بالخطأ، أغلق التطبيق وتواصل مع الدعم الفني.'
_TRUE_VALUES = {
    '1',
    'y',
    'on',
    'yes',
    'true',
    'enabled'}
_FALSE_VALUES = {
    '0',
    'n',
    'no',
    'off',
    'false',
    'disabled'}
_ANDROID_ROOT_MARKERS = ('/system/app/Superuser.apk', '/sbin/su', '/system/bin/su', '/system/xbin/su', '/data/local/xbin/su', '/data/local/bin/su', '/system/sd/xbin/su', '/system/bin/failsafe/su', '/data/adb/magisk', '/data/adb/ksu', '/data/adb/ap', '/data/adb/modules/zygisk_lsposed', '/data/adb/modules/zygisk_shamiko', '/dev/com.koushikdutta.superuser.daemon')
_FRIDA_MARKERS = ('/data/local/tmp/frida-server', '/data/local/tmp/re.frida.server', '/data/local/tmp/frida-gadget', '/data/local/tmp/frida-agent')
_ANDROID_DEX_DUMP_MARKERS = ('/data/local/tmp/dexhunter', '/data/local/tmp/frida-dexdump', '/data/local/tmp/dumpdex', '/data/local/tmp/blackdex', '/data/local/tmp/youpk', '/data/local/tmp/zjdroid')
_FRIDA_LIBRARIES = frozenset({
    'frida-agent.so',
    'frida-agent.dll',
    'frida-gadget.so',
    'frida-gadget.dll',
    'frida-agent-32.so',
    'frida-agent-64.so',
    'libfrida-agent.so',
    'libfrida-gadget.so',
    'libfrida-gadget.dll',
    'libfrida-agent-32.so',
    'libfrida-agent-64.so'})
_DUMP_LIBRARIES = frozenset({
    'libfart.so',
    'libfdex2.so',
    'libdumpdex.so',
    'libblackdex.so',
    'libfart_ext.so',
    'libdexhunter.so'})
_FRAMEWORK_LIBRARIES = frozenset({
    'libxposed.so',
    'liblsposed.so',
    'libsubstrate.so',
    'libxposed_art.so'})
_HOOK_THREAD_NAMES = frozenset({
    'pool-frida',
    'gum-js-loop',
    'frida-gadget'})
_WINDOWS_HIGH_RISK_PROCESSES = {
    'ghidra-debugger',
    'ida',
    'idag',
    'idaw',
    'dnspy',
    'frida',
    'ida64',
    'ilspy',
    'pycdc',
    'ghidra',
    'idag64',
    'idaw64',
    'moneta',
    'scylla',
    'windbg',
    'x32dbg',
    'x64dbg',
    'fiddler',
    'ollydbg',
    'pesieve',
    'procdump',
    'burpsuite',
    'mitmproxy',
    'objection',
    'decompyle3',
    'procdump64',
    'scyllahide',
    'uncompyle6',
    'binaryninja',
    'cheatengine',
    'hollowshunter',
    'pyinstxtractor',
    'pe-sieve',
    'frida-gadget',
    'frida-server',
    'hollows-hunter'}
_WINDOWS_MEDIUM_RISK_PROCESSES = {
    'exeinfo pe',
    'api monitor',
    'detect-it-easy',
    'die',
    'jadx',
    'floss',
    'apktool',
    'procexp',
    'procmon',
    'strings',
    'tcpdump',
    'exeinfope',
    'procexp64',
    'wireshark',
    'apimonitor',
    'detectiteasy',
    'processhacker',
    'systeminformer',
    'jadx-gui'}
_WINDOWS_MEMORY_DUMP_PROCESSES = {
    'process dump',
    'moneta',
    'scylla',
    'pesieve',
    'procdump',
    'procdump64',
    'scyllahide',
    'processdump',
    'hollowshunter',
    'processhacker',
    'systeminformer',
    'pe-sieve',
    'hollows-hunter'}
_ANDROID_HIGH_RISK_PROCESSES = {
    'lldb',
    'frida',
    'xposed',
    'dumpdex',
    'lsposed',
    'blackdex',
    'dexhunter',
    'gdbserver',
    'objection',
    'substrate',
    'gameguardian',
    'frida-gadget',
    'frida-server',
    'frida-dexdump'}
_ANDROID_MEDIUM_RISK_PROCESSES = {
    'bytecode-viewer',
    'jadx',
    'riru',
    'smali',
    'magisk',
    'zygisk',
    'apktool',
    'dex2jar',
    'baksmali',
    'androguard',
    'jadx-gui'}
_ANDROID_DEX_DUMP_PROCESSES = {
    'frida-dexdump3',
    'lldb',
    'youpk',
    'dumpdex',
    'zjdroid',
    'blackdex',
    'dexhunter',
    'gdbserver',
    'gameguardian',
    'frida-dexdump'}
SecurityIndicator = <NODE:12>()
SecurityGuardReport = <NODE:12>()

def _env_flag_state(name = None):
    if not os.environ.get(name):
        os.environ.get(name)
    value = str('').strip().lower()
    if value in _TRUE_VALUES:
        return True
    if value in _FALSE_VALUES:
        return False


def security_guard_enabled():
    return True


def _is_android_runtime():
    if callable(getattr(sys, 'getandroidapilevel', None)):
        return True
    if not os.name == 'nt' and os.environ.get('MKCARDS_ANDROID_FILES_DIR'):
        return False
    if not os.environ.get('MKCARDS_ANDROID_FILES_DIR'):
        os.environ.get('MKCARDS_ANDROID_FILES_DIR')
    return bool(os.environ.get('ANDROID_ARGUMENT'))


def _safe_exists(path = None):
    pass
# WARNING: Decompyle incomplete


def _hidden_subprocess_kwargs():
    if os.name != 'nt':
        return { }
    kwargs = {
        None: getattr(subprocess, 'CREATE_NO_WINDOW', 0) }
    startupinfo_cls = getattr(subprocess, 'STARTUPINFO', None)
# WARNING: Decompyle incomplete


def _run_text(command = None, *, timeout):
    pass
# WARNING: Decompyle incomplete


def _normalize_process_token(value = None):
    if not value:
        value
    name = Path(str('').strip().strip('"')).name.lower()
    for suffix in ('.exe', '.bat', '.cmd', '.ps1', '.jar', '.py'):
        if not name.endswith(suffix):
            continue
        name = name[:-len(suffix)]
    return (lambda .0: pass# WARNING: Decompyle incomplete
)(name())


def _running_process_names():
    return cached_probe('process_names', _read_running_process_names)


def _read_running_process_names():
    names = []
    if os.name == 'nt':
        output = _run_text(('tasklist', '/FO', 'CSV', '/NH'), timeout = 1)
        for line in output.splitlines():
            raw = line.split(',', 1)[0].strip().strip('"')
            normalized = _normalize_process_token(raw)
            if not normalized:
                continue
            names.append(normalized)
    else:
        output = _run_text(('ps', '-A', '-o', 'comm='), timeout = 0.8)
        if not output:
            output = _run_text(('ps', '-A'), timeout = 0.8)
        for line in output.splitlines():
            parts = line.strip().split()
            raw = parts[-1] if parts else ''
            normalized = _normalize_process_token(raw)
            if not normalized:
                continue
            if not normalized not in frozenset({'cmd', 'comm'}):
                continue
            names.append(normalized)
    return tuple(dict.fromkeys(names[:4096]))


def _match_processes(process_names = None, suspicious = None):
    pass
# WARNING: Decompyle incomplete


def check_debugger_attached():
    indicators = []
    if _env_flag_state('MKCARDS_ANDROID_DEBUGGER_ATTACHED') is True:
        indicators.append(SecurityIndicator('debugger_hint', 'medium', 35, 'android_debugger_flag'))
    if _env_flag_state('MKCARDS_ANDROID_TRACER_PID_DETECTED') is True:
        indicators.append(SecurityIndicator('debugger_hint', 'medium', 35, 'android_tracer_snapshot'))
# WARNING: Decompyle incomplete


def check_suspicious_processes():
    processes = _running_process_names()
    if _is_android_runtime():
        high = _match_processes(processes, _ANDROID_HIGH_RISK_PROCESSES)
        medium = _match_processes(processes, _ANDROID_MEDIUM_RISK_PROCESSES)
    elif os.name == 'nt':
        high = _match_processes(processes, _WINDOWS_HIGH_RISK_PROCESSES)
        medium = _match_processes(processes, _WINDOWS_MEDIUM_RISK_PROCESSES)
    else:
        high = _match_processes(processes, _WINDOWS_HIGH_RISK_PROCESSES | _ANDROID_HIGH_RISK_PROCESSES)
        medium = _match_processes(processes, _WINDOWS_MEDIUM_RISK_PROCESSES | _ANDROID_MEDIUM_RISK_PROCESSES)
    indicators = []
    if high:
        indicators.append(SecurityIndicator('suspicious_process_high', 'medium', 35, ','.join(high[:8])))
    if medium:
        indicators.append(SecurityIndicator('suspicious_process_medium', 'low', 15, ','.join(medium[:8])))
    return indicators


def check_android_root_or_debug():
    if not _is_android_runtime():
        return []
    indicators = None
    if _env_flag_state('MKCARDS_ANDROID_ROOT_DETECTED') is True or (lambda .0: pass# WARNING: Decompyle incomplete
)(_ANDROID_ROOT_MARKERS()):
        indicators.append(SecurityIndicator('android_root_or_magisk', 'medium', 35, 'root_or_magisk_indicator'))
    if _env_flag_state('MKCARDS_ANDROID_FRIDA_DETECTED') is True or (lambda .0: pass# WARNING: Decompyle incomplete
)(_FRIDA_MARKERS()):
        indicators.append(SecurityIndicator('android_frida_indicator', 'medium', 35, 'frida_artifact'))
    if _env_flag_state('MKCARDS_ANDROID_HOOKING_DETECTED') is True:
        indicators.append(SecurityIndicator('android_hooking_indicator', 'medium', 35, 'hooking_flag'))
    if _env_flag_state('MKCARDS_ANDROID_ADB_CONNECTION_ACTIVE') is True:
        indicators.append(SecurityIndicator('android_adb_connection_active', 'medium', 35, 'adb_connection_active'))
    loaded = executable_library_names(_proc_self_maps_text())
    if (lambda .0: pass# WARNING: Decompyle incomplete
)(loaded()):
        indicators.append(SecurityIndicator('android_root_or_magisk', 'medium', 35, 'loaded_root_framework'))
    return indicators


def _proc_self_maps_text():
    return bounded_text('/proc/self/maps', limit = 2097152).lower()


def _loaded_library_names():
    if os.name == 'nt':
        return windows_module_names()
    return None(_proc_self_maps_text())


def check_frida_or_hooking():
    indicators = []
    if _env_flag_state('MKCARDS_ANDROID_FRIDA_DETECTED') is True or (lambda .0: pass# WARNING: Decompyle incomplete
)(_FRIDA_MARKERS()):
        indicators.append(SecurityIndicator('frida_or_gadget_indicator', 'medium', 35, 'frida_artifact'))
    for port in (27042, 27043):
        socket.create_connection(('127.0.0.1', port), timeout = 0.12)
        indicators.append(SecurityIndicator('frida_or_gadget_indicator', 'medium', 35, f'''localhost_port_{port}'''))
        None(None, None)
        (27042, 27043)
    libraries = set(_loaded_library_names())
    if libraries & _FRIDA_LIBRARIES:
        indicators.append(SecurityIndicator('frida_library_detected', 'critical', 90, 'loaded_executable_instrumentation_library'))
    if libraries & _FRAMEWORK_LIBRARIES:
        indicators.append(SecurityIndicator('runtime_hooking_indicator', 'medium', 45, 'loaded_hook_framework'))
    if set(thread_names()) & _HOOK_THREAD_NAMES:
        indicators.append(SecurityIndicator('runtime_hooking_thread', 'medium', 40, 'known_instrumentation_thread'))
    if (lambda .0: pass# WARNING: Decompyle incomplete
)(('frida', '_frida', 'objection')()):
        indicators.append(SecurityIndicator('runtime_hooking_module', 'medium', 35, 'loaded_instrumentation_python_module'))
    if _env_flag_state('MKCARDS_ANDROID_HOOKING_DETECTED') is True:
        indicators.append(SecurityIndicator('android_hooking_indicator', 'medium', 35, 'android_hooking_flag'))
    if (lambda .0: pass# WARNING: Decompyle incomplete
)(('FRIDA_LIBRARY_DETECTED', 'FRIDA_THREAD_DETECTED', 'DUMP_LIBRARY_DETECTED', 'HOOKING_LIBRARY_DETECTED', 'XPOSED_CLASS_DETECTED')()):
        indicators.append(SecurityIndicator('native_hooking_hint', 'medium', 35, 'native_instrumentation_snapshot'))
    return indicators
    with None:
        if not any:
            pass
    any
    continue


def check_emulator():
    pass
# WARNING: Decompyle incomplete


def check_network_proxy():
    pass
# WARNING: Decompyle incomplete


def check_memory_dump_indicators():
    indicators = []
    if _env_flag_state('MKCARDS_MEMORY_DUMP_DETECTED') is True:
        indicators.append(SecurityIndicator('memory_dump_indicator', 'medium', 35, 'unverified_memory_dump_flag'))
    processes = _running_process_names()
    matched = _match_processes(processes, _WINDOWS_MEMORY_DUMP_PROCESSES)
    if matched:
        indicators.append(SecurityIndicator('memory_dump_tool_process', 'medium', 35, ','.join(matched[:8])))
    return indicators


def check_dex_dump_indicators():
    if not _is_android_runtime():
        return []
    indicators = None
    if _env_flag_state('MKCARDS_ANDROID_DEX_DUMP_DETECTED') is True:
        indicators.append(SecurityIndicator('dex_dump_indicator', 'medium', 35, 'unverified_dex_dump_flag'))
    if (lambda .0: pass# WARNING: Decompyle incomplete
)(_ANDROID_DEX_DUMP_MARKERS()):
        indicators.append(SecurityIndicator('dex_dump_indicator', 'medium', 35, 'dex_dump_artifact'))
    matched = _match_processes(_running_process_names(), _ANDROID_DEX_DUMP_PROCESSES)
    if matched:
        indicators.append(SecurityIndicator('dex_dump_tool_process', 'medium', 35, ','.join(matched[:8])))
    if set(executable_library_names(_proc_self_maps_text())) & _DUMP_LIBRARIES:
        indicators.append(SecurityIndicator('dex_dump_library_detected', 'critical', 90, 'loaded_executable_dump_instrumentation'))
    return indicators


def check_tamper_signals():
    indicators = []
    if (lambda .0: pass# WARNING: Decompyle incomplete
)(('LD_PRELOAD', 'DYLD_INSERT_LIBRARIES')()):
        indicators.append(SecurityIndicator('instrumentation_environment', 'medium', 35, 'injection_env'))
    for env_key, code, expected_keys in (('MKCARDS_RUNTIME_PROFILE_SIGNATURE_INVALID', 'runtime_profile_tamper', ()), ('MKCARDS_WINDOWS_EXE_HASH_MISMATCH', 'windows_executable_tamper', ('MKCARDS_WINDOWS_EXPECTED_EXE_SHA256', 'MKCARDS_WINDOWS_EXPECTED_EXE_SHA256S', 'MKCARDS_WINDOWS_TRUSTED_EXE_SHA256S')), ('MKCARDS_ANDROID_PACKAGE_NAME_VERIFIED', 'android_package_identity', ('MKCARDS_ANDROID_EXPECTED_PACKAGE_NAME',)), ('MKCARDS_ANDROID_SIGNATURE_VERIFIED', 'android_signature_identity', ('MKCARDS_ANDROID_EXPECTED_SIGNER_DIGESTS',))):
        if not expected_keys and (lambda .0: pass# WARNING: Decompyle incomplete
)(expected_keys()):
            continue
        state = _env_flag_state(env_key)
        if env_key.endswith('_VERIFIED'):
            if not state is False:
                continue
            indicators.append(SecurityIndicator(code, 'critical', 90, 'release_identity_verification_failed'))
            continue
        if not state is True:
            continue
        indicators.append(SecurityIndicator(code, 'critical', 90, 'release_integrity_verification_failed'))
    return indicators


def check_runtime_integrity():
    if _GUARD_CODE_BASELINE.changed(globals()):
        return [
            SecurityIndicator('runtime_guard_tamper', 'critical', 90, 'guard_callable_replaced')]


def _dedupe_indicators(indicators = None):
    by_key = { }
# WARNING: Decompyle incomplete


def calculate_risk_score(indicators = None):
    return aggregate_risk(indicators)


def _risk_level(indicators = None, score = None):
    if score >= CRITICAL_RISK_THRESHOLD:
        return 'CRITICAL_RISK'
    if score >= HIGH_RISK_THRESHOLD:
        return 'HIGH_RISK'
    if score >= MEDIUM_RISK_THRESHOLD:
        return 'MEDIUM_RISK'
    return 'LOW_RISK'


def _clear_protected_import_records():
    pass
# WARNING: Decompyle incomplete


def _forget_module(module_name = None):
    module = sys.modules.pop(module_name, None)
    (parent_name, _, leaf_name) = module_name.rpartition('.')
    parent = sys.modules.get(parent_name) if parent_name else None
# WARNING: Decompyle incomplete


def scrub_decompiled_memory_traces():
    '''Best-effort in-process cleanup after a high-risk runtime security hit.

    This does not delete files or attempt any destructive action. It only clears
    Python runtime caches and module references that can keep decrypted source,
    tracebacks, or protected module globals reachable after the app is locked.
    '''
    suppress(Exception)
    linecache.clearcache()
    None(None, None)
    suppress(Exception)
    importlib.invalidate_caches()
    None(None, None)
    suppress(Exception)
    sys.last_type = None
    sys.last_value = None
    sys.last_traceback = None
    None(None, None)
    suppress(Exception)
    ProtectedPayloadLoaderBridge = ProtectedPayloadLoaderBridge
    import mkcards.native.loader_bridge
    ProtectedPayloadLoaderBridge.clear_caches()
    None(None, None)
    _clear_protected_import_records()
    protected_prefixes = ('mkcards._protected.', 'mkcards.client_integration.protected_render_server')
    for module_name in tuple(sys.modules):
        if not module_name.startswith(protected_prefixes):
            continue
        _forget_module(module_name)
    suppress(Exception)
    gc.collect()
    None(None, None)
# WARNING: Decompyle incomplete


def _build_id():
    for key in ('MKCARDS_BUILD_ID', 'MKCARDS_ANDROID_BUILD_ID', 'MKCARDS_WINDOWS_BUILD_ID', 'MKCARDS_TRUST_BUILD_ID', 'MKCARDS_PROTECTED_PAYLOAD_BUILD_ID'):
        if not os.environ.get(key):
            os.environ.get(key)
        value = str('').strip()
        if not value:
            continue
        
        return ('MKCARDS_BUILD_ID', 'MKCARDS_ANDROID_BUILD_ID', 'MKCARDS_WINDOWS_BUILD_ID', 'MKCARDS_TRUST_BUILD_ID', 'MKCARDS_PROTECTED_PAYLOAD_BUILD_ID'), value


def build_security_report(context = None):
    apply_runtime_profile_to_environ()
    if not context:
        context
    context = dict({ })
# WARNING: Decompyle incomplete


def build_security_report_for_admin_only(context = None):
    return build_security_report(context)


def format_admin_notification(report = None):
    payload = report.to_admin_payload()
    if report.requires_terminal_close:
        return []['تقرير مؤشرات أمان التطبيق\n\nتم رصد مؤشرات تتطلب تقييم أمان بيئة التشغيل.\n\nالعميل: '][f'''{payload['client_id']}''']['\nالجهاز: '][f'''{payload['device_name']}''']['\nالنظام: '][f'''{payload['os_name']}''']['\nنسخة التطبيق: '][f'''{payload['app_version']}''']['\nBuild ID: '][f'''{payload['build_id']}''']['\nRouter Identity: '][f'''{payload['router_identity']}''']['\nRouter UID: '][f'''{payload['router_uid']}''']['\nاسم الراوتر: '][f'''{payload['router_name']}''']['\nعنوان الراوتر: '][f'''{payload['router_host']}''']['\nاسم مستخدم الراوتر: '][f'''{payload['router_username']}''']['\nبيانات دخول الراوتر متوفرة: '][f'''{payload['router_password_present']}''']['\nبيانات دخول الراوتر غير قابلة للقراءة: '][f'''{payload['router_credentials_unreadable']}''']['\nاسم العميل: '][f'''{payload['customer_name']}''']['\nرقم العميل: '][f'''{payload['customer_phone']}''']['\nسياق الرصد: '][f'''{payload['event_context']}''']['\nالخطورة: '][f'''{payload['risk_level']}''']['\nالنقاط: '][f'''{payload['risk_score']}''']['\nالمؤشرات المكتشفة: '][f'''{json.dumps(payload['detected_indicators'], ensure_ascii = False)}''']['\nالوقت: '][f'''{payload['timestamp']}''']([]['تقرير مؤشرات أمان التطبيق\n\nتم رصد مؤشرات تتطلب تقييم أمان بيئة التشغيل.\n\nالعميل: '][f'''{payload['client_id']}''']['\nالجهاز: '][f'''{payload['device_name']}''']['\nالنظام: '][f'''{payload['os_name']}''']['\nنسخة التطبيق: '][f'''{payload['app_version']}''']['\nBuild ID: '][f'''{payload['build_id']}''']['\nRouter Identity: '][f'''{payload['router_identity']}''']['\nRouter UID: '][f'''{payload['router_uid']}''']['\nاسم الراوتر: '][f'''{payload['router_name']}''']['\nعنوان الراوتر: '][f'''{payload['router_host']}''']['\nاسم مستخدم الراوتر: '][f'''{payload['router_username']}''']['\nبيانات دخول الراوتر متوفرة: '][f'''{payload['router_password_present']}''']['\nبيانات دخول الراوتر غير قابلة للقراءة: '][f'''{payload['router_credentials_unreadable']}''']['\nاسم العميل: '][f'''{payload['customer_name']}''']['\nرقم العميل: '][f'''{payload['customer_phone']}''']['\nسياق الرصد: '][f'''{payload['event_context']}''']['\nالخطورة: '][f'''{payload['risk_level']}''']['\nالنقاط: '][f'''{payload['risk_score']}''']['\nالمؤشرات المكتشفة: '][f'''{json.dumps(payload['detected_indicators'], ensure_ascii = False)}''']['\nالوقت: '][f'''{payload['timestamp']}''']['\n\n']) + 'قرار الحارس المحلي: إغلاق هذه النسخة من التطبيق.\n\n' + 'ملاحظة: لم يتم حفظ أي لوج محلي على جهاز العميل.'
    if []['تقرير مؤشرات أمان التطبيق\n\nتم رصد مؤشرات تتطلب تقييم أمان بيئة التشغيل.\n\nالعميل: '][f'''{payload['client_id']}''']['\nالجهاز: '][f'''{payload['device_name']}''']['\nالنظام: '][f'''{payload['os_name']}''']['\nنسخة التطبيق: '][f'''{payload['app_version']}''']['\nBuild ID: '][f'''{payload['build_id']}''']['\nRouter Identity: '][f'''{payload['router_identity']}''']['\nRouter UID: '][f'''{payload['router_uid']}''']['\nاسم الراوتر: '][f'''{payload['router_name']}''']['\nعنوان الراوتر: '][f'''{payload['router_host']}''']['\nاسم مستخدم الراوتر: '][f'''{payload['router_username']}''']['\nبيانات دخول الراوتر متوفرة: '][f'''{payload['router_password_present']}''']['\nبيانات دخول الراوتر غير قابلة للقراءة: '][f'''{payload['router_credentials_unreadable']}''']['\nاسم العميل: '][f'''{payload['customer_name']}''']['\nرقم العميل: '][f'''{payload['customer_phone']}''']['\nسياق الرصد: '][f'''{payload['event_context']}''']['\nالخطورة: '][f'''{payload['risk_level']}''']['\nالنقاط: '][f'''{payload['risk_score']}''']['\nالمؤشرات المكتشفة: '][f'''{json.dumps(payload['detected_indicators'], ensure_ascii = False)}''']['\nالوقت: '][f'''{payload['timestamp']}''']([]['تقرير مؤشرات أمان التطبيق\n\nتم رصد مؤشرات تتطلب تقييم أمان بيئة التشغيل.\n\nالعميل: '][f'''{payload['client_id']}''']['\nالجهاز: '][f'''{payload['device_name']}''']['\nالنظام: '][f'''{payload['os_name']}''']['\nنسخة التطبيق: '][f'''{payload['app_version']}''']['\nBuild ID: '][f'''{payload['build_id']}''']['\nRouter Identity: '][f'''{payload['router_identity']}''']['\nRouter UID: '][f'''{payload['router_uid']}''']['\nاسم الراوتر: '][f'''{payload['router_name']}''']['\nعنوان الراوتر: '][f'''{payload['router_host']}''']['\nاسم مستخدم الراوتر: '][f'''{payload['router_username']}''']['\nبيانات دخول الراوتر متوفرة: '][f'''{payload['router_password_present']}''']['\nبيانات دخول الراوتر غير قابلة للقراءة: '][f'''{payload['router_credentials_unreadable']}''']['\nاسم العميل: '][f'''{payload['customer_name']}''']['\nرقم العميل: '][f'''{payload['customer_phone']}''']['\nسياق الرصد: '][f'''{payload['event_context']}''']['\nالخطورة: '][f'''{payload['risk_level']}''']['\nالنقاط: '][f'''{payload['risk_score']}''']['\nالمؤشرات المكتشفة: '][f'''{json.dumps(payload['detected_indicators'], ensure_ascii = False)}''']['\nالوقت: '][f'''{payload['timestamp']}''']['\n\n']).blocked:
        return []['تقرير مؤشرات أمان التطبيق\n\nتم رصد مؤشرات تتطلب تقييم أمان بيئة التشغيل.\n\nالعميل: '][f'''{payload['client_id']}''']['\nالجهاز: '][f'''{payload['device_name']}''']['\nالنظام: '][f'''{payload['os_name']}''']['\nنسخة التطبيق: '][f'''{payload['app_version']}''']['\nBuild ID: '][f'''{payload['build_id']}''']['\nRouter Identity: '][f'''{payload['router_identity']}''']['\nRouter UID: '][f'''{payload['router_uid']}''']['\nاسم الراوتر: '][f'''{payload['router_name']}''']['\nعنوان الراوتر: '][f'''{payload['router_host']}''']['\nاسم مستخدم الراوتر: '][f'''{payload['router_username']}''']['\nبيانات دخول الراوتر متوفرة: '][f'''{payload['router_password_present']}''']['\nبيانات دخول الراوتر غير قابلة للقراءة: '][f'''{payload['router_credentials_unreadable']}''']['\nاسم العميل: '][f'''{payload['customer_name']}''']['\nرقم العميل: '][f'''{payload['customer_phone']}''']['\nسياق الرصد: '][f'''{payload['event_context']}''']['\nالخطورة: '][f'''{payload['risk_level']}''']['\nالنقاط: '][f'''{payload['risk_score']}''']['\nالمؤشرات المكتشفة: '][f'''{json.dumps(payload['detected_indicators'], ensure_ascii = False)}''']['\nالوقت: '] + 'قرار الحارس المحلي: منع العمليات الحساسة.\n\n' + 'ملاحظة: لم يتم حفظ أي لوج محلي على جهاز العميل.'
    return []['تقرير مؤشرات أمان التطبيق\n\nتم رصد مؤشرات تتطلب تقييم أمان بيئة التشغيل.\n\nالعميل: '][f'''{payload['client_id']}''']['\nالجهاز: '][f'''{payload['device_name']}''']['\nالنظام: '][f'''{payload['os_name']}''']['\nنسخة التطبيق: '][f'''{payload['app_version']}''']['\nBuild ID: '][f'''{payload['build_id']}''']['\nRouter Identity: '][f'''{payload['router_identity']}''']['\nRouter UID: '][f'''{payload['router_uid']}''']['\nاسم الراوتر: '][f'''{payload['router_name']}''']['\nعنوان الراوتر: '][f'''{payload['router_host']}''']['\nاسم مستخدم الراوتر: '][f'''{payload['router_username']}''']['\nبيانات دخول الراوتر متوفرة: '][f'''{payload['router_password_present']}''']['\nبيانات دخول الراوتر غير قابلة للقراءة: '][f'''{payload['router_credentials_unreadable']}''']['\nاسم العميل: '][f'''{payload['customer_name']}''']['\nرقم العميل: '][f'''{payload['customer_phone']}''']['\nسياق الرصد: '][f'''{payload['event_context']}''']['\nالخطورة: '][f'''{payload['risk_level']}''']['\nالنقاط: '][f'''{payload['risk_score']}''']['\nالمؤشرات المكتشفة: '][f'''{json.dumps(payload['detected_indicators'], ensure_ascii = False)}'''] + []['تقرير مؤشرات أمان التطبيق\n\nتم رصد مؤشرات تتطلب تقييم أمان بيئة التشغيل.\n\nالعميل: '][f'''{payload['client_id']}''']['\nالجهاز: '][f'''{payload['device_name']}''']['\nالنظام: '][f'''{payload['os_name']}''']['\nنسخة التطبيق: '][f'''{payload['app_version']}''']['\nBuild ID: '][f'''{payload['build_id']}''']['\nRouter Identity: '][f'''{payload['router_identity']}''']['\nRouter UID: '][f'''{payload['router_uid']}''']['\nاسم الراوتر: '][f'''{payload['router_name']}''']['\nعنوان الراوتر: '][f'''{payload['router_host']}''']['\nاسم مستخدم الراوتر: '][f'''{payload['router_username']}''']['\nبيانات دخول الراوتر متوفرة: '][f'''{payload['router_password_present']}''']['\nبيانات دخول الراوتر غير قابلة للقراءة: '][f'''{payload['router_credentials_unreadable']}''']['\nاسم العميل: '][f'''{payload['customer_name']}''']['\nرقم العميل: '][f'''{payload['customer_phone']}''']['\nسياق الرصد: '][f'''{payload['event_context']}''']['\nالخطورة: '][f'''{payload['risk_level']}''']['\nالنقاط: '][f'''{payload['risk_score']}''']['\nالمؤشرات المكتشفة: '][f'''{json.dumps(payload['detected_indicators'], ensure_ascii = False)}''']['\nالوقت: '] + 'ملاحظة: لم يتم حفظ أي لوج محلي على جهاز العميل.'


def notify_admin(report = None, sender = None):
    pass
# WARNING: Decompyle incomplete


def lock_application(report = None):
    if not report.blocked:
        report.blocked
    return bool(report.requires_terminal_close)

_GUARD_CODE_BASELINE = GuardCodeBaseline(globals(), ('build_security_report', 'security_guard_enabled', 'calculate_risk_score', 'aggregate_risk', '_risk_level', '_dedupe_indicators', 'check_runtime_integrity', 'check_debugger_attached', 'check_suspicious_processes', 'check_android_root_or_debug', 'check_emulator', 'check_network_proxy', 'check_frida_or_hooking', 'check_memory_dump_indicators', 'check_dex_dump_indicators', 'check_tamper_signals', '_proc_self_maps_text', '_loaded_library_names', '_safe_exists', '_running_process_names', '_read_running_process_names', '_run_text', '_env_flag_state', '_is_android_runtime', 'bounded_text', 'thread_names', 'executable_library_names', 'windows_module_names', 'probe_snapshot', 'cached_probe', 'indicator_policy'))
__all__ = [
    'CLIENT_SECURITY_LOCK_MESSAGE',
    'TERMINAL_CLOSE_INDICATOR_CODES',
    'CRITICAL_RISK_THRESHOLD',
    'HIGH_RISK_THRESHOLD',
    'MEDIUM_RISK_THRESHOLD',
    'SecurityGuardReport',
    'SecurityIndicator',
    'build_security_report_for_admin_only',
    'build_security_report',
    'calculate_risk_score',
    'check_android_root_or_debug',
    'check_debugger_attached',
    'check_dex_dump_indicators',
    'check_emulator',
    'check_frida_or_hooking',
    'check_memory_dump_indicators',
    'check_network_proxy',
    'check_suspicious_processes',
    'check_tamper_signals',
    'check_runtime_integrity',
    'format_admin_notification',
    'lock_application',
    'notify_admin',
    'scrub_decompiled_memory_traces',
    'security_guard_enabled']
