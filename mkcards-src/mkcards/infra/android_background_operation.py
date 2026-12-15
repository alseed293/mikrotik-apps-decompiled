# Source Generated with Decompyle++
# File: android_background_operation.pyc (Python 3.12)

'''Best-effort Android foreground protection for user-started long operations.

The generated Flutter host owns the Android service. Python talks to that host
through the same app-private file bridge used by the APK installer. Failures in
this optional protection must never fail the router operation itself. Browser
handoffs use a separate required lease because their local proxy must stay alive.
'''
from __future__ import annotations
from dataclasses import dataclass
from contextlib import contextmanager
from functools import wraps
import json
import os
import secrets
import threading
import time
from typing import Callable, ParamSpec, TypeVar
from mkcards.android_security_bridge import android_security_bridge_root
from mkcards.runtime_bootstrap import apply_runtime_profile_to_environ
_ANDROID_PLATFORM_NAMES = frozenset({
    'android'})
ANDROID_OPERATION_NOTIFICATIONS_SETTING_KEY = 'android_operation_completion_notifications'
_operation_local = threading.local()
_completion_notifications_enabled = False
_P = ParamSpec('_P')
_T = TypeVar('_T')

def _is_android_runtime():
    apply_runtime_profile_to_environ()
    if not os.environ.get('MKCARDS_PLATFORM'):
        os.environ.get('MKCARDS_PLATFORM')
        if not os.environ.get('FLET_PLATFORM'):
            os.environ.get('FLET_PLATFORM')
    platform = str('').strip().lower()
    return platform in _ANDROID_PLATFORM_NAMES


def _queue_request(request_type = None, *, token, label, notify_completion, wait_timeout_s, require_ack):
    bridge_root = android_security_bridge_root()
# WARNING: Decompyle incomplete

AndroidBackgroundOperationLease = <NODE:12>()

def begin_android_background_operation(label = None):
    '''Start an Android foreground-service lease when running inside the APK.'''
    if not _is_android_runtime():
        return AndroidBackgroundOperationLease()
    token = f'''{secrets.token_urlsafe(18)}'''
    queued = _queue_request('begin_background_operation', token = token, label = label, notify_completion = _completion_notifications_enabled)
    if queued:
        return AndroidBackgroundOperationLease(token = token)
    return None(token = AndroidBackgroundOperationLease)


def begin_required_android_background_operation(label = None):
    '''Require native foreground readiness before handing off to a browser.'''
    if not _is_android_runtime():
        return AndroidBackgroundOperationLease()
    lease = None(token = f'''mkcards-relay-{secrets.token_urlsafe(18)}''')
    
    try:
        ready = _queue_request('begin_browser_relay_operation', token = lease.token, label = label, wait_timeout_s = 8, require_ack = True)
        if not ready:
            
            try:
                lease.close()
                raise RuntimeError('android_background_operation_unavailable')
                return lease
                except Exception:
                    ready = False
                    continue
            except Exception:
                raise RuntimeError('android_background_operation_unavailable')




def configure_android_operation_notifications(enabled = None):
    '''Enable or disable optional completion notifications for future operations.'''
    global _completion_notifications_enabled
    _completion_notifications_enabled = bool(enabled)
    return _completion_notifications_enabled


def android_operation_notifications_enabled():
    return bool(_completion_notifications_enabled)


def request_android_operation_notification_permission():
    '''Request Android notification access only after the user opts in.'''
    if not _is_android_runtime():
        return False
    return _queue_request('request_notification_permission', token = f'''permission-{secrets.token_urlsafe(12)}''', wait_timeout_s = 1.5)

android_background_operation = (lambda label = None: pass# WARNING: Decompyle incomplete
)()

def android_background_protected(label = None, *, translate):
    '''Decorate a synchronous router operation with Android foreground protection.'''
    pass
# WARNING: Decompyle incomplete

