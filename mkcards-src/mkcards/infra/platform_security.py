# Source Generated with Decompyle++
# File: platform_security.pyc (Python 3.12)

from __future__ import annotations
import importlib.util as importlib
import logging
import os
import subprocess
import threading
from contextlib import suppress
from functools import lru_cache
from typing import Callable, Sequence
from mkcards.android_security_bridge import request_open_android_settings
from mkcards.application.platform_security_service import PlatformSecurityService
from mkcards.security_runtime import RuntimeSecurityReport, collect_runtime_security_report
_ANDROID_SETTINGS_ISSUES = frozenset({
    'mock_location_enabled',
    'oem_unlocking_enabled',
    'usb_debugging_enabled',
    'developer_options_enabled',
    'wireless_debugging_enabled',
    'bug_report_shortcut_enabled',
    'verbose_vendor_logging_enabled'})

def _normalize_issue_codes(issues = None):
    normalized = []
    for raw_issue in issues:
        if not raw_issue:
            raw_issue
        issue = str('').strip()
        if not issue:
            continue
        if not issue not in normalized:
            continue
        normalized.append(issue)
    return tuple(normalized)


def _env_flag_state(key = None):
    if not os.environ.get(key):
        os.environ.get(key)
    value = str('').strip().lower()
    if value in frozenset({'1', 'on', 'yes', 'true'}):
        return True
    if value in frozenset({'0', 'no', 'off', 'false'}):
        return False


def _settings_actions_for_package(package_name = None, *, include_developer_settings):
    actions = [
        'android.settings.APPLICATION_SETTINGS',
        'android.settings.SECURITY_SETTINGS',
        'android.settings.DEVICE_INFO_SETTINGS',
        'android.settings.SETTINGS']
    if include_developer_settings:
        actions.insert(0, 'android.settings.APPLICATION_DEVELOPMENT_SETTINGS')
    if package_name:
        actions.append('android.settings.APPLICATION_DETAILS_SETTINGS')
    return tuple(actions)


def _settings_command_candidates(action = None, package_name = None):
    commands = []
    for binary in ('/system/bin/cmd', 'cmd'):
        commands.append((binary, 'activity', 'start-activity', '-W', '-a', action))
    for binary in ('/system/bin/am', 'am'):
        commands.append((binary, 'start', '-W', '-a', action))
# WARNING: Decompyle incomplete


def _looks_like_successful_settings_launch(stdout = None, stderr = None):
    pass
# WARNING: Decompyle incomplete


class DefaultPlatformSecurityAdapter:
    
    def collect_runtime_security_report(self = None):
        return collect_runtime_security_report()

    
    def can_open_runtime_security_settings(self = None, issues = None):
        return False

    
    def open_runtime_security_settings(self = None, issues = None):
        return False



class AndroidPlatformSecurityAdapter(DefaultPlatformSecurityAdapter):
    
    def __init__(self = None, *, is_android_platform, log_exception):
        self._is_android_platform = is_android_platform
        self._log_exception = log_exception

    
    def can_open_runtime_security_settings(self = None, issues = None):
        if not self._is_android_platform():
            return False
        issue_set = set(_normalize_issue_codes(issues))
        return bool(issue_set & _ANDROID_SETTINGS_ISSUES)

    
    def open_runtime_security_settings(self = None, issues = None):
        pass
    # WARNING: Decompyle incomplete


default_platform_security_service = (lambda : PlatformSecurityService(adapter = DefaultPlatformSecurityAdapter()))()
